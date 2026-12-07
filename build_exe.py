from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
script = ROOT / "NetScanNotebook.py"
icon = ROOT / "app_icon.ico"

cmd = [
    sys.executable,
    "-m",
    "PyInstaller",
    "--onefile",
    "--windowed",
    "--noconsole",
    "--clean",
    "--name",
    "NetScanNotebook",
    "--icon",
    str(icon),
    str(script),
]

print("Running build command:")
print(" ".join(cmd))
subprocess.run(cmd, cwd=str(ROOT), check=True)
print("\nEXE created in:")
print(ROOT / "dist")
