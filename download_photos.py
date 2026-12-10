import json
import urllib.parse
import urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().parent / "profession_photos"
OUT.mkdir(exist_ok=True)

QUERIES = {
    "designer": "graphic designer at work",
    "teacher": "school teacher classroom",
    "programmer": "computer programmer office",
    "musician": "guitar musician playing",
    "doctor": "medical doctor stethoscope",
    "business": "business people meeting",
    "cook": "chef cooking in kitchen",
    "photographer": "photographer holding camera",
    "psychologist": "counseling conversation office",
    "analyst": "person working with charts computer",
    "ecologist": "ecologist in forest",
    "marketer": "marketing team presentation",
    "trader": "stock market trading floor screens",
    "dentist": "dentist treating patient",
    "lawyer": "lawyer law books",
    "architect": "architect looking at blueprints",
    "veterinarian": "veterinarian examining dog",
    "journalist": "journalist with microphone",
    "pilot": "airline pilot in cockpit",
    "engineer": "civil engineer construction site",
    "translator": "interpreter headphones translation",
    "actor": "theater actor on stage",
    "farmer": "farmer working in field",
    "scientist": "scientist in laboratory",
    "accountant": "accountant working with documents",
    "coach": "sports coach with team",
    "stylist": "hair stylist in salon",
}


def allowed(license_name):
    name = license_name or ""
    if any(flag in name for flag in ("NC", "ND")):
        return False
    return any(flag in name for flag in ("CC0", "CC BY", "Public domain", "PDM"))


def search(query):
    params = {
        "action": "query",
        "format": "json",
        "generator": "search",
        "gsrsearch": f"filetype:bitmap {query}",
        "gsrnamespace": "6",
        "gsrlimit": "12",
        "prop": "imageinfo",
        "iiprop": "url|mime|extmetadata|size",
        "iiurlwidth": "1000",
    }
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "CareerInstructorBot/1.0 (student project; educational)"},
    )
    with urllib.request.urlopen(request, timeout=40) as response:
        return json.load(response)


def pick(payload):
    pages = (payload.get("query") or {}).get("pages") or {}
    for page in pages.values():
        info = (page.get("imageinfo") or [None])[0]
        if not info:
            continue
        mime = info.get("mime") or ""
        if mime not in ("image/jpeg", "image/png", "image/webp"):
            continue
        if info.get("width", 0) < 500:
            continue
        meta = info.get("extmetadata") or {}
        license_name = (meta.get("LicenseShortName") or {}).get("value", "")
        if not allowed(license_name):
            continue
        return info.get("thumburl") or info.get("url"), page.get("title"), license_name
    return None, None, None


def download(url, path):
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "CareerInstructorBot/1.0 (student project; educational)"},
    )
    with urllib.request.urlopen(request, timeout=40) as response:
        path.write_bytes(response.read())


credits = []
for profession_id, query in QUERIES.items():
    target = OUT / f"{profession_id}.jpg"
    try:
        thumb, title, license_name = pick(search(query))
        if not thumb:
            print("MISS", profession_id)
            continue
        download(thumb, target)
        credits.append(f"{profession_id}: {title} ({license_name})")
        print("OK", profession_id, license_name)
    except Exception as error:
        print("ERR", profession_id, type(error).__name__, error)

(OUT / "credits.txt").write_text("\n".join(credits), encoding="utf-8")
print("saved", len(credits))
