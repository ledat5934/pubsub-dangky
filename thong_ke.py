from collections import Counter
from common import subscribe
si_so, seen = Counter(), set()
def handle(m):
    if m["message_id"] in seen: return
    seen.add(m["message_id"]); si_so[m["ma_mon"]] += 1
    print("[Thống kê] Sĩ số:", dict(si_so))
subscribe("thong-ke", handle)
