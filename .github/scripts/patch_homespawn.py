from pathlib import Path
import zipfile

archive = Path("home-spawn.zip")
if not archive.exists():
    raise SystemExit("home-spawn.zip is missing")

with zipfile.ZipFile(archive) as zf:
    zf.extractall(".")

main = Path("HomeSpawn/src/main/java/com/homespawn/HomeSpawn.java")
if not main.exists():
    raise SystemExit("Original HomeSpawn.java was not found in home-spawn.zip")

source = main.read_text(encoding="utf-8")
old = 'acceptedMinecraftVersions = "[1.12.2]"'
new = 'acceptedMinecraftVersions = "[1.11.2]"'
if old not in source:
    raise SystemExit("Expected 1.12.2 compatibility annotation was not found; refusing to guess.")
source = source.replace(old, new, 1)
main.write_text(source, encoding="utf-8")
