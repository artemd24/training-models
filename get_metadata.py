import sys
import os
import json
import subprocess
from PIL import Image
from hachoir.parser import createParser
from hachoir.metadata import extractMetadata

def print_header(title):
    print("\n" + "=" * 80)
    print(title)
    print("=" * 80)

def run_exiftool(path):
    print_header("EXIFTOOL (EXIF / XMP / IPTC / ICC / etc)")

    try:
        result = subprocess.run(
            ["exiftool", "-a", "-u", "-g", "-json", path],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        if result.returncode != 0:
            print(result.stderr)
            return

        data = json.loads(result.stdout)[0]
        for k, v in data.items():
            print(f"{k}: {v}")

    except FileNotFoundError:
        print("❌ exiftool не найден. Установи exiftool.")

def run_pillow(path):
    print_header("PILLOW (Basic Image Info)")

    try:
        img = Image.open(path)
        print(f"Format: {img.format}")
        print(f"Size: {img.size}")
        print(f"Mode: {img.mode}")

        exif = img.info.get("exif")
        if exif:
            print("EXIF data present (raw bytes)")
        else:
            print("No EXIF via Pillow")

    except Exception as e:
        print(f"❌ Pillow error: {e}")

def run_hachoir(path):
    print_header("HACHOIR (Low-level file metadata)")

    try:
        parser = createParser(path)
        if not parser:
            print("Не удалось создать парсер")
            return

        metadata = extractMetadata(parser)
        if not metadata:
            print("Метаданные не найдены")
            return

        for line in metadata.exportPlaintext():
            print(line)

    except Exception as e:
        print(f"❌ Hachoir error: {e}")

def run_strings(path):
    print_header("STRINGS (Raw embedded text, optional)")

    try:
        result = subprocess.run(
            ["strings", path],
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True
        )
        print(result.stdout)
    except FileNotFoundError:
        print("strings недоступен в системе")

def main():
    path = "512-full/anastrophyllum michauxii s-165-12-25.jpg"
    if not os.path.exists(path):
        print("Файл не найден")

    print(f"FILE: {os.path.abspath(path)}")
    print(f"SIZE: {os.path.getsize(path)} bytes")

    run_exiftool(path)
    run_pillow(path)
    run_hachoir(path)
    # run_strings(path)

    path = "512-full/anastrophyllum michauxii s-165-12-25_2.jpg"
    if not os.path.exists(path):
        print("Файл не найден")

    print(f"FILE: {os.path.abspath(path)}")
    print(f"SIZE: {os.path.getsize(path)} bytes")

    run_exiftool(path)
    run_pillow(path)
    run_hachoir(path)

if __name__ == "__main__":
    main()
