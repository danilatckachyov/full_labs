"""Kafka consumer со скользящим окном статистики."""

from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any

from consumer import OrderStatsConsumer


class WindowedStatsConsumer(OrderStatsConsumer):
    """Считает статистику только за последние `window_seconds` секунд."""

    def __init__(self, *args, window_seconds: int = 60, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.window_seconds = window_seconds
        self.window_orders: list[dict[str, Any]] = []

    def update_stats(self, order: dict[str, Any]) -> None:
        self.window_orders.append(order)
        self.cleanup_old_orders()
        self.recalculate_window_stats()

    def cleanup_old_orders(self) -> None:
        cutoff = datetime.now() - timedelta(seconds=self.window_seconds)
        self.window_orders = [
            order
            for order in self.window_orders
            if datetime.fromisoformat(order["timestamp"]) >= cutoff
        ]

    def recalculate_window_stats(self) -> None:
        self.stats["total_orders"] = 0
        self.stats["total_revenue"] = 0.0
        self.stats["orders_by_category"].clear()
        self.stats["orders_by_city"].clear()
        self.stats["recent_orders"] = []
        for order in self.window_orders:
            super().update_stats(order)


if __name__ == "__main__":
    WindowedStatsConsumer(group_id="order_windowed_stats_group", window_seconds=60).run()

