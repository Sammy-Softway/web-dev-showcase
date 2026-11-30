import io
import requests
from PIL import Image, UnidentifiedImageError
from urllib.parse import urlparse


MAX_FILE_SIZE_BYTES = (10 * 1024 * 1024)
ALLOWED_FORMATS = {"JPEG", "PNG", "WEBP"}
ALLOWED_URL_SCHEMES = {"http", "https"}
CHUNK_SIZE = 8192
REQUEST_TIMEOUT_SECONDS = 10


def load_image_from_bytes(data: bytes) -> Image.Image:
    if not data:
        raise ValueError("No image data provided.")
    if len(data) > MAX_FILE_SIZE_BYTES:
        raise ValueError("Image exceeds the 10MB size limit.")

    try:
        img = Image.open(io.BytesIO(data))
        if img.format not in ALLOWED_FORMATS:
            img.close()
            raise ValueError(f"Unsupported image format: {img.format}")
        img.load()  #Forces Pillow to read and verify all pixel data into memory
    except (UnidentifiedImageError, OSError) as exc:
        raise ValueError(f"Invalid image format: {exc}") from exc

    return img

def load_image_from_url(url: str) -> Image.Image:
    if not url or not url.strip():
        raise ValueError("No image URL provided.")

    clean_url = url.strip()

    parsed_url = urlparse(clean_url)
    if parsed_url.scheme not in ALLOWED_URL_SCHEMES or not parsed_url.netloc:
        raise ValueError(f"Invalid URL: {url}")

    try:
        with requests.get(clean_url, stream=True, timeout=REQUEST_TIMEOUT_SECONDS) as response:
            response.raise_for_status()

            downloaded_bytes = bytearray()
            for chunk in response.iter_content(chunk_size=CHUNK_SIZE):
                downloaded_bytes.extend(chunk)
                if len(downloaded_bytes) > MAX_FILE_SIZE_BYTES:
                    raise ValueError("Image exceeds the 10MB size limit.")
    except requests.RequestException as exc:
        raise ValueError(f"Could not fetch image from URL: {exc}") from exc

    return load_image_from_bytes(bytes(downloaded_bytes))


if __name__ == "__main__":
    with open("local_image.jpg", "rb") as f:  #"rb" = Read Binary (bytes)
        raw_bytes = f.read()
    img = load_image_from_bytes(raw_bytes)
    print("Loaded from bytes:", img.format, img.size)

    web_img = load_image_from_url("https://sample_image-url.org")
    print("Loaded from URL:", web_img.format, web_img.size)

