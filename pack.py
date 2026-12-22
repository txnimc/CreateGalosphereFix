"""Writes dist/Create Galosphere Fix <version>.zip.  python pack.py <version>"""
import pathlib, sys, zipfile
root = pathlib.Path(__file__).parent
out = root / "dist" / f"Create Galosphere Fix {sys.argv[1]}.zip"
out.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted((root / "pack").rglob("*")):
        if f.is_file(): z.write(f, f.relative_to(root / "pack").as_posix())
print(out)
