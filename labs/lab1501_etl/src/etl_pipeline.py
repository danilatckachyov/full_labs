"""
ETL Pipeline для анализа продаж интернет-магазина.

Этапы: Extract -> Transform -> Aggregate -> Load -> Visualize.
"""

from __future__ import annotations

import logging
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from sqlalchemy import create_engine, text


BASE_DIR = Path(__file__).resolve().parents[1]
DEFAULT_CSV = BASE_DIR / "data" / "sales.csv"
DEFAULT_DB = BASE_DIR / "sales.db"
DEFAULT_REPORT_DIR = BASE_DIR / "report"

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)


class SalesETLPipeline:
    """ETL-пайплайн для обработки данных о продажах."""

    def __init__(
        self,
        csv_path: str | Path = DEFAULT_CSV,
        db_path: str | Path = DEFAULT_DB,
        report_dir: str | Path = DEFAULT_REPORT_DIR,
    ) -> None:
        self.csv_path = Path(csv_path)
        self.db_path = Path(db_path)
        self.report_dir = Path(report_dir)
        self.raw_data: pd.DataFrame | None = None
        self.cleaned_data: pd.DataFrame | None = None
        self.aggregated_data: pd.DataFrame | None = None

    def extract(self) -> pd.DataFrame:
        """Извлекает данные из CSV с базовой обработкой ошибок."""
        logger.info("Начало этапа EXTRACT")
        if not self.csv_path.exists():
            raise FileNotFoundError(f"Файл {self.csv_path} не найден")

        self.raw_data = pd.read_csv(self.csv_path)
        if self.raw_data.empty:
            raise ValueError("CSV-файл пуст")

        logger.info("Загружено %s строк, %s колонок", *self.raw_data.shape)
        logger.info("Колонки: %s", ", ".join(self.raw_data.columns))
        logger.info("Типы данных:\n%s", self.raw_data.dtypes)
        return self.raw_data

    def transform(self) -> pd.DataFrame:
        """Очищает данные, преобразует типы и добавляет расчетные поля."""
        logger.info("Начало этапа TRANSFORM")
        if self.raw_data is None:
            raise RuntimeError("Сначала выполните extract()")

        df = self.raw_data.copy()
        before_duplicates = len(df)
        df = df.drop_duplicates()
        logger.info("Удалено дубликатов: %s", before_duplicates - len(df))

        text_columns = ["product_name", "category", "customer_name", "customer_city", "payment_method"]
        for column in text_columns:
            df[column] = df[column].fillna("Unknown").astype(str).str.strip()
            df.loc[df[column] == "", column] = "Unknown"

        df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
        df["price_per_unit"] = pd.to_numeric(df["price_per_unit"], errors="coerce")
        for column in ["quantity", "price_per_unit"]:
            median_value = df[column].median()
            df[column] = df[column].fillna(median_value)

        df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
        invalid_dates = df["order_date"].isna().sum()
        df = df.dropna(subset=["order_date"])
        logger.info("Удалено строк с некорректной датой: %s", invalid_dates)

        before_anomalies = len(df)
        df = df[(df["quantity"] > 0) & (df["price_per_unit"] > 0)]
        logger.info("Удалено строк с аномалиями quantity/price: %s", before_anomalies - len(df))

        df["quantity"] = df["quantity"].astype(float)
        df["price_per_unit"] = df["price_per_unit"].astype(float)
        df["total_amount"] = df["quantity"] * df["price_per_unit"]
        df["month_year"] = df["order_date"].dt.strftime("%Y-%m")

        self.cleaned_data = df.reset_index(drop=True)
        logger.info("После очистки: %s строк", len(self.cleaned_data))
        return self.cleaned_data

    def aggregate(self) -> pd.DataFrame:
        """Группирует очищенные данные по категории и месяцу."""
        logger.info("Начало этапа AGGREGATE")
        if self.cleaned_data is None:
            raise RuntimeError("Сначала выполните transform()")

        self.aggregated_data = (
            self.cleaned_data.groupby(["category", "month_year"], as_index=False)
            .agg(
                total_quantity=("quantity", "sum"),
                total_revenue=("total_amount", "sum"),
                avg_price=("price_per_unit", "mean"),
                order_count=("order_id", "nunique"),
            )
            .sort_values(["month_year", "total_revenue"], ascending=[True, False])
        )
        return self.aggregated_data

    def load_to_sqlite(self) -> None:
        """Сохраняет очищенные и агрегированные данные в SQLite."""
        logger.info("Начало этапа LOAD")
        if self.cleaned_data is None or self.aggregated_data is None:
            raise RuntimeError("Сначала выполните transform() и aggregate()")

        engine = create_engine(f"sqlite:///{self.db_path}")
        self.cleaned_data.to_sql("sales_cleaned", engine, if_exists="replace", index=False)
        self.aggregated_data.to_sql("sales_aggregated", engine, if_exists="replace", index=False)

        with engine.connect() as conn:
            tables = conn.execute(text("SELECT name FROM sqlite_master WHERE type='table'")).fetchall()
        logger.info("Таблицы в БД: %s", tables)

    def visualize(self) -> list[Path]:
        """Создает три графика и сохраняет их в `report/graphs`."""
        logger.info("Начало этапа VISUALIZE")
        if self.aggregated_data is None:
            raise RuntimeError("Сначала выполните aggregate()")

        graphs_dir = self.report_dir / "graphs"
        graphs_dir.mkdir(parents=True, exist_ok=True)
        sns.set_theme(style="whitegrid")
        saved: list[Path] = []

        category_revenue = (
            self.aggregated_data.groupby("category", as_index=False)["total_revenue"]
            .sum()
            .sort_values("total_revenue", ascending=False)
        )

        plt.figure(figsize=(10, 6))
        sns.barplot(data=category_revenue, x="category", y="total_revenue", hue="category", legend=False)
        plt.title("Выручка по категориям товаров")
        plt.xlabel("Категория")
        plt.ylabel("Выручка, руб.")
        plt.xticks(rotation=20)
        saved.append(graphs_dir / "category_revenue.png")
        plt.tight_layout()
        plt.savefig(saved[-1])
        plt.close()

        plt.figure(figsize=(10, 6))
        sns.lineplot(
            data=self.aggregated_data,
            x="month_year",
            y="total_revenue",
            hue="category",
            marker="o",
        )
        plt.title("Динамика выручки по месяцам")
        plt.xlabel("Месяц")
        plt.ylabel("Выручка, руб.")
        saved.append(graphs_dir / "monthly_revenue.png")
        plt.tight_layout()
        plt.savefig(saved[-1])
        plt.close()

        plt.figure(figsize=(8, 8))
        plt.pie(
            category_revenue["total_revenue"],
            labels=category_revenue["category"],
            autopct="%1.1f%%",
            startangle=90,
        )
        plt.title("Доля категорий в общей выручке")
        saved.append(graphs_dir / "category_share.png")
        plt.tight_layout()
        plt.savefig(saved[-1])
        plt.close()

        logger.info("Графики сохранены: %s", [str(path) for path in saved])
        return saved

    def run(self) -> None:
        """Запускает полный ETL-пайплайн."""
        logger.info("=" * 50)
        logger.info("ЗАПУСК ETL ПАЙПЛАЙНА")
        logger.info("=" * 50)
        self.extract()
        self.transform()
        self.aggregate()
        self.load_to_sqlite()
        self.visualize()
        logger.info("ETL пайплайн успешно завершен")


if __name__ == "__main__":
    SalesETLPipeline().run()

