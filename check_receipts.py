import json
import extract_corners as ec

n = inc = 0
for comp, folder in ec.DATASETS.items():
    for p in sorted((folder / "events").glob("*.json")):
        ev = json.load(open(p, encoding="utf-8"))
        ev.sort(key=lambda e: e.get("index", 0))
        for i, e in enumerate(ev):
            if not ec.is_corner(e):
                continue
            for x in ec.find_sequence(ev, i)["seq"]:
                t = ec.name(x.get("type"))
                if t in ec.NOT_ON_BALL:
                    continue
                if t == "Ball Receipt*":
                    n += 1
                    inc += ec.name(x.get("ball_receipt", {}).get("outcome")) == "Incomplete"
                break
print("first action is a ball receipt:", n, "of which incomplete:", inc)