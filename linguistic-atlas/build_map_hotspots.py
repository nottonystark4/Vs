"""Position district selectors from the printed labels on official Census Map 1.

Generate the input with pdftotext -f 18 -l 18 -bbox-layout, then pass that
file to this script. Coordinates are in the PDF page's 842 × 1191 viewBox.
"""

import csv
import html
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WORD = re.compile(r'<word xMin="([^"]+)" yMin="([^"]+)" xMax="([^"]+)" yMax="([^"]+)">(.*?)</word>', re.S)


def normalized(text):
    return re.sub(r"[^a-z0-9]", "", html.unescape(text).lower())


def label_positions(markup):
    lines = []
    for line in re.findall(r"<line [^>]+>(.*?)</line>", markup, re.S):
        words = [(float(x), float(y), float(right), float(bottom), normalized(label))
                 for x, y, right, bottom, label in WORD.findall(line) if normalized(label)]
        if words and max(word[3] - word[1] for word in words) < 6:
            lines.append(words)
    labels = defaultdict(set)
    for words in lines:
        for first in range(len(words)):
            for last in range(first + 1, len(words) + 1):
                group = words[first:last]
                x, y, right, bottom = group[0][0], group[0][1], group[-1][2], group[-1][3]
                if 72 < x < 788 and 170 < y < 1000:
                    labels["".join(word[4] for word in group)].add(
                        (round((x + right) / 2, 2), round((y + bottom) / 2, 2))
                    )
        x, y, right = words[0][0], words[0][1], words[-1][2]
        if not (72 < x < 788 and 170 < y < 1000):
            continue
        for following in lines:
            left, top, end, bottom = following[0][0], following[0][1], following[-1][2], following[-1][3]
            if 3 < top - y < 9 and abs((x + right - left - end) / 2) < 8:
                labels["".join(word[4] for word in words + following)].add(
                    (round((x + right + left + end) / 4, 2), round((y + bottom) / 2, 2))
                )
    return labels


# Disambiguated labels and inset positions checked against the printed map.
# Names are the C-16 codes. Positions point to the printed label or its symbol.
OVERRIDES = {
    "028": (302.43, 321.30), "030": (303.58, 330.04), "039": (290.38, 337.38),
    "048": (293.69, 358.55), "052": (298.03, 344.97),
    "055": (306.40, 348.80), "061": (345.52, 370.69), "070": (310.92, 355.64),
    "091": (157.60, 735.11), "092": (171.90, 731.10), "093": (171.84, 743.12),
    "096": (127.95, 736.57), "098": (165.62, 763.39),
    "119": (228.73, 468.86), "126": (246.83, 489.73), "131": (248.10, 514.73),
    "141": (318.70, 403.00), "144": (331.00, 430.00),
    "168": (367.36, 475.89), "173": (410.65, 475.40), "186": (436.54, 452.24),
    "198": (427.28, 487.07), "235": (472.08, 504.55),
    "202": (346.20, 423.00), "242": (555.00, 433.60),
    "250": (699.51, 410.61), "251": (711.05, 412.92),
    "257": (723.05, 389.13), "258": (725.35, 406.74), "273": (680.88, 493.00),
    "293": (604.44, 478.33), "296": (627.60, 482.70), "315": (669.59, 482.33),
    "321": (629.29, 468.13), "329": (583.07, 462.80), "331": (569.40, 486.46),
    "343": (566.10, 571.20), "344": (535.62, 562.17), "345": (547.51, 576.15),
    "357": (518.60, 558.54),
    "403": (446.58, 563.64), "406": (410.89, 562.80), "414": (407.25, 638.87),
    "417": (379.15, 647.37), "440": (266.10, 567.00), "466": (286.20, 570.00),
    "468": (129.80, 523.48), "484": (217.78, 542.88), "496": (196.20, 608.60),
    "515": (250.76, 616.44),
    "519": (184.19, 635.24), "520": (197.84, 643.25), "557": (263.71, 698.57),
    "537": (312.50, 687.90), "571": (280.58, 783.29), "572": (301.16, 796.88),
    "585": (214.20, 727.80), "587": (159.00, 842.00),
    "618": (358.47, 864.23), "635": (350.40, 824.50),
}

ALIASES = {
    "039": ("SBS Nagar",), "144": ("MM Nagar",), "202": ("KR Nagar", "K R Nagar"),
    "233": ("Kaimur",), "273": ("Tamenglong", "Tameng long"),
    "315": ("North Cachar Hills", "NC Hills"), "331": ("Dakshin Dinajpur",),
    "344": ("Paschim Medinipur", "Paschim Medinpur"),
    "345": ("Purba Medinipur", "Purba Medinpur"), "357": ("Purbi Singhbhum", "East Singhbhum"),
    "440": ("Khargone",), "466": ("Khandwa",), "484": ("Panchmahal", "Panch Mahals"),
    "537": ("Ranga Reddy",), "550": ("Nellore",), "639": ("North and Middle Andaman",),
}


def main():
    labels = label_positions(Path(sys.argv[1]).read_text(encoding="utf-8"))
    with (ROOT / "district-language-counts.csv").open(encoding="utf-8-sig", newline="") as source:
        districts = {row["district_code"]: row["district_2011"] for row in csv.DictReader(source)}
    hotspots = {}
    for code, name in districts.items():
        if code in OVERRIDES:
            hotspots[code] = OVERRIDES[code]
            continue
        candidates = set().union(*(labels[normalized(n)] for n in (name, *ALIASES.get(code, ()))))
        if len(candidates) == 1:
            hotspots[code] = candidates.pop()
        else:
            print(code, name, sorted(candidates))
    if hotspots.keys() != districts.keys():
        raise ValueError(f"Missing {len(districts) - len(hotspots)} district labels")
    if len(set(hotspots.values())) != len(hotspots):
        raise ValueError("Multiple districts share exactly the same map position")
    print(f"{len(hotspots)} district labels linked")
    (ROOT / "map-1-district-hotspots.json").write_text(
        json.dumps(hotspots, separators=(",", ":")), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
