import os
import re
import csv
from collections import defaultdict


def group_images_simple(folder_path, output_csv="image_groups.csv"):
    """Упрощённая версия с двумя колонками"""

    image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff', '.webp'}
    groups = defaultdict(list)
    pattern = re.compile(r'^(.*?)(?:_\d+)?$')

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        if os.path.isfile(file_path):
            name, ext = os.path.splitext(filename)
            if ext.lower() in image_extensions:
                match = pattern.match(name)
                if match:
                    groups[match.group(1)].append(filename)

    # Назначаем номера группам
    group_numbers = {}
    for i, base_name in enumerate(sorted(groups.keys()), 1):
        group_numbers[base_name] = i

    # Записываем CSV с двумя колонками
    with open(output_csv, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['filename', 'group'])

        for base_name in sorted(groups.keys()):
            for filename in sorted(groups[base_name]):
                writer.writerow([filename, group_numbers[base_name]])

    print(f"Создан файл: {output_csv}")
    print(f"Групп: {len(group_numbers)}, Файлов: {sum(len(f) for f in groups.values())}")


if __name__ == "__main__":
    group_images_simple("512-full")
