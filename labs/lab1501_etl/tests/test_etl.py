import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from etl_pipeline import SalesETLPipeline  # noqa: E402

TEST_ARTIFACTS = ROOT / "report" / "test_artifacts"


def make_pipeline() -> SalesETLPipeline:
    TEST_ARTIFACTS.mkdir(parents=True, exist_ok=True)
    return SalesETLPipeline(
        csv_path=ROOT / "data" / "sales.csv",
        db_path=TEST_ARTIFACTS / "sales_test.db",
        report_dir=TEST_ARTIFACTS,
    )


def test_pipeline_cleans_duplicates_and_negative_rows():
    pipeline = make_pipeline()
    pipeline.extract()
    cleaned = pipeline.transform()
    assert len(cleaned) == 9
    assert (cleaned["quantity"] > 0).all()
    assert cleaned["order_id"].tolist().count(1010) == 1


def test_pipeline_aggregates_categories():
    pipeline = make_pipeline()
    pipeline.extract()
    pipeline.transform()
    aggregated = pipeline.aggregate()
    assert {"category", "month_year", "total_revenue"}.issubset(aggregated.columns)
    assert aggregated["total_revenue"].sum() > 0
