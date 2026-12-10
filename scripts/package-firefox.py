"""Write a reproducible unsigned Firefox test package."""
import json
from pathlib import Path
import sys
import zipfile


bundle, output = map(Path, sys.argv[1:])
manifest = json.loads((bundle / "manifest.json").read_text())
required = [
    "LICENSE",
    manifest["background"]["page"],
    "src/pairing/index.html",
    "src/firefox/wrong-network.html",
    manifest["browser_action"]["default_popup"],
    manifest["options_ui"]["page"],
    *manifest["icons"].values(),
    *(path for script in manifest["content_scripts"] for path in script["js"]),
]
for name in required:
    if not (bundle / name).is_file():
        raise FileNotFoundError(name)

temporary = output.with_suffix(".tmp")
with zipfile.ZipFile(temporary, "w") as archive:
    for path in sorted(bundle.rglob("*")):
        if path.is_file():
            entry = zipfile.ZipInfo(path.relative_to(bundle).as_posix())
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED)

temporary.replace(output)
print(output)
