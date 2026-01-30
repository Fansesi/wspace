import numpy as np
import texttoimage
from PIL import Image


def create_writing(text: str, font_size: int):
    texttoimage.convert(
        text,
        image_file="imgs/hidden_text.png",
        font_size=font_size,
        color="black",
    )
    return Image.open("imgs/hidden_text.png")


def hide_image(paragraph: str, width: int, image: np.ndarray):
    CANVAS_SHAPE = [width, 0, 4]  # Y will updated based on the hidden text

    image = (
        np.array(image) == 0
    )  # Convert to boolean mask (black pixels as True)

    image_uint8 = (image * 255).astype(np.uint8)
    Image.fromarray(image_uint8).save("imgs/thresholded.png")

    CANVAS_SHAPE = image.shape

    canvas = np.full(CANVAS_SHAPE, "0", dtype=str)
    canvas[image] = " "  # Mark hidden areas
    # canvas = canvas[:, :, 3]
    canvas = canvas.flatten()

    paragraph = paragraph.replace("\n", "")

    if len(paragraph) < len(canvas):
        while len(paragraph) < len(canvas):
            paragraph += paragraph

    i = 0
    for j, place in enumerate(canvas):
        if place == "0":
            canvas[j] = paragraph[i]
            i += 1

    canvas = canvas.reshape(CANVAS_SHAPE[0], CANVAS_SHAPE[1])

    np.savetxt("output.txt", canvas, fmt="%s", delimiter="")


def hide_text(paragraph: str, width: int, text: str):
    CANVAS_SHAPE = [width, 0, 4]  # Y will updated based on the hidden text

    image = create_writing(text, CANVAS_SHAPE[0])

    image = (
        np.array(image) > 64
    )  # Convert to boolean mask (black pixels as True)
    image = image[3:, :, :]
    CANVAS_SHAPE = image.shape

    canvas = np.full(CANVAS_SHAPE, "0", dtype=str)

    # Step 4: Apply mask to canvas
    canvas[image] = " "  # Mark hidden areas
    canvas = canvas[:, :, 3]
    canvas = canvas.flatten()

    # if len(paragraph) < len(canvas):
    #     paragraph += "_" * (len(canvas) - len(paragraph))
    paragraph = paragraph.replace("\n", "")
    if len(paragraph) < len(canvas):
        while len(paragraph) < len(canvas):
            paragraph += paragraph

    i = 0
    for j, place in enumerate(canvas):
        if place == "0":
            canvas[j] = paragraph[i]
            i += 1

    canvas = canvas.reshape(CANVAS_SHAPE[0], CANVAS_SHAPE[1])

    # Step 9: Save output
    np.savetxt("output.txt", canvas, fmt="%s", delimiter="")
