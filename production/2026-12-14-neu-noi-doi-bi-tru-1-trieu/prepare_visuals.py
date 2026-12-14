"""Split the four approved reference sheets into renderable portrait plates."""
from pathlib import Path
import sys
from PIL import Image

root = Path(__file__).resolve().parent
out = root/"visuals"
out.mkdir(exist_ok=True)
for letter, source in zip("ABCD", sys.argv[1:], strict=True):
    with Image.open(source) as source_image:
        width, height = source_image.size
        for i in range(4):
            col,row = i%2,i//2
            box=(col*width//2+2, row*height//2+2, (col+1)*width//2-2, (row+1)*height//2-2)
            source_image.crop(box).convert("RGB").save(out/f"{letter}{i+1}.png")

