from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, SubmitField
from wtforms.validators import Optional

class ImageForm(FlaskForm):
    image_file = FileField(
        "Upload Image",
        validators=[
            Optional(),
            FileAllowed(["jpg", "jpeg", "png", "webp"], "Only JPG, JPEG, PNG, and WEBP files are allowed."),
        ],
    )
    image_url = StringField(
        "Or Paste Image URL",
        validators=[Optional()],
        render_kw={"placeholder": "https://example.com"},
    )
    submit = SubmitField("Extract Colors")

    def validate(self, extra_validators=None) -> bool:
        if not super().validate(extra_validators=extra_validators):
            return False

        has_file = bool(self.image_file.data and self.image_file.data.filename)
        has_url = bool((self.image_url.data or "").strip())

        if not has_file and not has_url:
            self.image_file.errors = [*self.image_file.errors, "Please select an image file or URL."]
            return False

        if has_file and has_url:
            self.image_file.errors = [*self.image_file.errors, "Image and URL are not allowed, pick one."]
            return False

        return True