"""Build NAVI Glass from the published Amber archive (Pillow, rsvg-convert)."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from io import BytesIO
import gzip, hashlib, json, os, struct, subprocess, tarfile, tempfile
from PIL import Image

os.chdir(Path(__file__).resolve().parent)
base, name = 'AmberVGlass', 'NAVIVGlass'
source = Path(f'downloads/{base}-1.0.0.tar.gz')
out = Path(f'downloads/{name}-1.0.0.tar.gz')
checks = Path('SHA256SUMS')
assert f'{hashlib.sha256(source.read_bytes()).hexdigest()}  {source}' in checks.read_text().splitlines()
colors = dict(zip('D99A32 281C09 F7E5C0 33240D F4D9A5 C8A05D FAE8C7 71501B F1D29A'.split(),
                  'EF1833 300913 FFD366 390B12 FFC650 D52937 FFE693 700D1D FFC85A'.split()))


def tint(path, dest):
    text = path.read_text()
    for old, new in colors.items():
        text = text.replace('#'+old, '#'+new)
    dest.parent.mkdir(exist_ok=True, parents=True)
    dest.write_text(text)


def compile_cursor(path):
    # Retain the original TOC, hotspots, frame delays and dimensions verbatim.
    folder = path.parent.parent/'cursors_scalable'/path.name
    frames = json.loads((folder/'metadata.json').read_text())
    buf = bytearray(path.read_bytes())
    count = struct.unpack_from('<I', buf, 12)[0]
    indices = {}
    for i in range(count):
        kind, size, pos = struct.unpack_from('<3I', buf, 16+12*i)
        header, _, _, _, w, h, x, y, delay = struct.unpack_from('<9I', buf, pos)
        assert kind == 0xfffd0002 and w == h == size
        idx = indices.get(size, 0)
        indices[size] = idx+1
        frame = frames[-1 if count == 8 else idx]
        assert delay == frame.get('delay', 0)
        svg = folder/frame['filename']
        png = subprocess.check_output(['rsvg-convert','-w',str(w*2),str(svg)])
        im = Image.open(BytesIO(png)).convert('RGBA').convert('RGBa').resize((w,h), Image.Resampling.LANCZOS)
        raw = im.tobytes('raw','BGRa')
        buf[pos+header:pos+header+len(raw)] = raw
    assert len(indices) == 8
    path.write_bytes(buf)


with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)/name
    with tarfile.open(source) as archive:
        archive.extractall(tmp, filter='data')
    (Path(tmp)/base).rename(root)
    for file in ['index.theme','.v-cursor-collection.json','README.md']:
        p = root/file
        p.write_text(p.read_text().replace('Amber','NAVI').replace('Tested with Plasma/KWin6.8.2 Wayland.', 'Red glass with gold accents, based on Amber V Glass.'))
    for svg in (root/'cursors_scalable').glob('*/*.svg'):
        if not svg.parent.is_symlink():
            tint(svg, svg)
    with ThreadPoolExecutor(6) as pool:
        list(pool.map(compile_cursor, (p for p in (root/'cursors').iterdir() if not p.is_symlink())))
    def normalize(info):
        info.mtime = info.uid = info.gid = 0
        info.uname = info.gname = ''
        return info
    with gzip.GzipFile(str(out),'wb',mtime=0) as gz, tarfile.open(fileobj=gz,mode='w') as archive:
        archive.add(root, arcname=name, filter=normalize)
for svg in (Path('assets')/base).glob('*/*.svg'):
    tint(svg, Path('assets')/name/svg.parent.name/svg.name)
lines = [line for line in checks.read_text().splitlines() if not line.endswith(str(out))]
lines.append(f'{hashlib.sha256(out.read_bytes()).hexdigest()}  {out}')
checks.write_text('\n'.join(lines)+'\n')
print(lines[-1])
