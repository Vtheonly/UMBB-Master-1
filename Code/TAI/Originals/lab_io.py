"""Dataset access and headless previews for the instructor exercises."""
from pathlib import Path
import re
import sys
import cv2

MODULE = Path(__file__).resolve().parent.parent
DATA = MODULE.parents[1] / "Resources" / "TAI" / "Datasets"
OUTPUT = MODULE / "outputs" / Path(sys.argv[0]).stem


def read_image(relative_path, flags=cv2.IMREAD_COLOR):
    path = DATA / relative_path
    image = cv2.imread(str(path), flags)
    if image is None:
        raise FileNotFoundError(path)
    return image


def save_image(name, image):
    OUTPUT.mkdir(parents=True, exist_ok=True)
    path = OUTPUT / name
    if not cv2.imwrite(str(path), image):
        raise OSError(path)
    print(path)


def preview(title, image):
    name = re.sub(r"[^a-z0-9]+", "_", title.lower()).strip("_")
    save_image(name + ".png", image)
