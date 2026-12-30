"""Gabungkan data, gambar, gaya dan fungsi menjadi satu fail index.html.

Cara guna: sunting data.json, kemudian jalankan  python bina.py
Tiada pakej tambahan diperlukan.
"""
import base64, json, pathlib

sini = pathlib.Path(__file__).resolve().parent
baca = lambda n: (sini / n).read_text(encoding="utf-8")
JENIS = {".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg"}
GUNA = {"lencana", "kulit", "bentang", "udara", "awan", "sapu", "emas", "kuas", "biru", "kuning", "hijau", "atap"}

data = json.loads(baca("data.json"))
gambar = {}
for f in sorted((sini / "gambar").iterdir()):
    if f.suffix in JENIS and (f.stem in GUNA or f.stem.startswith(("foto-", "k_", "u_"))):
        gambar[f.stem] = f"data:{JENIS[f.suffix]};base64," + base64.b64encode(f.read_bytes()).decode()
tiada = [s["id"] for s in data["staf"] if "foto-" + s["id"] not in gambar]
if tiada:
    raise SystemExit(f"Foto tiada untuk: {tiada}")

padat = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
html = baca("templat.html")
for tanda, isi in (("%%GAYA%%", baca("gaya.css")), ("%%FUNGSI%%", baca("fungsi.js")), ("%%DATA%%", padat(data)), ("%%GAMBAR%%", padat(gambar))):
    html = html.replace(tanda, isi, 1)
keluar = sini.parent / "index.html"
keluar.write_text(html, encoding="utf-8", newline="\n")
print(f"Siap: {keluar.name}, {keluar.stat().st_size / 1e6:.1f} MB")
