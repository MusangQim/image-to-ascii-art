from PIL import Image

# 1) Load image and print size
img = Image.open("test.jpg")

width, height = img.size
print("Width :", width)
print("Height:", height)
print("Mode  :", img.mode)

# 2) Resize and convert grayscale
new_width = 100
new_height = int(height / width * new_width * 0.5)
small = img.resize((new_width, new_height))
# Notes:
# 'L' = grayscale
# 'RGB' = true color
# 'RGBA' = true color with transparency
gray = small.convert("L")

print("New size:", gray.size)
print("New mode:", gray.mode)
