from PIL import Image
import sys

# 4) CLI arguments and Save in txt file 
if len(sys.argv) != 3:
    print("Usage: python3 ascii.py <image> <width>")
    sys.exit(1)
filename = sys.argv[1]
new_width = int(sys.argv[2])

# 1) Load image and print size
img = Image.open(filename)

width, height = img.size
print("Width :", width)
print("Height:", height)
print("Mode  :", img.mode)

# 2) Resize and convert grayscale
# new_width = 100 - used for testing only (change to new_width in CLI argument)
new_height = int(height / width * new_width * 0.5)
small = img.resize((new_width, new_height))
# Notes:
# 'L' = grayscale
# 'RGB' = true color
# 'RGBA' = true color with transparency
gray = small.convert("L")

print("New size:", gray.size)
print("New mode:", gray.mode)

# 3) Map pixel convert to character print in ASCII
# Dark to Light
# chars = "@%#*+=-:. "
# Light to Dark
chars = " .:-=+*#%@"
lines = []
for y in range(new_height):
    line = ""
    for x in range(new_width):
        pixel = gray.getpixel((x, y))
        assert isinstance(pixel, int)
        index = int(pixel / 255 * (len(chars) - 1))
        line += chars[index]
    print(line)
    lines.append(line)

with open("output.txt", "w") as f:
    f.write("\n".join(lines))
