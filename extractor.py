from bs4 import BeautifulSoup
from datetime import datetime
import re


SPANISH_MONTHS = {
    "enero": "01",
    "febrero": "02",
    "marzo": "03",
    "abril": "04",
    "mayo": "05",
    "junio": "06",
    "julio": "07",
    "agosto": "08",
    "septiembre": "09",
    "octubre": "10",
    "noviembre": "11",
    "diciembre": "12",
}


def normalize_spanish_date(date_string):

    try:

        date_string = date_string.lower().strip()

        # Example:
        # 19.mayo.2026 11:17:56 p.m.

        pattern = r'(\d{1,2})\.\s*(\w+)\.\s*(\d{4})'

        match = re.search(pattern, date_string)

        if not match:
            return date_string

        day = match.group(1).zfill(2)
        month_name = match.group(2)
        year = match.group(3)

        month = SPANISH_MONTHS.get(month_name)

        if not month:
            return date_string

        return f"{year}-{month}-{day}"

    except:
        return date_string


def extract_labeled_dates(html):

    soup = BeautifulSoup(html, "html.parser")

    data = {
        "publication_date": None,
        "offer_presentation_date": None,
        "offer_closing_date": None,
        "all_detected_dates": []
    }

    text = soup.get_text("\n")

    lines = [
        line.strip()
        for line in text.split("\n")
        if line.strip()
    ]

    for i, line in enumerate(lines):

        lower = line.lower()

        # PUBLICATION DATE
        if "fecha de publicación" in lower:

            if i + 1 < len(lines):

                value = lines[i + 1]

                normalized = normalize_spanish_date(value)

                data["publication_date"] = normalized

                data["all_detected_dates"].append(normalized)

        # OFFER PRESENTATION DATE
        elif "fecha de presentación de ofertas" in lower:

            if i + 1 < len(lines):

                value = lines[i + 1]

                normalized = normalize_spanish_date(value)

                data["offer_presentation_date"] = normalized

                data["all_detected_dates"].append(normalized)

        # OFFER CLOSING DATE
        elif "fecha de cierre de recepción de ofertas" in lower:

            if i + 1 < len(lines):

                value = lines[i + 1]

                normalized = normalize_spanish_date(value)

                data["offer_closing_date"] = normalized

                data["all_detected_dates"].append(normalized)

    return data