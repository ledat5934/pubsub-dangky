import os, sys, json, pika

EXCHANGE = "dang-ky"
MODE = os.getenv("MODE", "good")

def connect():
    conn = pika.BlockingConnection(pika.ConnectionParameters(os.getenv("RABBIT_HOST", "localhost")))
    ch = conn.channel()
    ch.exchange_declare(exchange=EXCHANGE, exchange_type="fanout", durable=True)
    return conn, ch

def subscribe(name, handle):
    conn, ch = connect()
    if MODE == "shared":
        q = ch.queue_declare(queue="chung", durable=True).method.queue
    elif MODE == "temp":
        q = ch.queue_declare(queue="", exclusive=True).method.queue
    else:
        q = ch.queue_declare(queue=f"q.{name}", durable=True).method.queue
    ch.queue_bind(exchange=EXCHANGE, queue=q)
    ch.basic_qos(prefetch_count=1)

    def cb(c, method, props, body):
        msg = json.loads(body)
        handle(msg)
        c.basic_ack(delivery_tag=method.delivery_tag)

    ch.basic_consume(queue=q, on_message_callback=cb, auto_ack=False)
    print(f"[{name}] MODE={MODE}, đang nghe queue '{q}'...")
    try:
        ch.start_consuming()
    except KeyboardInterrupt:
        conn.close()
