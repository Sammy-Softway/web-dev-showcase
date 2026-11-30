# Image Color Palette Extractor

A stateless Flask web application that extracts the top 10 dominant HEX color codes from an uploaded image or external image URL using color quantization.

## Key Features & Engineering Highlights
* **Dual Input Pipeline:** Supports both local file uploads (`JPG`, `JPEG`, `PNG`, `WEBP`) and remote `HTTP`/`HTTPS` image URLs with cross-field form validation.
* **Stateless In-Memory Processing:** User images are decoded and analyzed strictly in memory (`io.BytesIO`) and rendered via Base64 data URIs—no user files are ever written to server disk.
* **Color Quantization & Performance:** Downscales images while preserving aspect ratio (`150x150` thumbnail) and applies Pillow color quantization to group visually similar pixels into distinct dominant HEX swatches.
* **Defense-in-Depth Validation:** Enforces a strict `10MB` ceiling at both the Flask server layer (`MAX_CONTENT_LENGTH`) and streaming chunk download layer (`requests` `stream=True`), verifies binary image headers via Pillow, and protects forms with CSRF tokens.
* **Clean Architecture:** Separates HTTP routing (`app/routes.py`) and form validation (`app/forms.py`) from pure, framework-agnostic image services (`app/services/`).

## Project Structure
```text
Image-palette-extractor/
├── app/
│   ├── __init__.py            # Application factory & environment configuration
│   ├── forms.py               # Flask-WTF form & cross-field input validation
│   ├── routes.py              # HTTP routes & Base64 preview encoding
│   ├── services/
│   │   ├── color_extractor.py # RGB normalization, quantization & HEX extraction
│   │   └── image_loader.py    # In-memory byte & streaming URL image loader
│   ├── static/                # Custom CSS & clipboard copy script
│   └── templates/             # Jinja2 HTML templates
├── tests/
│   └── test_services.py       # Unit tests for image loading & color extraction
├── .env.example               # Environment variable template
├── requirements.txt           # Pinned project dependencies
└── run.py                     # Application entry point
```

## Local Setup & Installation
1. **Navigate to the project directory and activate a virtual environment:**
   ```bash
   cd Image-palette-extractor
   python -m venv .venv
   # Windows: .venv\Scripts\activate | macOS/Linux: source .venv/bin/activate
   ```
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure environment variables:**
   Copy `.env.example` to `.env` and set your secret key:
   ```bash
   cp .env.example .env
   ```
   ```env
   SECRET_KEY=replace-with-a-random-secret-key
   FLASK_DEBUG=True
   ```
4. **Run the development server:**
   ```bash
   python run.py
   ```
   Open `http://127.0.0.1:5000` in your browser.

## Running Automated Tests
Execute the `unittest` suite from inside `Image-palette-extractor/`:
```bash
python -m unittest discover -s tests -v
```



## Project Reflection

### 1. What was easy?
Setting up the frontend templates with Jinja2 and connecting the Flask routes felt pretty natural since I had already worked with Jinja syntax in earlier projects. Defining the project requirements upfront and separating the app into clear folders (`services/`, `templates/`, `static/`) also made sense right away once I saw how each piece fits together.

### 2. What was hard?
Navigating official library documentation and understanding how Pillow handles quantized image data under the hood was definitely the toughest part. Wrapping my head around flat palette lists, RGB-to-HEX formatting (`f"#{r:02X}{g:02X}{b:02X}"`), streaming URL downloads in memory with `io.BytesIO`, and structuring a Flask app using an application factory (`__init__.py`) and Blueprints pushed me out of my comfort zone.

### 3. How I might improve for the next project? / What I would do differently?
Next time, I want to rely more on reading official documentation carefully before jumping into code—checking what each method expects and whether it modifies data in-place or returns a new object. I would also start writing small unit tests alongside each service module as I build it, rather than waiting until the end, and isolate each standalone project in its own dedicated repository with its own virtual environment from day one.

### 4. What was my biggest learning from today?
My biggest takeaway is the difference between just writing code that runs and engineering software that is clean, safe, and maintainable. Keeping business logic completely independent from Flask (`Separation of Concerns`), validating user inputs defensively in memory without touching disk, avoiding magic numbers with clear constants, and tracking progress with clean Git commits showed me how real-world production apps are built.
