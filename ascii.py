from PIL import Image
import sys
import cv2

# 4) CLI arguments and Save in txt file
if len(sys.argv) != 3:
    print("Usage: python3 ascii.py <image> <width>")
    sys.exit(1)
filename = sys.argv[1]
new_width = int(sys.argv[2])
chars = " .:-=+*#%@"

if filename == "webcam":
    # 5) Open Webcam and convert to ASCII art
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Webcam cannot open")
        sys.exit(1)
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            frame = cv2.flip(frame, 1)
            height_cam, width_cam = frame.shape[:2]
            new_height = int(height_cam / width_cam * new_width * 0.5)
            small = cv2.resize(frame, (new_width, new_height))
            gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
            lines = []
            for y in range(new_height):
                line = ""
                for x in range(new_width):
                    pixel = gray[y, x]
                    index = int(pixel / 255 * (len(chars) - 1))
                    line += chars[index]
                lines.append(line)
            print("\033[H" + "\n".join(lines), flush=True)
    finally:
        cap.release()
else:
    # Combination 1+2+3
    # 1) Load image and print size
    img = Image.open(filename)
    width, height = img.size
    print("Width :", width)
    print("Height:", height)
    print("Mode  :", img.mode)

    # 2) Resize and convert grayscale
    new_height = int(height / width * new_width * 0.5)
    img_small = img.resize((new_width, new_height))
    img_gray = img_small.convert("L")
    print("New size:", img_gray.size)
    print("New mode:", img_gray.mode)

    # 3) Map pixel convert to character print in ASCII
    lines = []
    for y in range(new_height):
        line = ""
        for x in range(new_width):
            pixel = img_gray.getpixel((x, y))
            assert isinstance(pixel, int)
            index = int(pixel / 255 * (len(chars) - 1))
            line += chars[index]
        print(line)
        lines.append(line)

    with open("output.txt", "w") as f:
        f.write("\n".join(lines))
