import argparse

from PIL import Image

from hide import hide_image, hide_text

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--pp",
        required=False,
        help="Path to the paragraph. If not given will look for paragraph.txt.",
    )
    parser.add_argument("--ip", required=False, help="Path to the image.")
    parser.add_argument("--th", type=int, required=False, help="Threshold.")
    parser.add_argument("-t", required=False, help="Text to hide.")
    parser.add_argument(
        "-w", type=int, required=True, help="Width of the text."
    )

    args = parser.parse_args()

    if args.ip is None and args.t is None:
        raise ValueError("Both image and text can not be None.")

    if args.pp == None:
        paragraph_path = "paragraph.txt"
    else:
        paragraph_path = args.pp

    with open(paragraph_path, "r") as file:
        paragraph = file.read()

    if args.t:
        hide_text(paragraph, args.w, args.t)
    if args.ip:
        image = Image.open(args.ip).convert("L")
        # Convert to binary with a threshold (0 for black, 255 for white)
        threshold = args.th if args.th is not None else 20
        image = image.point(lambda x: 0 if x < threshold else 255, "1")
        hide_image(paragraph, args.w, image)

    with open("output.txt", "r", encoding="utf-8") as d:
        print(d.read())
