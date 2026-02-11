from tkinter import *
from PIL import Image, ImageTk, ImageSequence
from pathlib import Path
import random


root = Tk()
root.title("Canvas Image Viewer")


# Settings
CANVAS_HEIGHT = 1000
CANVAS_WIDTH = 1600
CANVAS2_WIDTH = 300

current_index = 0
gallery_index = 0

image_extensions = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tiff", ".webp"}
image_paths = [
    str(p.resolve())
    for p in Path('.').iterdir()
    if p.is_file() and p.suffix.lower() in image_extensions
]

# Root directory
root_dir = Path("./gallery")
random_files = []

# Iterate over all directories recursively
for directory in root_dir.rglob("*"):
    if directory.is_dir():
        # List all files in this directory
        files = [f for f in directory.iterdir() if f.is_file() and f.suffix.lower() in image_extensions]
        if files:
            random_file = random.choice(files)
            random_files.append(random_file)
random.shuffle(random_files)


# Load & resize images
def load_image(path):
    """
    Loads an image (including animated GIF).
    Returns a dict:
    {
        "frames": [PhotoImage, PhotoImage, ...],
        "durations": [delay_ms, delay_ms, ...],
        "is_animated": True/False
    }
    """
    img = Image.open(path)

    # Get frames for GIFs or single frame for others
    frames = []
    durations = []

    try:
        # Try iterating frames (works for GIF and multi-frame formats)
        for frame in ImageSequence.Iterator(img):
            # Resize frame to fit
            frame = resize_to_canvas(frame)

            frames.append(ImageTk.PhotoImage(frame))

            # frame.info.get("duration", 100) gives delay in ms
            durations.append(frame.info.get("duration", 100))

        is_animated = len(frames) > 1

    except Exception:
        # Not an animated image, just single frame
        frame = resize_to_canvas(img)
        frames = [ImageTk.PhotoImage(frame)]
        durations = [100]
        is_animated = False

    return {
        "frames": frames,
        "durations": durations,
        "is_animated": is_animated
    }

def resize_to_canvas(img):
    # Resizes PIL image to fit inside the canvas while keeping aspect ratio.
    w, h = img.size
    scale = min(CANVAS_WIDTH / w, CANVAS_HEIGHT / h)
    new_w = int(w * scale)
    new_h = int(h * scale)
    return img.resize((new_w, new_h), Image.LANCZOS)



# Canvas
canvas = Canvas(root, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg="black")
canvas.grid(row=0, column=1, columnspan=15, rowspan=10)

canvas2 = Canvas(root, width=CANVAS2_WIDTH, height=CANVAS_HEIGHT, bg="#d9d9d9")
canvas2.grid(row=0, column=0, columnspan=1, rowspan=10)

canvas_img = canvas.create_image(
    CANVAS_HEIGHT // 2,
    CANVAS_WIDTH // 2,
    anchor="center"
)


def resize_and_crop(image_path, output_size):
    """
    Resize an image to fit output_size (width, height) exactly by cropping extra parts.
    """
    img = Image.open(image_path)
    target_width, target_height = output_size

    # Calculate the target aspect ratio
    target_ratio = target_width / target_height
    img_ratio = img.width / img.height

    # Crop to match the target aspect ratio
    if img_ratio > target_ratio:
        # Image is wider than target, crop width
        new_width = int(img.height * target_ratio)
        left = (img.width - new_width) / 2
        right = left + new_width
        top = 0
        bottom = img.height
    else:
        # Image is taller than target, crop height
        new_height = int(img.width / target_ratio)
        top = (img.height - new_height) / 2
        bottom = top + new_height
        left = 0
        right = img.width

    img_cropped = img.crop((left, top, right, bottom))

    # Resize to the exact output size
    img_resized = img_cropped.resize((target_width, target_height), Image.LANCZOS)

    return img_resized

def set_path(orig_path):
    base_dir = orig_path.parent
    global image_paths
    image_paths = [
    str(p.resolve())
    for p in Path(base_dir).iterdir()
    if p.is_file() and p.suffix.lower() in image_extensions
    ]
    set_gallery()
    global current_index
    current_index = random.randrange(0, len(image_paths))
    show_image()
    update_buttons()


