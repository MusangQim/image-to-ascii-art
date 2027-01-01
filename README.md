# Image to ASCII Art

A small Python command-line tool that turns images into ASCII art, and turns your webcam into a live ASCII video feed right in the terminal.

Everything lives in a single file (`ascii.py`) and is built step by step as a learning project.

![Demo](assets/demo-imgtoascii-webcam.gif)

## Features

- Convert any image (JPG, PNG, etc.) to ASCII art
- Choose the output width from the command line
- Save the result to `output.txt`
- Live webcam mode, rendered in the terminal in real time
- Aspect ratio correction, so the art is not stretched

## How It Works

An image is a grid of pixels, and each pixel has a brightness from 0 (black) to 255 (white). The tool maps each brightness value to a character:

```
brightness:  0 ------------------------------ 255
             dark                            light
char:        " "  .  :  -  =  +  *  #  %  @
```

The pipeline:

```
[image / webcam frame]
        |
        v  resize (width from CLI, height auto-corrected)
[small image]
        |
        v  convert to grayscale (0..255 per pixel)
[gray image]
        |
        v  pixel brightness -> character
[ASCII lines]
        |
        v  print to terminal (+ save to output.txt in image mode)
```

Terminal characters are roughly twice as tall as they are wide, so the height is halved:

```
new_height = height / width * new_width * 0.5
```

## Requirements

- Python 3.8+
- [Pillow](https://pypi.org/project/pillow/) (image mode)
- [opencv-python](https://pypi.org/project/opencv-python/) (webcam mode)

## Installation

```bash
git clone https://github.com/<your-username>/image-to-ascii-art.git
cd image-to-ascii-art
pip install pillow opencv-python
```

## Usage

```
python3 ascii.py <image | webcam> <width>
```

### Image mode

![Image Demo](assets/demo-imgtoascii-image.png)

```bash
python3 ascii.py <filename>.jpg 80
```

- Prints the ASCII art in the terminal
- Saves it to `output.txt`

### Webcam mode

![Webcam Demo](assets/demo-imgtoascii-webcam.gif)

```bash
python3 ascii.py webcam 60
```

- Shows your webcam as live ASCII art
- Press `Ctrl+C` to stop

### Arguments

| Argument | Description |
|----------|-------------|
| `<image \| webcam>` | Path to an image file, or the word `webcam` |
| `<width>` | Output width in characters (e.g. 60 to 120) |

## Tips

- If the image looks inverted (negative), reverse the character set in `ascii.py`:
  - Dark terminal background: `chars = " .:-=+*#%@"`
  - Light terminal background: `chars = "@%#*+=-:. "`
- Zoom out your terminal (`Ctrl` + `-`) for a more detailed result.
- In webcam mode, a smaller width (40 to 60) reduces flicker.
- Good lighting gives much clearer webcam output.
- Images with strong contrast convert best.

## Project Progress

| Step | Goal |
|------|------|
| EX00 | Load an image and print its size and mode |
| EX01 | Resize and convert to grayscale |
| EX02 | Map pixel brightness to ASCII characters |
| EX03 | CLI arguments and save output to a file |
| EX04 | Live webcam ASCII |

## Ideas for Next Steps

- Save a webcam frame to a text file on key press
- Colored ASCII output using ANSI colors
- Simple GUI with Tkinter
- Package as an `.exe` with PyInstaller
- Rewrite in C (read PPM images) as a low-level challenge

## Built With

- [Python](https://www.python.org/)
- [Pillow](https://python-pillow.org/)
- [OpenCV](https://opencv.org/)
