import re
from urllib.parse import quote_plus


PRICE_RE = re.compile(r"(?:Rs\.?|PKR)\s*([\d,]+)", re.IGNORECASE)
SPACE_RE = re.compile(r"\s+")


def _clean_text(text):
    return SPACE_RE.sub(" ", text).strip()


def _parse_price(text):
    match = PRICE_RE.search(text)

    if not match:
        return None

    return int(match.group(1).replace(",", ""))


def _parse_title(text):
    title = PRICE_RE.sub("", text)
    title = re.sub(r"\bFeatured\b", "", title, flags=re.IGNORECASE)
    title = re.split(
        r"\b\d+\s+(minutes?|hours?|days?|weeks?|months?)\s+ago\b",
        title,
        flags=re.IGNORECASE,
    )[0]
    return _clean_text(title)[:140]


def scrape_rooms(location=""):
    try:
        from playwright.sync_api import sync_playwright
    except ModuleNotFoundError as exc:
        raise RuntimeError(
            "Playwright is not installed in the Python environment running this app. "
            "Run it with the project venv: venv\\Scripts\\streamlit.exe run app.py"
        ) from exc

    rooms = []
    seen = set()
    query = re.sub(r"[^a-z0-9]+", "-", f"hostel {location}".lower()).strip("-")
    query = quote_plus(query)
    url = f"https://www.olx.com.pk/lahore_g4060673/q-{query}"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto(url, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(5000)

        listings = page.locator('[data-aut-id="itemBox"], li').all()

        for item in listings:
            try:
                text = _clean_text(item.inner_text(timeout=1000))
            except Exception:
                continue

            price = _parse_price(text)

            if price is None:
                continue

            title = _parse_title(text)

            if not title or title.lower() in seen:
                continue

            seen.add(title.lower())
            rooms.append({
                "title": title,
                "price": price,
                "raw_text": text,
            })

            if len(rooms) >= 30:
                break

        browser.close()

    return rooms
