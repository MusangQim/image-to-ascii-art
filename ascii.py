from PIL import Image
import sys
import cv2

# 4) CLI arguments and Save in txt file + 'color' argument
if len(sys.argv) not in (3, 4):
    print("Usage: python3 ascii.py <image|webcam> <width> [color]")
    sys.exit(1)
filename = sys.argv[1]
new_width = int(sys.argv[2])
color = len(sys.argv) == 4 and sys.argv[3] == "color"
chars = " .:-=+*#%@"

# 5) Open Webcam and convert to ASCII art
if filename == "webcam":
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
            
            # 6) Color ASCII for webcam
            lines = []
            colored = []
            for y in range(new_height):
                line = ""
                cline = ""
                for x in range(new_width):
                    pixel = gray[y, x]
                    index = int(pixel / 255 * (len(chars) - 1))
                    ch = chars[index]
                    line += ch
                    b, g, r = small[y, x]
                    cline += f"\033[38;2;{int(r)};{int(g)};{int(b)}m{ch}"
                lines.append(line)
                colored.append(cline + "\033[0m")
            print("\033[H" + "\n".join(colored if color else lines),
                  flush=True)
    finally:
        cap.release()
else:
    # Combination 1+2+3+5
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
    img_rgb = img_small.convert("RGB")
    print("New size:", img_gray.size)
    print("New mode:", img_gray.mode)

    # 3) Map pixel convert to character print in ASCII
    lines = []
    colored = []
    for y in range(new_height):
        line = ""
        cline = ""
        for x in range(new_width):
            img_pixel = img_gray.getpixel((x, y))
            assert isinstance(img_pixel, int)
            index = int(img_pixel / 255 * (len(chars) - 1))
            ch = chars[index]
            line += ch

            # 6) Color ASCII for image
            rgb_pixel = img_rgb.getpixel((x, y))
            assert isinstance(rgb_pixel, tuple)
            r, g, b = rgb_pixel[:3]
            cline += f"\033[38;2;{r};{g};{b}m{ch}"
        lines.append(line)
        colored.append(cline + "\033[0m")
    print("\n".join(colored if color else lines))

    with open("output.txt", "w") as f:
        f.write("\n".join(lines))
