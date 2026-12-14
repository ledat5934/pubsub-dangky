import json, os
from common import subscribe

STATE = "tkb_state.json"
tkb = json.load(open(STATE, encoding="utf-8")) if os.path.exists(STATE) else {}

def handle(m):
    ds = tkb.setdefault(m["ma_sv"], [])
    if m["ma_mon"] not in ds:
        ds.append(m["ma_mon"])
    json.dump(tkb, open(STATE, "w", encoding="utf-8"))
    print(f"[TKB] {m['ma_sv']}: {ds}")

subscribe("tkb", handle)
