import os
import sys

sys.path.insert(0, "/app/src")

role = os.getenv("KAFKA_ROLE", "producer").lower()
bootstrap = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "host.docker.internal:9092")
topic = os.getenv("KAFKA_TOPIC", "orders")

if role == "consumer":
    from consumer import OrderStatsConsumer

    OrderStatsConsumer(
        bootstrap_servers=bootstrap,
        topic=topic,
        group_id=os.getenv("KAFKA_GROUP_ID", "order_stats_group"),
    ).run()
elif role == "windowed-consumer":
    from windowed_consumer import WindowedStatsConsumer

    WindowedStatsConsumer(
        bootstrap_servers=bootstrap,
        topic=topic,
        group_id=os.getenv("KAFKA_GROUP_ID", "order_windowed_stats_group"),
        window_seconds=int(os.getenv("WINDOW_SECONDS", "60")),
    ).run()
else:
    from producer import OrderEventProducer

    OrderEventProducer(bootstrap_servers=bootstrap, topic=topic).run(
        interval_seconds=float(os.getenv("INTERVAL_SECONDS", "1")),
        max_orders=int(os.getenv("MAX_ORDERS", "15")),
    )

