from flask import Blueprint, flash, render_template
from PIL import Image
import base64
import io

from app.forms import ImageForm
from app.services.image_loader import load_image_from_bytes, load_image_from_url
from app.services.color_extractor import extract_dominant_colors


main_bp = Blueprint("main", __name__)

def _image_to_data_uri(image: Image.Image) -> str:
    """Encode a Pillow Image into an in-memory PNG Base64 data URI."""
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    encoded = base64.b64encode(buffer.getvalue()).decode("utf-8")
    return f"data:image/png;base64,{encoded}"


@main_bp.route("/", methods=["GET", "POST"])
def index():
    form = ImageForm()
    colors: list[str] = []
    image_preview: str | None = None

    if form.validate_on_submit():
        try:
            if form.image_file.data and form.image_file.data.filename:
                raw_bytes = form.image_file.data.read()
                image = load_image_from_bytes(raw_bytes)
            else:
                image = load_image_from_url((form.image_url.data or "").strip())
        except ValueError as exc:
            flash(str(exc), "error")
        else:
            try:
                colors = extract_dominant_colors(image)
                image_preview = _image_to_data_uri(image)
            finally:
                image.close()

    return render_template(
        "index.html", form=form, colors=colors, image_preview=image_preview
    )
