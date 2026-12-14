import json, os
from common import subscribe, MODE

DON_GIA = 500_000
STATE = "hoc_phi_state.json"

def load():
    if os.path.exists(STATE):
        return json.load(open(STATE, encoding="utf-8"))
    return {"tong": {}, "da_xu_ly": []}

s = load()

def handle(m):
    if MODE != "noidem" and m["message_id"] in s["da_xu_ly"]:
        print(f"[Học phí] Bỏ qua thông báo trùng id={m['message_id'][:8]}")
        return
    sv = m["ma_sv"]
    s["tong"][sv] = s["tong"].get(sv, 0) + m["so_tin_chi"] * DON_GIA
    s["da_xu_ly"].append(m["message_id"])
    json.dump(s, open(STATE, "w", encoding="utf-8"))
    print(f"[Học phí] {sv} +{m['so_tin_chi']} TC ({m['ma_mon']}) -> tổng: {s['tong'][sv]:,} đ")

subscribe("hoc-phi", handle)
