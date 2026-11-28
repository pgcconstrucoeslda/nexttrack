"""Atualiza data/charts.json com o top "mais tocadas" do Apple Music de 6 países.

Corre sozinho todas as semanas no GitHub (ver .github/workflows/charts.yml).
Se um país falhar, mantém a versão anterior desse país.
"""
import json
import os
import urllib.request

COUNTRIES = {"pt": "Portugal", "es": "Espanha", "gb": "Reino Unido", "fr": "França", "de": "Alemanha", "us": "EUA"}
BASE = os.environ.get("CHARTS_BASE", "https://rss.marketingtools.apple.com")
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "charts.json")


def fetch(cc):
    url = f"{BASE}/api/v2/{cc}/music/most-played/50/songs.json"
    req = urllib.request.Request(url, headers={"User-Agent": "NextTrack/0.3"})
    with urllib.request.urlopen(req, timeout=30) as r:
        feed = json.loads(r.read().decode("utf-8"))["feed"]
    songs = []
    for i, s in enumerate(feed.get("results", [])):
        genre = next((g["name"] for g in s.get("genres", []) if g.get("name") not in ("Música", "Music")), None)
        songs.append({"rank": i + 1, "title": s.get("name"), "artist": s.get("artistName"),
                      "genre": genre, "url": s.get("url")})
    return {"country": cc, "name": COUNTRIES[cc], "updated": feed.get("updated"),
            "source": "Apple Music — músicas mais tocadas", "songs": songs}


def main():
    try:
        with open(OUT, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError):
        data = {}
    ok = 0
    for cc in COUNTRIES:
        try:
            data[cc] = fetch(cc)
            ok += 1
            print(f"{cc}: {len(data[cc]['songs'])} músicas")
        except Exception as e:  # noqa: BLE001
            print(f"{cc}: falhou ({e}) — mantém a versão anterior")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    if ok == 0:
        raise SystemExit("nenhum país atualizado")


if __name__ == "__main__":
    main()
