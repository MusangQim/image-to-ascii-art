from PIL import Image

img = Image.open("test.jpg")

width, height = img.size
print("Width :", width)
print("Height:", height)
print("Mode  :", img.mode)
