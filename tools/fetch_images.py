"""Fetch one photo per word from Pixabay (curated, SafeSearch on).

Reads words.json and tools/image_queries.txt (word|search phrase|emoji, one line
per word in words.json order). An empty search phrase means emoji only.
Writes images/<slug>.webp and images.json:
  {word: {"e": emoji, "f": "images/x.webp", "a": author, "l": "Pixabay",
          "s": source page, "id": pixabay id}}
Safe to re-run: words that already have a picture are skipped.

Needs a free Pixabay API key in the PIXABAY_KEY environment variable
(never commit the key).
Usage:  python tools/fetch_images.py [--redo word1,word2] [--skip-api] [--limit N]
  --redo   fetch a different photo for these words (skips the current one)
"""
import io, json, os, re, sys, time, urllib.parse, urllib.request
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
IMG_DIR = ROOT / "images"
OUT = ROOT / "images.json"
API = "https://pixabay.com/api/"
UA = {"User-Agent": "wordsmart2-image-fetcher/1.0"}
W, H = 480, 320
PIC_KEYS = ("f", "a", "l", "s", "id", "t")


def slug(word):
    return re.sub(r"[^a-z0-9]+", "-", word.lower()).strip("-")


def get(url, timeout=30):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def search_once(key, q, tries=4):
    params = urllib.parse.urlencode({"key": key, "q": q[:100], "image_type": "photo", "safesearch": "true",
                                     "per_page": 20, "order": "popular"})
    for _ in range(tries):
        try:
            return json.loads(get(f"{API}?{params}"))["hits"]
        except urllib.error.HTTPError as e:
            if e.code == 429:
                print("  rate limited, waiting 61s"); time.sleep(61); continue
            print("  search error", e.code); time.sleep(3)
        except Exception as e:
            print("  search error", e); time.sleep(3)
    return []


def search(key, q):
    """Pixabay needs every word to match, so drop words from the end until something is found."""
    words = q.split()
    while words:
        hits = search_once(key, " ".join(words)); time.sleep(0.7)
        if hits:
            return hits
        words = words[:-1]
    return []


def save_image(data, path):
    im = Image.open(io.BytesIO(data)).convert("RGB")
    w, h = im.size  # centre-crop to 3:2 then resize
    if w / h > W / H:
        nw = int(h * W / H); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:
        nh = int(w * H / W); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    im.resize((W, H), Image.LANCZOS).save(path, "WEBP", quality=62, method=6)


def save(data):
    json.dump(data, open(OUT, "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))


def main():
    redo = set(sys.argv[sys.argv.index("--redo") + 1].split(",")) if "--redo" in sys.argv else set()
    skip_api = "--skip-api" in sys.argv
    limit = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else 10**9
    key = os.environ.get("PIXABAY_KEY", "")
    if not key and not skip_api:
        sys.exit("Set PIXABAY_KEY first (free key from https://pixabay.com/api/docs/)")
    words = json.load(open(ROOT / "words.json", encoding="utf8"))
    rows = [l.rstrip("\n").split("|") for l in open(ROOT / "tools/image_queries.txt", encoding="utf-8-sig") if l.strip()]
    assert len(rows) == len(words)
    data = json.load(open(OUT, encoding="utf8")) if OUT.exists() else {}
    used = {v["id"] for v in data.values() if "id" in v}
    IMG_DIR.mkdir(exist_ok=True)
    failed = []
    for i, (w, (word, q, emoji)) in enumerate(zip(words, rows), 1):
        assert w[1] == word, (w[1], word)
        entry = data.get(word, {})
        entry["e"] = emoji
        path = IMG_DIR / f"{slug(word)}.webp"
        if not q:
            for k in PIC_KEYS:
                entry.pop(k, None)
            path.unlink(missing_ok=True)
            data[word] = entry; continue
        if (word not in redo and entry.get("f") and path.exists()) or skip_api or i > limit:
            data[word] = entry; continue
        print(f"[{i}/{len(words)}] {word}: {q}")
        old = entry.get("id")
        ok = False
        for r in search(key, q):
            if r["id"] in used or r["id"] == old:
                continue
            try:
                save_image(get(r["webformatURL"], 20), path)
            except Exception as e:
                print("  download failed:", e); continue
            for k in PIC_KEYS:
                entry.pop(k, None)
            entry.update(f=f"images/{path.name}", a=(r.get("user") or "Pixabay")[:60], l="Pixabay",
                         s=r["pageURL"], id=r["id"])
            used.add(r["id"])
            ok = True; break
        if not ok:
            print("  no picture; emoji only")
            for k in PIC_KEYS:
                entry.pop(k, None)
            path.unlink(missing_ok=True)
            failed.append(word)
        data[word] = entry
        if i % 20 == 0:
            save(data)
    save(data)


    print("done; no picture for:", ", ".join(failed) or "none")


if __name__ == "__main__":
    main()
