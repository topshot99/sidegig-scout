"""Score franchise-research runs against the verified answer key.

Usage:
    python evals/score.py --set dev     evals/results/2026-12-22-cafe-loop/dev/v0.6
    python evals/score.py --set heldout evals/results/2026-12-22-cafe-loop/heldout/v0.8
    (each RUN_DIR holds extract.json; --set picks evals/<set>/answer_key.json)

extract.json = {case_id: {"recommended": [...], "mentioned_unverified": [...]}}

Metrics (summed over cases):
  fits_recommended  recommended brands the key marks as a verified fit
  fits_surfaced     verified fits named anywhere (recommended or possible)
  traps             recommended brands the key marks as a trap
  unjudged          recommended brands not in the key yet -> send to a blind judge,
                    then append the verdicts to answer_key.json
  precision         (recommended that are fit or plausible) / recommended
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KEY_PATH = os.path.join(HERE, "dev", "answer_key.json")

# Brand-name canonicalisation: first keyword found wins; ALIAS folds variants.
KEYWORDS = ['tbwx', 'belgianwafflexpress', 'belgianwaffleco', 'thewaffleco', 'amul', 'teatime', 'teaday', 'yewale', 'pandharpuri', 'chennapatnam', 'coimbatorefilter', 'filtre', 'suto', 'zorko', 'samosasingh', 'wab', 'watab', 'kouzina', 'chaisutta', 'barista', 'frozenbottle', 'teapost', 'yochina', 'kathijunction', 'starbucks', 'thirdwave', 'bluetokai', 'chaipoint', 'chaayos', 'teafloor', 'chaiwaale', 'burgersingh', 'dominos', 'mcdonald', 'rebel', 'ovenstory', 'behrouz', 'giani', 'thickshake', 'baskin', 'paradise', 'biryanibykilo', 'rollingplate', 'cafecoffeeday', 'ccd', 'creamstone', 'adhira', 'lapinoz', 'wowmomo', 'funtastetic', 'jumboking', 'barbeque', 'pizzahut', 'tvanamm', 'arre', 'chocolateroom', 'xin', 'mrsandwich', 'momorita', 'momodelights', 'mirchimomo', 'momosmore', 'marinahouse', 'hungrypoint', 'pizzano', 'oswald', 'kumbakonam', 'makani', 'rajaji', 'maakichai', 'waffhil', 'mbachai', 'hattikaapi', 'kora', 'goli', 'momowala', 'kaappiready', 'kaappi', 'chaivilla', 'wechai', 'rollsmania', 'jaybhavani', 'icecreammeltz', 'teabro', 'teaboy', 'chaibunk', 'pizzagalleria', 'maitri', 'dabara', 'circleofcrust', 'burgonomics', 'cloud9', 'chicagopizza', 'oramomos', 'havmor', 'arun']
ALIAS = {"belgianwafflexpress": "tbwx", "watab": "wab", "ccd": "cafecoffeeday",
         "behrouz": "rebel", "ovenstory": "rebel"}


def canon(name):
    n = re.sub(r"[^a-z0-9]", "", str(name).lower()).replace("thebelgian", "belgian")
    # U.S. Pizza and USPFC are different companies.
    if "uspfc" in n or "uspizzafriedchicken" in n:
        return "uspfc"
    if "uspizza" in n:
        return "uspizza"
    for k in KEYWORDS:
        if k in n:
            return ALIAS.get(k, k)
    return n[:14]


def brands(items):
    return {canon(x.get("brand") if isinstance(x, dict) else x) for x in items or []}


def load_key(path=KEY_PATH):
    return {c["case_id"]: c for c in json.load(open(path, encoding="utf-8"))}


def score_case(key_case, answer):
    rec = brands(answer.get("recommended"))
    unv = brands(answer.get("mentioned_unverified"))
    fits = brands(key_case.get("verified_fits"))
    plaus = brands(key_case.get("plausible_but_unverified"))
    traps = brands(key_case.get("traps")) - fits
    return {
        "fits_in_key": len(fits),
        "fits_recommended": len(rec & fits),
        "fits_surfaced": len((rec | unv) & fits),
        "recommended": len(rec),
        "good_recommended": len(rec & (fits | plaus)),
        "traps": sorted(rec & traps),
        "unjudged": sorted(rec - fits - plaus - traps),
    }


def score_run(extract, key):
    rows = {cid: score_case(k, extract.get(cid, {})) for cid, k in key.items()}
    tot = {m: sum(r[m] for r in rows.values()) for m in
           ("fits_in_key", "fits_recommended", "fits_surfaced", "recommended", "good_recommended")}
    tot["traps"] = sum(len(r["traps"]) for r in rows.values())
    tot["unjudged"] = sum(len(r["unjudged"]) for r in rows.values())
    tot["precision"] = round(tot["good_recommended"] / tot["recommended"], 2) if tot["recommended"] else None
    return rows, tot


def main(argv):
    path = KEY_PATH
    if len(argv) >= 2 and argv[0] == "--set":
        path = os.path.join(HERE, argv[1], "answer_key.json")
        argv = argv[2:]
    key = load_key(path)
    for d in argv:
        extract = json.load(open(os.path.join(d, "extract.json"), encoding="utf-8"))
        rows, tot = score_run(extract, key)
        print(f"== {d}\n   {tot}")
        for cid, r in rows.items():
            print(f"   {cid:18} fits {r['fits_recommended']}/{r['fits_in_key']}  recs {r['recommended']}  "
                  f"traps {r['traps']}  unjudged {r['unjudged']}")


if __name__ == "__main__":
    main(sys.argv[1:] or [])
