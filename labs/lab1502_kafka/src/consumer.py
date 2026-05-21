"""Kafka Consumer: обработка заказов и агрегация статистики."""

from __future__ import annotations

import json
import logging
from collections import defaultdict
from datetime import datetime
from typing import Any

from kafka import KafkaConsumer


logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)


class OrderStatsConsumer:
    """Консюмер для агрегации статистики заказов в реальном времени."""

    def __init__(
        self,
        bootstrap_servers: str = "localhost:9092",
        topic: str = "orders",
        group_id: str = "order_stats_group",
    ) -> None:
        self.bootstrap_servers = bootstrap_servers
        self.topic = topic
        self.group_id = group_id
        self.consumer: KafkaConsumer | None = None
        self.stats: dict[str, Any] = {
            "total_orders": 0,
            "total_revenue": 0.0,
            "orders_by_category": defaultdict(int),
            "orders_by_city": defaultdict(int),
            "recent_orders": [],
            "start_time": datetime.now(),
        }

    def connect(self) -> None:
        """Создает подключение к Kafka с JSON-десериализацией."""
        self.consumer = KafkaConsumer(
            self.topic,
            bootstrap_servers=self.bootstrap_servers,
            group_id=self.group_id,
            auto_offset_reset="earliest",
            enable_auto_commit=True,
            value_deserializer=lambda value: json.loads(value.decode("utf-8")),
            key_deserializer=lambda key: key.decode("utf-8") if key else None,
        )
        logger.info("Connected to Kafka, subscribed to topic: %s", self.topic)

    def update_stats(self, order: dict[str, Any]) -> None:
        """Обновляет агрегаты по одному заказу."""
        self.stats["total_orders"] += 1
        self.stats["total_revenue"] += float(order["total_amount"])

        for item in order["items"]:
            self.stats["orders_by_category"][item["category"]] += int(item["quantity"])

        city = order["customer"]["city"]
        self.stats["orders_by_city"][city] += 1
        self.stats["recent_orders"].append(
            {
                "order_id": order["order_id"],
                "customer": order["customer"]["name"],
                "total": order["total_amount"],
                "time": order["timestamp"],
            }
        )
        self.stats["recent_orders"] = self.stats["recent_orders"][-10:]

    def print_stats(self) -> None:
        """Выводит текущую статистику."""
        total_orders = self.stats["total_orders"]
        average = self.stats["total_revenue"] / total_orders if total_orders else 0
        logger.info("=" * 50)
        logger.info("ТЕКУЩАЯ СТАТИСТИКА ЗАКАЗОВ")
        logger.info("Всего заказов: %s", total_orders)
        logger.info("Общая выручка: %s руб.", f"{self.stats['total_revenue']:,.2f}")
        logger.info("Средний чек: %s руб.", f"{average:,.2f}")
        logger.info("Заказов по категориям: %s", dict(self.stats["orders_by_category"]))
        logger.info("Заказов по городам: %s", dict(self.stats["orders_by_city"]))
        logger.info("Последние 3 заказа: %s", self.stats["recent_orders"][-3:])
        logger.info("=" * 50)

    def run(self) -> None:
        """Непрерывно читает события заказов."""
        self.connect()
        assert self.consumer is not None
        try:
            for message in self.consumer:
                order = message.value
                logger.info("Received order %s", order["order_id"])
                self.update_stats(order)
                self.print_stats()
        except KeyboardInterrupt:
            logger.info("Consumer stopped by user")
        finally:
            self.consumer.close()
            self.print_final_report()

    def print_final_report(self) -> None:
        """Выводит финальный отчет после остановки."""
        runtime = datetime.now() - self.stats["start_time"]
        seconds = max(runtime.total_seconds(), 0.001)
        logger.info("=" * 50)
        logger.info("ФИНАЛЬНЫЙ ОТЧЕТ")
        logger.info("Время работы: %.2f секунд", seconds)
        logger.info("Обработано заказов: %s", self.stats["total_orders"])
        logger.info("Средняя скорость: %.2f заказов/сек", self.stats["total_orders"] / seconds)
        logger.info("=" * 50)


if __name__ == "__main__":
    OrderStatsConsumer().run()

