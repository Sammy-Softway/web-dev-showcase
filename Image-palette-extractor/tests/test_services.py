import io
import unittest
from PIL import Image

from app.services.color_extractor import extract_dominant_colors
from app.services.image_loader import (
    MAX_FILE_SIZE_BYTES,
    load_image_from_bytes,
    load_image_from_url,
)


class TestColorExtractor(unittest.TestCase):
    """Unit tests for the dominant HEX color extraction service."""

    def test_solid_color_image_returns_exact_hex(self) -> None:
        with Image.new("RGB", (50, 50), color=(255, 0, 0)) as red_img:
            result = extract_dominant_colors(red_img)
        self.assertEqual(result, ["#FF0000"])

    def test_none_image_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            extract_dominant_colors(None)  # type: ignore[arg-type]

    def test_invalid_num_colors_raises_value_error(self) -> None:
        with Image.new("RGB", (10, 10), color=(0, 0, 0)) as img:
            with self.assertRaises(ValueError):
                extract_dominant_colors(img, num_colors=0)


class TestImageLoader(unittest.TestCase):
    """Unit tests for in-memory image loading and validation."""

    def test_load_valid_png_bytes(self) -> None:
        buffer = io.BytesIO()
        with Image.new("RGB", (30, 30), color=(0, 128, 255)) as sample:
            sample.save(buffer, format="PNG")

        loaded_img = load_image_from_bytes(buffer.getvalue())
        try:
            self.assertEqual(loaded_img.format, "PNG")
            self.assertEqual(loaded_img.size, (30, 30))
        finally:
            loaded_img.close()

    def test_load_corrupted_bytes_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            load_image_from_bytes(b"definitely-not-a-valid-image")

    def test_load_oversized_bytes_raises_value_error(self) -> None:
        oversized_payload = b"0" * (MAX_FILE_SIZE_BYTES + 1)
        with self.assertRaises(ValueError):
            load_image_from_bytes(oversized_payload)

    def test_load_invalid_url_scheme_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            load_image_from_url("ftp://://example.com")

    def test_load_empty_url_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            load_image_from_url("   ")


if __name__ == "__main__":
    unittest.main()
