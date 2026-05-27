import ffmpeg
import os
from pathlib import Path

base_dir = Path.cwd()

input_dir = base_dir / "videos_input"
output_dir = base_dir / "videos_output"

output_dir.mkdir(exist_ok=True)

for input_path in input_dir.iterdir():
    if not input_path.is_file():
        continue

    if input_path.suffix.lower() not in [".mpg", ".mpeg", ".avi", ".mov", ".mkv"]:
        continue

    output_path = output_dir / f"{input_path.stem}.mp4"

    print(f"Converting: {input_path.name} -> {output_path.name}")

    (
        ffmpeg
        .input(str(input_path))
        .output(str(output_path))
        .run(overwrite_output=True)
    )