# NOG Automation Bot

A lightweight Python automation bot that searches a NOG number on the Guatecompras website using SeleniumBase, bypasses Cloudflare manually, extracts important tender dates, and saves the results as structured JSON.

---

# Features

- Automated NOG search
- Uses SeleniumBase with undetected Chrome
- Handles Cloudflare manually
- Extracts:
  - Publication Date
  - Offer Presentation Date
  - Offer Closing Date
- Converts Spanish dates into standard `YYYY-MM-DD`
- Saves extracted data into JSON
- Captures final page screenshot

---

# Project Structure

```bash
NOG/
│
├── .venv/
├── downloaded_files/
│
├── extractor.py
├── main.py
├── output.json
├── final_page.png
├── requirements.txt
└── README.md
```

---

# Tech Stack

- Python
- SeleniumBase
- BeautifulSoup4
- Regex
- JSON

---

# Installation

## 1. Clone Repository

```bash
git clone <your-repo-url>
cd NOG
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv .venv
```

Activate:

```bash
.\.venv\Scripts\Activate
```

### Linux / Mac

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Requirements File

Example `requirements.txt`

```txt
seleniumbase
beautifulsoup4
```

---

# How It Works

## Step 1 — Open Guatecompras

The bot opens:

```text
https://www.guatecompras.gt/
```

---

## Step 2 — Enter NOG Number

Example:

```python
NOG_NUMBER = "3054780"
```

---

## Step 3 — Manual Cloudflare Verification

After searching, Cloudflare may appear.

Solve it manually in the browser and press:

```text
ENTER
```

---

## Step 4 — Extract Important Dates

The script extracts:

- Fecha de publicación
- Fecha de presentación de ofertas
- Fecha de cierre de recepción de ofertas

Example extracted output:

```json
{
    "publication_date": "2026-05-19",
    "offer_presentation_date": "2026-05-25",
    "offer_closing_date": "2026-05-30",
    "all_detected_dates": [
        "2026-05-19",
        "2026-05-25",
        "2026-05-30"
    ],
    "nog": "3054780"
}
```

---

# Run The Project

```bash
python main.py
```

---

# Example Console Flow

```bash
Opening website...
Entering NOG...
Waiting for Cloudflare verification...

Solve Cloudflare manually then press ENTER...

Search completed.

Final Extracted Data:
{
    ...
}
```

---

# Output Files

## `output.json`

Contains extracted structured data.

## `final_page.png`

Screenshot of final tender page.

---

# Date Extraction Logic

The project includes custom Spanish date normalization.

Example:

```text
19.mayo.2026
```

Converted into:

```text
2026-05-19
```

Supported Spanish months:

- enero
- febrero
- marzo
- abril
- mayo
- junio
- julio
- agosto
- septiembre
- octubre
- noviembre
- diciembre

---

# Future Improvements

- Automatic Cloudflare solving
- Multiple NOG search support
- CSV export
- Database storage
- FastAPI API integration
- Docker support
- Headless execution
- Auto retries and logging

---

# Author

**Paras Badola**

---

# License

This project is for educational and automation learning purposes.
