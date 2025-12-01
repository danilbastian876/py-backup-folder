# Zip a folder into a timestamped archive.
import sys, pathlib, shutil, datetime

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python backup_folder.py FOLDER [BASENAME]")
        raise SystemExit(1)
    root = pathlib.Path(sys.argv[1])
    if not root.is_dir():
        raise SystemExit(f"Not a folder: {root}")
    base = sys.argv[2] if len(sys.argv) >= 3 else root.name
    ts = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    archive_name = f"{base}-{ts}"
    out = shutil.make_archive(archive_name, "zip", root)
    print("Created archive:", out)
