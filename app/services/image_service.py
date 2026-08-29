from PIL import Image
from io import BytesIO
import base64


def process_image(image_file, filename):
    # Open the uploaded image
    image = Image.open(image_file)

    # Get original image information
    original_width, original_height = image.size
    original_format = image.format

    # Create a copy for thumbnail
    thumbnail = image.copy()

    # Resize while maintaining aspect ratio
    thumbnail.thumbnail((150, 150))

    # Convert to RGB before saving as JPEG
    if thumbnail.mode != "RGB":
        thumbnail = thumbnail.convert("RGB")

    # Save thumbnail into memory
    output = BytesIO()
    thumbnail.save(output, format="JPEG", quality=85)

    # Convert thumbnail to Base64
    thumbnail_base64 = base64.b64encode(
        output.getvalue()
    ).decode("utf-8")

    return {
        "filename": filename,
        "original_width": original_width,
        "original_height": original_height,
        "original_format": original_format,
        "thumbnail_width": thumbnail.width,
        "thumbnail_height": thumbnail.height,
        "thumbnail_format": "JPEG",
        "thumbnail_base64": thumbnail_base64
    }