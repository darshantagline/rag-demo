from PIL import Image
import sys


def convert_image_to_bw(input_path: str, output_path: str):
    """
    Convert an image to black and white.

    :param input_path: Path to the input image.
    :param output_path: Path where the black and white image will be saved.
    """
    try:
        # Open the image file
        with Image.open(input_path) as img:
            # Convert image to grayscale
            bw = img.convert('L')
            # Save the image
            bw.save(output_path)
            print(f"Image successfully converted to black and white and saved to {output_path}")
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python convert_to_bw.py <input_image_path> <output_image_path>")
    else:
        convert_image_to_bw(sys.argv[1], sys.argv[2])
