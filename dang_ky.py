import sys, json, uuid, pika
from common import connect, EXCHANGE

LOG = "da_gui.jsonl"

def publish(ch, msg):
    ch.basic_publish(exchange=EXCHANGE, routing_key="", body=json.dumps(msg, ensure_ascii=False),
                     properties=pika.BasicProperties(delivery_mode=2,
                                                     message_id=msg["message_id"],
                                                     content_type="application/json"))
    print("[Đăng ký] Đã gửi:", msg)

def new_msg(sv, mon, tc):
    msg = {"message_id": str(uuid.uuid4()), "ma_sv": sv, "ma_mon": mon, "so_tin_chi": int(tc)}
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(msg, ensure_ascii=False) + "\n")
    return msg

def load():
    try:
        return [json.loads(l) for l in open(LOG, encoding="utf-8")]
    except FileNotFoundError:
        return []

if __name__ == "__main__":
    a = sys.argv[1:]
    conn, ch = connect()
    if a and a[0] == "--list":
        for m in load(): print(m)
    elif a and a[0] == "--resend":
        m = next((m for m in load() if m["message_id"].startswith(a[1])), None)
        publish(ch, m) if m else print("Không tìm thấy", a[1])
    elif a and a[0] == "--batch":
        sv, n = a[1], int(a[2])
        for i in range(n):
            publish(ch, new_msg(sv, f"MON{i+1:02d}", 3))
    elif len(a) == 3:
        publish(ch, new_msg(*a))
    else:
        print("python dang_ky.py <ma_sv> <ma_mon> <so_tc> | --batch <ma_sv> <n> | --resend <id> | --list")
    conn.close()