# Buttons

def set_gallery():
    global gallery_index
    if (index_exists(0)):
        btn0["state"] = NORMAL
    if (index_exists(1)):
        btn1["state"] = NORMAL
    if (index_exists(2)):
        btn2["state"] = NORMAL
    if (index_exists(3)):
        btn3["state"] = NORMAL
    if (index_exists(4)):
        btn4["state"] = NORMAL
    if (index_exists(5)):
        btn5["state"] = NORMAL
    if (index_exists(6)):
        btn6["state"] = NORMAL
    if (index_exists(7)):
        btn7["state"] = NORMAL
    if (index_exists(8)):
        btn8["state"] = NORMAL
    if (index_exists(9)):
        btn9["state"] = NORMAL
    if gallery_index == 0:
        btn0["state"] = DISABLED
    if gallery_index == 1:
        btn1["state"] = DISABLED
    if gallery_index == 2:
        btn2["state"] = DISABLED
    if gallery_index == 3:
        btn3["state"] = DISABLED
    if gallery_index == 4:
        btn4["state"] = DISABLED
    if gallery_index == 5:
        btn5["state"] = DISABLED
    if gallery_index == 6:
        btn6["state"] = DISABLED
    if gallery_index == 7:
        btn7["state"] = DISABLED
    if gallery_index == 8:
        btn8["state"] = DISABLED
    if gallery_index == 9:
        btn9["state"] = DISABLED


def index_exists(idx):
    return 0 <= idx < len(random_files)

if (index_exists(0)):
    img0 = resize_and_crop(random_files[0], (250, 85))
    photo0 = ImageTk.PhotoImage(img0)
    btn0 = Button(root, image=photo0, text="option", command=lambda: set_path(random_files[0]))
    gallery_index = 0
    btn0.image = photo0
    btn0.grid(row=0, column=0)

if (index_exists(1)):
    img1 = resize_and_crop(random_files[1], (250, 85))
    photo1 = ImageTk.PhotoImage(img1)
    btn1 = Button(root, image=photo1, text="option", command=lambda: set_path(random_files[1]))
    gallery_index = 1
    btn1.image = photo1
    btn1.grid(row=1, column=0)

if (index_exists(2)):
    img2 = resize_and_crop(random_files[2], (250, 85))
    photo2 = ImageTk.PhotoImage(img2)
    btn2 = Button(root, image=photo2, text="option", command=lambda: set_path(random_files[2]))
    gallery_index = 2
    btn2.image = photo2
    btn2.grid(row=2, column=0)

if (index_exists(3)):
    img3 = resize_and_crop(random_files[3], (250, 85))
    photo3 = ImageTk.PhotoImage(img3)
    btn3 = Button(root, image=photo3, text="option", command=lambda: set_path(random_files[3]))
    gallery_index = 3
    btn3.image = photo3
    btn3.grid(row=3, column=0)

if (index_exists(4)):
    img4 = resize_and_crop(random_files[4], (250, 85))
    photo4 = ImageTk.PhotoImage(img4)
    btn4 = Button(root, image=photo4, text="option", command=lambda: set_path(random_files[4]))
    gallery_index = 4
    btn4.image = photo4
    btn4.grid(row=4, column=0)

if (index_exists(5)):
    img5 = resize_and_crop(random_files[5], (250, 85))
    photo5 = ImageTk.PhotoImage(img5)
    btn5 = Button(root, image=photo5, text="option", command=lambda: set_path(random_files[5]))
    gallery_index = 5
    btn5.image = photo5
    btn5.grid(row=5, column=0)

if (index_exists(6)):
    img6 = resize_and_crop(random_files[6], (250, 85))
    photo6 = ImageTk.PhotoImage(img6)
    btn6 = Button(root, image=photo6, text="option", command=lambda: set_path(random_files[6]))
    gallery_index = 6
    btn6.image = photo6
    btn6.grid(row=6, column=0)

