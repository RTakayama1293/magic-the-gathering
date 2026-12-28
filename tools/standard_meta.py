#!/usr/bin/env python3
"""MTGO公式のStandard Challengeのデッキリストを取得し、デッキ別の使用率・勝率・ローテーションで落ちる枚数を出す。

使い方:
    python3 tools/standard_meta.py 2026-12-14 2026-12-27 <キャッシュ用ディレクトリ>

- デッキの分類は、主要カードの有無で決める（classify）。新しいデッキが増えたら条件を足す
- 勝率は公式ページのwinloss欄の合計。大会ごとに公開されるのは上位32人までなので、全体の平均が50%を超える
- 落ちる枚数は、Scryfallで残るセット（KEEP）に印刷があるかで判定する
"""
import collections
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

UA = {"User-Agent": "Mozilla/5.0", "Accept": "*/*"}
KEEP = "fdn dft tdm fin eoe om1 spm tla ecl tmt sos msh hob fra trk".split()
BASIC = {"Plains", "Island", "Swamp", "Mountain", "Forest"}
MARK = "window.MTGO.decklists.data = "

# 上から順に判定する。各要素の「|」はどれか1枚があればよい、リストの要素はすべて必要
RULES = [
    ("アゾリウス系モモ", ["Momo, Friendly Flier"]),
    ("ジャンド・サクリファイス", ["Biotech Specialist"]),
    ("4色コントロール", ["Jeskai Revelation"]),
    ("4色コントロール", ["Tablet of Discovery", "No More Lies"]),
    ("セレズニア・ミケランジェロ", ["Michelangelo, Weirdness"]),
    ("セレズニア上陸", ["Mossborn Hydra|Icetill Explorer|Earthbender Ascension", "Temple Garden|Hushwood Verge"]),
    ("緑単上陸", ["Mossborn Hydra|Icetill Explorer|Earthbender Ascension"]),
    ("イゼット・ミッション", ["Anthropological Mission"]),
    ("イゼット・スペレメンタル", ["Sunderflock|Hearth Elemental"]),
    ("ライフゲイン", ["Lunar Convocation|Hinterland Sanctifier"]),
    ("リアニメイト", ["Superior Spider-Man"]),
    ("ボロス・ピクシー", ["The Naked Time", "Nurturing Pixie"]),
    ("赤単アグロ", ["The Naked Time", "Hired Claw|Captain James T. Kirk"]),
    ("ディミーア・ミッドレンジ", ["Dream Beavers", "Kaito"]),
    ("リアニメイト", ["Bringer of the Last Gift"]),
    ("リアニメイト", ["Kavaero", "Deceit"]),
    ("イゼット・アグロ", ["Colorstorm Stallion", "Hired Claw"]),
    ("イゼット・マエストロ", ["Molten-Core Maestro"]),
    ("イゼット果敢", ["Elusive Otter"]),
    ("グルール力線", ["Slickshot", "Thornspire|Leyline of Resonance|Blossoming Defense"]),
    ("赤単アグロ", ["Hired Claw|Captain James T. Kirk"]),
    ("ボロス・ドワーフ", ["Dwarven Mauler"]),
    ("ティムール全知", ["Omniscience"]),
    ("アゾリウス・コントロール", ["The Theorist, Jace", "Get Lost|Seam Rip"]),
    ("ディミーア・コントロール", ["The Theorist, Jace"]),
]


def get(url, body=None):
    head = dict(UA, **({"Content-Type": "application/json"} if body else {}))
    data = json.dumps(body).encode() if body else None
    with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=head), timeout=30) as r:
        return r.read().decode()


def event(path, cache):
    """公式サイトは負荷が高いと一覧ページを返すので、デッキのデータが入るまで取り直す"""
    f = cache / (path.rsplit("/", 1)[1] + ".html")
    for _ in range(6):
        text = f.read_text() if f.exists() else ""
        if '"decklists":[' in text:
            return json.JSONDecoder().raw_decode(text[text.index(MARK) + len(MARK):])[0]
        f.write_text(get("https://www.mtgo.com" + path))
        time.sleep(1)
    raise SystemExit(f"取得できない: {path}")


def classify(main):
    for name, need in RULES:
        if all(any(c.startswith(x) for c in main for x in n.split("|")) for n in need):
            return name
    return "その他"


def rotating(names):
    """残るセットに印刷がないカード名の集合。Scryfallに無い名前（MTGO独自名）は落ちない扱いにする"""
    query = "(game:arena or game:mtgo or game:paper) f:standard (" + " or ".join("s:" + s for s in KEEP) + ")"
    url = "https://api.scryfall.com/cards/search?" + urllib.parse.urlencode({"q": query})
    keep = set(BASIC)
    while url:
        r = json.loads(get(url))
        for c in r["data"]:
            keep |= {c["name"], c["name"].split(" // ")[0]}
        url = r.get("next_page")
        time.sleep(0.15)
    out = sorted(set(names) - keep)
    for i in range(0, len(out), 75):
        r = json.loads(get("https://api.scryfall.com/cards/collection", {"identifiers": [{"name": n} for n in out[i:i + 75]]}))
        keep |= {x["name"] for x in r["not_found"]}
    return set(names) - keep


def main():
    start, end, cache = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    cache.mkdir(parents=True, exist_ok=True)
    index = get(f"https://www.mtgo.com/decklists/{start[:4]}/{start[5:7]}")
    paths = sorted(set(re.findall(r'/decklist/standard-challenge-\d+-\d{4}-\d\d-\d\d\d+', index)))
    paths = [p for p in paths if start <= re.search(r"\d{4}-\d\d-\d\d", p)[0] <= end]
    decks = []
    for p in paths:
        d = event(p, cache)
        wl = {w["loginid"]: (int(w["wins"]), int(w["losses"])) for w in d.get("winloss") or []}
        rank = {w["loginid"]: int(w["rank"]) for w in d["final_rank"]}
        for k in d["decklists"]:
            cards = {}
            for zone in ("main_deck", "sideboard_deck"):
                cards[zone] = collections.Counter()
                for e in k.get(zone) or []:
                    cards[zone][e["card_attributes"]["card_name"]] += int(e["qty"])
            decks.append((classify(cards["main_deck"]), cards, wl.get(k["loginid"], (0, 0)), rank[k["loginid"]]))
    out = rotating({c for d in decks for z in d[1].values() for c in z})
    print(f"{len(paths)}大会、{len(decks)}デッキ")
    print("デッキ | 数 | 使用率 | 勝敗 | 勝率 | TOP8 | 優勝 | 落ちる枚数（メイン・SB）")
    for name, n in collections.Counter(d[0] for d in decks).most_common():
        x = [d for d in decks if d[0] == name]
        w, l = sum(d[2][0] for d in x), sum(d[2][1] for d in x)
        rot = [sum(q for d in x for c, q in d[1][z].items() if c in out) / n for z in ("main_deck", "sideboard_deck")]
        print(f"{name} | {n} | {n / len(decks):.1%} | {w}-{l} | {w / max(1, w + l):.1%} | "
              f"{sum(d[3] <= 8 for d in x)} | {sum(d[3] == 1 for d in x)} | {rot[0]:.1f}・{rot[1]:.1f}")


if __name__ == "__main__":
    main()
