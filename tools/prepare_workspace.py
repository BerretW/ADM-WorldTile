#!/usr/bin/env python3
"""Build a disposable, pinned integration workspace for this product."""
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PIN = (ROOT / "ADM_REVISION").read_text().strip()
PRODUCT = "appartus_world_tile"
EXTRA = ["tools/build_world_tile.py"]
TARGET = ROOT / ".workspace"

def run(*args, cwd=None):
    subprocess.run(args, cwd=cwd, check=True)

def main():
    if not re.fullmatch(r"[a-f0-9]{40}", PIN):
        raise SystemExit("ADM_REVISION must be a full Git commit SHA")
    if TARGET.exists():
        if not (TARGET / ".adm-product-workspace").is_file():
            raise SystemExit("Refusing to overwrite an unmarked .workspace")
        shutil.rmtree(TARGET)
    # Build in a temporary directory, then rename only a successful checkout.
    with tempfile.TemporaryDirectory(prefix=".adm-build-", dir=ROOT) as temp:
        work = Path(temp) / "workspace"
        run("git", "init", str(work))
        run("git", "fetch", "--depth=1", "https://github.com/BerretW/ADM.git", PIN, cwd=work)
        run("git", "checkout", "--detach", "FETCH_HEAD", cwd=work)
        product = work / PRODUCT
        if product.exists():
            shutil.rmtree(product)
        shutil.copytree(ROOT / PRODUCT, product, ignore=shutil.ignore_patterns(
            "node_modules", ".venv", "__pycache__", "*.pyc", ".git", "dist", "build"))
        for path in EXTRA:
            dest = work / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / path, dest)
        run("git", "add", "-f", PRODUCT, *EXTRA, cwd=work)
        (work / ".adm-product-workspace").write_text(PIN + "\n")
        work.rename(TARGET)
    print("Prepared", TARGET)

if __name__ == "__main__":
    main()