if (index_exists(7)):
    img7 = resize_and_crop(random_files[7], (250, 85))
    photo7 = ImageTk.PhotoImage(img7)
    btn7 = Button(root, image=photo7, text="option", command=lambda: set_path(random_files[7]))
    gallery_index = 7
    btn7.image = photo7
    btn7.grid(row=7, column=0)

if (index_exists(8)):
    img8 = resize_and_crop(random_files[8], (250, 85))
    photo8 = ImageTk.PhotoImage(img8)
    btn8 = Button(root, image=photo8, text="option", command=lambda: set_path(random_files[8]))
    gallery_index = 8
    btn8.image = photo8
    btn8.grid(row=8, column=0)

if (index_exists(9)):
    img9 = resize_and_crop(random_files[9], (250, 85))
    photo9 = ImageTk.PhotoImage(img9)
    btn9 = Button(root, image=photo9, text="option", command=lambda: set_path(random_files[9]))
    gallery_index = 9
    btn9.image = photo9
    btn9.grid(row=9, column=0)

imgb = Image.open("src/back.png")
imgb = imgb.resize((50, 50))
photob = ImageTk.PhotoImage(imgb)

imgf = Image.open("src/forward.png")
imgf = imgf.resize((50, 50))
photof = ImageTk.PhotoImage(imgf)

# Animation handling
animation_after_id = None
frame_index = 0


def show_frame(img_info):
    """For animated GIFs: cycle through frames."""
    global frame_index, animation_after_id

    if not img_info["is_animated"]:
        return  # no animation needed

    frame = img_info["frames"][frame_index]
    delay = img_info["durations"][frame_index]

    canvas.itemconfig(canvas_img, image=frame)
    canvas.image = frame
    frame_index = (frame_index + 1) % len(img_info["frames"])

    animation_after_id = root.after(delay, show_frame, img_info)


def show_image():
    """Show static image or start animation if GIF."""
    global animation_after_id, frame_index

    # Stop previous animation
    if animation_after_id is not None:
        root.after_cancel(animation_after_id)

    img_info = load_image(image_paths[current_index])

    frame_index = 0
    canvas.itemconfig(canvas_img, image=img_info["frames"][0])
    canvas.image = img_info["frames"][0]
    canvas.coords(canvas_img, CANVAS_WIDTH // 2, CANVAS_HEIGHT // 2)

    # Start animation if needed
    if img_info["is_animated"]:
        show_frame(img_info)


# Navigation
def forward():
    global current_index
    if current_index < len(image_paths) - 1:
        current_index += 1
        show_image()
    update_buttons()


def back():
    global current_index
    if current_index > 0:
        current_index -= 1
        show_image()
    update_buttons()


def update_buttons():
    back_button["state"] = NORMAL if current_index > 0 else DISABLED
    forward_button["state"] = NORMAL if current_index < len(image_paths) - 1 else DISABLED

def gallery_down():
    global gallery_index
    if gallery_index >= 9 or gallery_index >= len(random_files)-1:
        gallery_index = 0
        set_path(random_files[gallery_index])
    else:
        gallery_index += 1
        set_path(random_files[gallery_index])

def gallery_up():
    global gallery_index
    if gallery_index <= 0:
        if len(random_files)-1 > 9:
            gallery_index = 9
            set_path(random_files[gallery_index])
        else:
            gallery_index = len(random_files)-1
            set_path(random_files[gallery_index])
    else:
        gallery_index -= 1
        set_path(random_files[gallery_index])

# Buttons

back_button = Button(root, image=photob, text="<< Back", command=back, state=DISABLED)
back_button.image = photob
forward_button = Button(root, image=photof, text="Forward >>", command=forward)
forward_button.image = photof
back_button.grid(row=5, column=1)
forward_button.grid(row=5, column=15)

def move(event):
    if event.keysym == "Up":
        gallery_up()
    elif event.keysym == "Down":
        gallery_down()
    elif event.keysym == "Left":
        back()
    elif event.keysym == "Right":
        forward()

root.bind("<Up>", move)
root.bind("<Down>", move)
root.bind("<Left>", move)
root.bind("<Right>", move)


# Display first image
show_image()

root.mainloop()
