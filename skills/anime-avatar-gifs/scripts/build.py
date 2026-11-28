#!/usr/bin/env python3
"""Build GIFs and a portable preview from a character kit manifest."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from html import escape
import json
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image, ImageChops, ImageDraw, ImageOps, ImageSequence

ID = re.compile(r'[a-z0-9][a-z0-9-]*\Z')
FRAME = re.compile(r'(\d+)([lrud]?)\Z')
FFMPEG = ['ffmpeg', '-v', 'error', '-y', '-filter_threads', '1', '-filter_complex_threads', '1']
OFFSETS = {'l': (-1, 0), 'r': (1, 0), 'u': (0, -1), 'd': (0, 1)}


def ffmpeg(*args):
    subprocess.run([*FFMPEG, *map(str, args)], check=True)


def read_kit(path):
    kit = json.loads(path.read_text(encoding='utf-8'))
    size = kit.get('size', 192)
    if type(size) is not int or not 32 <= size <= 1024:
        raise ValueError('size must be an integer from 32 to 1024')
    if kit.get('scale', 'nearest') not in {'nearest', 'smooth'}:
        raise ValueError('scale must be nearest or smooth')
    characters = kit['characters']
    ids = [character['id'] for character in characters]
    if not ids or len(ids) != len(set(ids)) or not all(ID.fullmatch(key) for key in ids):
        raise ValueError('character IDs must be unique lowercase letters, digits or hyphens')
    atlases = []
    frame_count = 0
    for atlas in kit['atlases']:
        rows = atlas['rows']
        source = path.parent / atlas['file']
        with Image.open(source) as image:
            width, height = image.size
        if type(rows) is not int or rows < 1 or min(width // len(ids), height // rows) < 16:
            raise ValueError(f'invalid atlas dimensions or row count: {source}')
        atlases.append((source, width, height, rows))
        frame_count += rows
    actions = kit['actions']
    if not actions:
        raise ValueError('at least one action is required')
    for key, action in actions.items():
        if not ID.fullmatch(key) or type(action['loop']) is not bool:
            raise ValueError(f'invalid action ID or loop setting: {key}')
        frames = action['frames']
        if len({str(frame) for frame, _ in frames}) < 2:
            raise ValueError(f'{key} must use at least two distinct frame references')
        for frame, duration in frames:
            match = FRAME.fullmatch(str(frame))
            if not match or int(match[1]) >= frame_count or not .1 <= duration <= 10:
                raise ValueError(f'invalid frame reference or duration in {key}: {frame}, {duration}')
    return kit, size, atlases


def build_character(col, character, kit, size, atlases, directory):
    columns = len(kit['characters'])
    scaling = 'neighbor' if kit.get('scale', 'nearest') == 'nearest' else 'lanczos'
    with TemporaryDirectory() as temp:
        temp = Path(temp)
        index = 0
        for source, width, height, rows in atlases:
            for row in range(rows):
                left, right = round(col * width / columns), round((col + 1) * width / columns)
                top, bottom = round(row * height / rows), round((row + 1) * height / rows)
                width_px, height_px = right-left-4, bottom-top-4
                # Fractional atlas cells can differ by a pixel after rounding.
                if abs(width_px - height_px) <= 1:
                    width_px = height_px = min(width_px, height_px)
                crop = f'crop={width_px}:{height_px}:{left+2}:{top+2}:exact=1'
                filters = f'{crop},scale={size}:{size}:force_original_aspect_ratio=decrease:flags={scaling}'
                # Transparent padding also keeps non-square cells from stretching.
                filters = f'format=rgba,{filters},pad={size}:{size}:(ow-iw)/2:(oh-ih)/2:color=black@0'
                ffmpeg('-i', source, '-vf', filters, '-frames:v', 1, '-update', 1, temp/f'{index}.png')
                index += 1

        tags = {str(frame) for action in kit['actions'].values() for frame, _ in action['frames']}
        shift = max(1, round(size * .035))
        margin = shift + 1
        for tag in sorted(tags):
            match = FRAME.fullmatch(tag)
            if not match[2]:
                continue
            original = temp/f'{match[1]}.png'
            with Image.open(original) as image:
                color = ''.join(f'{value:02x}' for value in image.convert('RGBA').getpixel((2, 2)))
            dx, dy = (direction * shift for direction in OFFSETS[match[2]])
            padded = size + margin * 2
            filters = f'pad={padded}:{padded}:{margin+dx}:{margin+dy}:0x{color},crop={size}:{size}:{margin}:{margin}'
            ffmpeg('-i', original, '-vf', filters, '-frames:v', 1, '-update', 1, temp/f'{tag}.png')

        opaque_frames = set()
        for tag in tags:
            with Image.open(temp/f'{tag}.png') as image:
                if image.convert('RGBA').getchannel('A').getextrema() == (255, 255):
                    opaque_frames.add(tag)

        for key, action in kit['actions'].items():
            frames = action['frames']
            opaque = all(str(frame) in opaque_frames for frame, _ in frames)
            manifest = temp/'frames.txt'
            manifest.write_text(''.join(f"file '{frame}.png'\nduration {duration:.3f}\n" for frame, duration in frames) + f"file '{frames[-1][0]}.png'\n")
            file = directory/f'{character["id"]}-{key}.gif'
            filters = (f'fps=20,split[p][v];[p]palettegen=reserve_transparent={int(not opaque)}[pal];'
                       '[v][pal]paletteuse=dither=none:alpha_threshold=128')
            # Transparent sequences need complete frames rather than GIF delta masks.
            gif_flags = () if opaque else ('-gifflags', 0)
            ffmpeg('-f', 'concat', '-safe', 0, '-i', manifest, '-filter_complex', filters,
                   *gif_flags, '-loop', 0 if action['loop'] else -1, file)
            with Image.open(file) as image:
                poses = set()
                for frame in ImageSequence.Iterator(image):
                    rgba = frame.convert('RGBA')
                    if opaque and rgba.getchannel('A').getextrema() != (255, 255):
                        raise ValueError(f'Unexpected transparent pixels in opaque GIF: {file.name}')
                    poses.add(rgba.tobytes())
                expected_loop = 0 if action['loop'] else None
                if image.size != (size, size) or len(poses) < 2 or image.info.get('loop') != expected_loop:
                    raise ValueError(f'GIF verification failed: {file.name}')
    print(f'{character["id"]}: {len(kit["actions"])} GIFs verified', flush=True)


def make_poster_cutout(still, destination):
    """Remove only the flat background connected to the edge of the poster."""
    with Image.open(still) as frame:
        image = frame.convert('RGBA')
    rgb = image.convert('RGB')
    reference = Image.new('RGB', image.size, rgb.getpixel((0, 0)))
    red, green, blue = ImageChops.difference(rgb, reference).split()
    distance = ImageChops.lighter(ImageChops.lighter(red, green), blue)
    candidate = distance.point(lambda value: 255 if value <= 32 else 0)
    # An exterior border lets the fill enter from any image edge.
    connected = ImageOps.expand(candidate, border=1, fill=255)
    ImageDraw.floodfill(connected, (0, 0), 128)
    keep = connected.crop((1, 1, image.width + 1, image.height + 1))
    keep = keep.point(lambda value: 0 if value == 128 else 255)
    image.putalpha(ImageChops.multiply(image.getchannel('A'), keep))
    image.save(destination)


def showcase_metadata(edition, characters, actions, scenes):
    root = 'https://lofisu.github.io/lofibot-design/'
    pixel = edition == 'pixel'
    url = root + ('pixel/' if pixel else '')
    style = '像素版' if pixel else '圆润 Q 版'
    title = f'孤独摇滚！{style} GIF | LofiBot Design'
    description = (f'浏览和下载 {characters * actions} 张《孤独摇滚！》{style}动图。'
                   f'{characters} 位角色、{actions} 种动作与 {scenes} 组演出预览。')
    image = root + 'banners/night-sprint.png'
    tags = {
        'name': {'description': description, 'twitter:card': 'summary_large_image',
                 'twitter:title': title, 'twitter:description': description,
                 'twitter:image': image, 'twitter:image:alt': 'LofiBot 夜间疾速横幅'},
        'property': {'og:type': 'website', 'og:site_name': 'LofiBot Design',
                     'og:title': title, 'og:description': description, 'og:url': url,
                     'og:image': image, 'og:locale': 'zh_CN', 'og:image:alt': 'LofiBot 夜间疾速横幅'},
    }
    metadata = [f'<link rel="canonical" href="{url}">']
    metadata.extend(f'<meta {attribute}="{key}" content="{escape(value, quote=True)}">'
                    for attribute, fields in tags.items() for key, value in fields.items())
    structured = {'@context': 'https://schema.org', '@type': 'CollectionPage',
                  'url': url, 'name': title, 'description': description, 'inLanguage': 'zh-CN',
                  'isPartOf': {'@type': 'WebSite', 'name': 'LofiBot Design', 'url': root},
                  'about': {'@type': 'SoftwareSourceCode', 'name': 'LofiBot Design',
                            'codeRepository': 'https://github.com/LofiSu/lofibot-design',
                            'license': 'https://spdx.org/licenses/MIT.html'}}
    metadata.append('<script type="application/ld+json">' +
                    json.dumps(structured, ensure_ascii=False) + '</script>')
    return escape(title), '\n'.join(metadata)


def preview(kit, output):
    title = escape(kit.get('title', 'Anime Avatar GIFs'))
    lang = escape(kit.get('lang', 'en'), quote=True)
    chinese = lang.startswith('zh')
    first_action = next(iter(kit['actions']))
    showcase = kit.get('showcase')
    spotlight = tuple(key for key in ('opening', 'practice', 'duet', 'solo', 'chorus', 'encore')
                      if showcase and key in kit['actions'])
    page_title, metadata = (showcase_metadata(showcase, len(kit['characters']), len(kit['actions']), len(spotlight))
                            if showcase else (title, ''))
    project = ''
    if showcase:
        project = (Path(__file__).resolve().parents[1]/'assets'/'showcase-project.html').read_text(encoding='utf-8')
    figures, posters = [], []
    fallback_colors = ('#ffb9d4', '#f9df87', '#a9cafa', '#f5aaa8')
    for index, char in enumerate(kit['characters']):
        identifier = char['id']
        name = escape(char['name'])
        file = f'{identifier}-{first_action}.gif'
        still = f'poster-{identifier}.png'
        ffmpeg('-i', output/file, '-frames:v', 1, '-update', 1, output/still)
        hero = still
        if kit.get('poster_cutout'):
            hero = f'hero-{identifier}.png'
            make_poster_cutout(output/still, output/hero)
        color = char.get('color', fallback_colors[index % len(fallback_colors)])
        if not re.fullmatch(r'#[0-9a-fA-F]{6}', color):
            raise ValueError(f'invalid preview color for {identifier}')
        alternative = '下载 GIF' if chinese else 'Download GIF'
        download = f'<a download href="{file}">{alternative}</a>'
        figures.append(f'<figure style="--band:{color}"><img src="{file}" alt="{name}" loading="lazy" data-still="{still}" data-character="{identifier}"><figcaption><strong>{name}</strong>{download}</figcaption></figure>')
        stage_image = f'<img class="stage-clip" alt="" data-stage-character="{identifier}">' if spotlight else ''
        posters.append(f'<div class="poster-cell" style="--band:{color}"><div class="stage-image"><img src="{hero}" alt="">{stage_image}</div><span>{name}</span></div>')
    template = (Path(__file__).resolve().parents[1]/'assets'/'preview.html').read_text(encoding='utf-8')
    source_url = kit.get('source_url', '')
    source_link = ''
    if source_url.startswith('https://'):
        source_link = f'<a href="{escape(source_url, quote=True)}">{"获取 Skill" if chinese else "Get the skill"}</a>'
    if showcase:
        root = '../' if showcase == 'pixel' else './'
        nav_items = [('rounded', '圆润 Q 版', root), ('pixel', '像素版', root + 'pixel/'),
                     ('banners', 'Banner', root + 'banners/')]
        nav = ''.join(
            f'<a href="{href}"' + (' aria-current="page"' if key == showcase else '') + f'>{label}</a>'
            for key, label, href in nav_items
        ) + source_link.replace('获取 Skill', '设计 Skill')
    else:
        nav = f'<a href="#gallery">{"动图展台" if chinese else "GIF gallery"}</a>'
    related_link = ''
    related = kit.get('related_gallery')
    if related:
        href = related['href']
        if not re.fullmatch(r'(?:\.\./|[a-z0-9-]+/)', href):
            raise ValueError('related_gallery.href must be a relative parent or sibling gallery path')
        related_link = f'<a class="related" href="{href}">{escape(related["label"])}</a>'
    stage_controls = ''
    if spotlight:
        cues = ''.join(f'<button type="button" data-cue="{key}" aria-pressed="false">{escape(kit["actions"][key]["label"])}</button>'
                       for key in spotlight)
        if cues:
            stage_controls = (
                '<div class="stage-controls" hidden>'
                '<div class="stage-cues" role="group" aria-label="演出片段">' + cues + '</div>'
                '<button class="stage-pause" type="button">暂停预览</button></div>'
            )
    count = len(figures) * len(kit['actions'])
    meta = (f'{len(figures)} 位角色 · {len(kit["actions"])} 种动作 · {count} GIF'
            if chinese else f'{len(figures)} characters · {len(kit["actions"])} actions · {count} GIFs')
    replacements = {
        '__TITLE__': title, '__PAGE_TITLE__': page_title, '__METADATA__': metadata, '__LANG__': lang, '__FIGURES__': '\n'.join(figures),
        '__META__': meta, '__POSTER__': ''.join(posters), '__CAST_SIZE__': str(len(figures)),
        '__CATEGORY__': '动作类别' if chinese else 'Category',
        '__SEARCH__': '搜索动作' if chinese else 'Search actions',
        '__GALLERY__': '动图展台' if chinese else 'GIF gallery',
        '__BROWSE__': '浏览动图' if chinese else 'Browse GIFs',
        '__BRAND__': escape(kit.get('brand', 'Avatar Kit')),
        '__SUBTITLE__': escape(kit.get('subtitle', 'Animated avatars')),
        '__TAGLINE__': escape(kit.get('tagline', meta)),
        '__FOOTER__': escape(kit.get('credit', 'Built with Anime Avatar GIFs')),
        '__NAV_LABEL__': '主导航' if chinese else 'Main navigation',
        '__NAV__': nav if showcase else nav + related_link + source_link,
        '__STAGE_CONTROLS__': stage_controls, '__PROJECT__': project,
        '__SHOWCASE__': 'class="showcase"' if showcase else '',
        '__RENDERING__': 'pixelated' if kit.get('scale', 'nearest') == 'nearest' else 'auto',
        '__ACTIONS__': json.dumps({key: {field: action[field] for field in ('label','category','loop')}
                                  for key, action in kit['actions'].items()}, ensure_ascii=False).replace('<', '\\u003c'),
    }
    template = re.sub(r'__[A-Z_]+__', lambda match: replacements[match[0]], template)
    (output/'index.html').write_text(template, encoding='utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--jobs', type=int, default=4)
    args = parser.parse_args()
    if shutil.which('ffmpeg') is None:
        parser.error('ffmpeg must be installed and on PATH')
    if args.jobs < 1:
        parser.error('--jobs must be positive')
    kit, size, atlases = read_kit(args.manifest.resolve())
    args.output.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = [pool.submit(build_character, col, character, kit, size, atlases, args.output)
                   for col, character in enumerate(kit['characters'])]
        for result in results:
            result.result()
    preview(kit, args.output)


if __name__ == '__main__':
    main()
