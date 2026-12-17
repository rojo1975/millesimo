# -*- coding: utf-8 -*-
"""
Verifica automatica delle carte contro Wikipedia (it).
Per ogni carta:
 1. cerca le 3 voci piu pertinenti (API search)
 2. scarica l'introduzione di ciascuna
 3. controlla che l'anno corretto della carta compaia nel testo
 4. se non compare, scarica l'estratto completo della prima voce
Risultato per carta: FOUND (voce+anno), YEAR_MISSING (voce ok, anno non nel testo),
NOT_FOUND (nessuna voce plausibile). Cache JSON incrementale.

ATTENZIONE: Wikipedia non è una fonte ammessa per il campo "fonte" con stato
"verificata" (vedi fonti_autorevoli.json). Questo script serve solo a trovare
spunti e a segnalare anni sospetti; la fonte da scrivere nel JSON va cercata
su opere autorevoli (Treccani, Britannica, istituzioni, editori accademici).
"""
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

DIR = os.path.dirname(os.path.abspath(__file__))
UA = {"User-Agent": "VerificaCarteStoriche/1.0 (verifica privata di un mazzo di quiz)"}
API = "https://it.wikipedia.org/w/api.php"


def api_get(params):
    url = API + "?" + urllib.parse.urlencode(params)
    delay = 2.0
    for attempt in range(6):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 5:
                wait = e.headers.get("Retry-After")
                time.sleep(float(wait) if wait else delay)
                delay = min(delay * 2, 30)
                continue
            raise
    raise RuntimeError("troppi tentativi")


def clean_query(t):
    q = re.sub(r"\([^)]*\)", " ", t)
    q = q.replace("«", " ").replace("»", " ").replace("?", " ")
    q = re.sub(r"[\"']", " ", q)
    q = re.sub(r"\s+", " ", q).strip()
    return q[:290]


def year_forms(card):
    year = card["opzioni"]["ABCD".index(card["corretta"])]
    m = re.match(r"^(\d+)\s*a\.C\.$", year)
    if m:
        return year, re.compile(rf"{m.group(1)}\s*a\.?C|{m.group(1)}")
    return year, re.compile(rf"\b{year}\b")


def load_batches():
    sys.path.insert(0, DIR)
    from bilancia_mazzo import NEW_CARDS, build_card

    batches = {}
    for bname in ["millesimo_carte_1_300.json", "millesimo_carte_301_600.json", "millesimo_carte_601_900.json"]:
        with open(os.path.join(DIR, bname), encoding="utf-8") as fh:
            batches[bname] = json.load(fh)["carte"]
    base = max(c["numero"] for cs in batches.values() for c in cs) + 1
    nuove = [build_card(base + i, e, t, a, d, cu, lv, de)
             for i, (e, t, a, d, cu, lv, de) in enumerate(NEW_CARDS)]
    batches["nuove_78"] = nuove
    return batches


def verify_card(card):
    q = clean_query(card["titolo"])
    anno, rx = year_forms(card)
    try:
        data = api_get({
            "action": "query", "format": "json", "generator": "search",
            "gsrsearch": q, "gsrlimit": "3", "gsrnamespace": "0",
            "prop": "extracts", "exintro": "1", "explaintext": "1",
        })
    except Exception as e:
        return {"numero": card["numero"], "epoca": card["epoca"], "titolo": card["titolo"],
                "anno": anno, "esito": "ERRORE", "voce": None, "url": None, "errore": str(e)[:100]}
    pages = (data or {}).get("query", {}).get("pages", {})
    if not pages:
        return {"numero": card["numero"], "epoca": card["epoca"], "titolo": card["titolo"],
                "anno": anno, "esito": "NOT_FOUND", "voce": None, "url": None}
    items = sorted(pages.values(), key=lambda p: p.get("index", 99))
    for p in items:
        ext = re.sub(r"\s+", " ", p.get("extract", ""))
        if rx.search(ext):
            return {"numero": card["numero"], "epoca": card["epoca"], "titolo": card["titolo"],
                    "anno": anno, "esito": "FOUND", "voce": p["title"],
                    "url": "https://it.wikipedia.org/wiki/" + urllib.parse.quote(p["title"].replace(" ", "_"))}
    # secondo tentativo: estratto completo della prima voce
    p0 = items[0]
    try:
        data2 = api_get({
            "action": "query", "format": "json", "titles": p0["title"],
            "prop": "extracts", "explaintext": "1", "exsectionformat": "plain",
        })
        pages2 = (data2 or {}).get("query", {}).get("pages", {})
        full = next(iter(pages2.values())).get("extract", "")
        if rx.search(re.sub(r"\s+", " ", full)):
            esito = "FOUND_FULL"
        else:
            esito = "YEAR_MISSING"
    except Exception as e:
        esito, _ = "YEAR_MISSING", str(e)[:100]
    return {"numero": card["numero"], "epoca": card["epoca"], "titolo": card["titolo"],
            "anno": anno, "esito": esito, "voce": p0["title"],
            "url": "https://it.wikipedia.org/wiki/" + urllib.parse.quote(p0["title"].replace(" ", "_"))}


def main():
    batches = load_batches()
    bname = sys.argv[1]
    if bname == "nuove_78":
        cards = batches["nuove_78"]
    else:
        cards = batches[bname]
    cache_path = os.path.join(DIR, f"verifica_cache_{bname.replace('.json','')}.json")
    done = {}
    if os.path.exists(cache_path):
        with open(cache_path, encoding="utf-8") as fh:
            done = {r["numero"]: r for r in json.load(fh) if r["esito"] != "ERRORE"}
    results = []
    for i, card in enumerate(cards):
        if card["numero"] in done:
            results.append(done[card["numero"]])
            continue
        r = verify_card(card)
        results.append(r)
        done[card["numero"]] = r
        with open(cache_path, "w", encoding="utf-8") as fh:
            json.dump(list(done.values()), fh, ensure_ascii=False, indent=1)
        time.sleep(1.2)
        if (i + 1) % 25 == 0:
            print(f"{i + 1}/{len(cards)} elaborati", flush=True)
    cnt = {}
    for r in results:
        cnt[r["esito"]] = cnt.get(r["esito"], 0) + 1
    print(bname, "->", json.dumps(cnt, ensure_ascii=False))


if __name__ == "__main__":
    main()
