"""Builds a CLEAN dictionary: only words that are BOTH
  (a) in the 20,000 most common English words, and
  (b) valid Scrabble words (ENABLE list).
This removes obscure junk, names and abbreviations. Run once:  python download_words.py"""
import urllib.request

COMMON = "https://raw.githubusercontent.com/first20hours/google-10000-english/master/20k.txt"
SCRABBLE = "https://raw.githubusercontent.com/dolph/dictionary/master/enable1.txt"


def fetch(url):
    return urllib.request.urlopen(url, timeout=60).read().decode("utf-8").split()


try:
    print("Downloading word lists...")
    common = {w.lower() for w in fetch(COMMON)}
    scrabble = {w.lower() for w in fetch(SCRABBLE)}
except Exception as error:
    raise SystemExit(f"Download failed ({error}). words.txt was NOT changed.")

clean = sorted(w for w in common & scrabble if w.isalpha() and 3 <= len(w) <= 16)
if len(clean) < 5000:
    raise SystemExit("Result looks too small; words.txt was NOT changed.")
with open("words.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(clean))
print("Saved words.txt with", len(clean), "clean words")
