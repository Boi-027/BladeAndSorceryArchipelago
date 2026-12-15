"""Build the launcher into a single exe with PyInstaller."""

import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parent
PAYLOAD = HERE / "payload"
DIST = ROOT / "dist"


def build_payload():
    """Gather all release files into launcher/payload/."""
    PAYLOAD.mkdir(exist_ok=True)

    # Mod DLLs from build output
    build_dir = ROOT / "BASArchipelago" / "bin" / "Release" / "net472"
    if not build_dir.exists():
        print(f"ERROR: Build the mod first — {build_dir} not found")
        sys.exit(1)

    for f in build_dir.glob("*.dll"):
        shutil.copy2(f, PAYLOAD / f.name)

    # Mod metadata
    for name in ["manifest.json", "archipelago_config.json"]:
        src = ROOT / "BASArchipelago" / name
        if src.exists():
            shutil.copy2(src, PAYLOAD / name)

    # apworld
    worlds_dir = ROOT / "worlds" / "blade_and_sorcery"
    if worlds_dir.exists():
        apworld = PAYLOAD / "blade_and_sorcery.apworld"
        import zipfile
        with zipfile.ZipFile(apworld, "w", zipfile.ZIP_DEFLATED) as zf:
            for f in worlds_dir.rglob("*"):
                if f.is_file() and "__pycache__" not in str(f):
                    zf.write(f, f.relative_to(worlds_dir))

    print(f"Payload ready: {list(PAYLOAD.iterdir())}")


def build_exe():
    """Run PyInstaller."""
    subprocess.check_call([
        sys.executable, "-m", "PyInstaller",
        "--onefile",
        "--windowed",
        "--name", "BAS.AP.Launcher",
        "--add-data", f"{PAYLOAD};payload",
        "--distpath", str(DIST),
        "--workpath", str(HERE / "build"),
        "--specpath", str(HERE),
        "--clean",
        str(HERE / "launcher.py"),
    ])
    print(f"\nDone! → {DIST / 'BAS.AP.Launcher.exe'}")


if __name__ == "__main__":
    build_payload()
    build_exe()
