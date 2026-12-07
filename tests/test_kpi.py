"""Pytest tests for author-kpi-tracker-cli."""

import json
import os
import sys
import tempfile

# Add the project root to the path so we can import the package
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from author_kpi_tracker.cli import (
    calculate_royalties,
    format_dashboard,
    load_data,
    save_data,
)


class TestCalculateRoyalties:
    """Test royalty calculation logic."""

    def test_amazon_royalty(self):
        """Amazon 35% royalty rate."""
        records = [{"platform": "amazon", "units": 10, "price": 9.99}]
        result = calculate_royalties(records)
        expected = 10 * 9.99 * 0.35  # = 34.965
        assert abs(result["total"] - expected) < 0.01
        assert result["by_platform"]["amazon"] == expected

    def test_kobo_royalty(self):
        """Kobo 30% royalty rate."""
        records = [{"platform": "kobo", "units": 5, "price": 4.99}]
        result = calculate_royalties(records)
        expected = 5 * 4.99 * 0.30  # = 7.485
        assert abs(result["total"] - expected) < 0.01
        assert result["by_platform"]["kobo"] == expected

    def test_draft2digital_royalty(self):
        """Draft2Digital 60% royalty rate."""
        records = [{"platform": "draft2digital", "units": 100, "price": 2.99}]
        result = calculate_royalties(records)
        expected = 100 * 2.99 * 0.60  # = 179.4
        assert abs(result["total"] - expected) < 0.01
        assert result["by_platform"]["draft2digital"] == expected

    def test_smashwords_royalty(self):
        """Smashwords 60% royalty rate."""
        records = [{"platform": "smashwords", "units": 20, "price": 3.99}]
        result = calculate_royalties(records)
        expected = 20 * 3.99 * 0.60  # = 47.88
        assert abs(result["total"] - expected) < 0.01
        assert result["by_platform"]["smashwords"] == expected

    def test_mixed_platforms(self):
        """Mixed platforms aggregate correctly."""
        records = [
            {"platform": "amazon", "units": 10, "price": 9.99},
            {"platform": "kobo", "units": 5, "price": 4.99},
        ]
        result = calculate_royalties(records)
        assert abs(result["total"] - (10 * 9.99 * 0.35 + 5 * 4.99 * 0.30)) < 0.01
        assert "amazon" in result["by_platform"]
        assert "kobo" in result["by_platform"]


class TestFormatDashboard:
    """Test dashboard formatting."""

    def test_dashboard_with_no_data(self):
        """Dashboard shows no data message when empty."""
        data = {"sales": [], "promotions": []}
        output = format_dashboard(data)
        assert "No sales data yet" in output
        assert "No promotion data yet" in output

    def test_dashboard_with_sales(self):
        """Dashboard includes sales summary with data."""
        data = {
            "sales": [
                {"book_title": "Test Book", "platform": "amazon", "units": 3, "price": 9.99, "date": "2024-01-15"},
            ],
            "promotions": [],
        }
        output = format_dashboard(data)
        assert "Total units sold: 3" in output
        assert "Total revenue: $29.97" in output
        assert "By platform:" in output
        assert "amazon: 3 units" in output


class TestLoadSaveData:
    """Test data loading and saving."""

    def test_load_nonexistent(self):
        """Loading a non-existent file returns None."""
        result = load_data("/nonexistent/path.json")
        assert result is None

    def test_save_and_load(self):
        """Saving and loading data round-trips correctly."""
        with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as tmp:
            tmp_path = tmp.name
        try:
            data = {"sales": [{"book_title": "Test", "platform": "amazon", "units": 5, "price": 4.99, "date": "2024-01-15"}], "promotions": []}
            save_data(tmp_path, data)
            loaded = load_data(tmp_path)
            assert loaded == data
        finally:
            os.unlink(tmp_path)


class TestAppendSales:
    """Test appending sales records."""

    def test_append_sales_creates_list(self):
        """Append creates sales list if not present."""
        data = {}
        from author_kpi_tracker.cli import append_sales
        append_sales(data, "Test Book", "amazon", 10, 9.99, "2024-01-15")
        assert "sales" in data
        assert len(data["sales"]) == 1
        assert data["sales"][0]["book_title"] == "Test Book"
        assert data["sales"][0]["units"] == 10

    def test_append_sales_multiple(self):
        """Append multiple records accumulates."""
        data = {}
        from author_kpi_tracker.cli import append_sales
        append_sales(data, "Test Book", "amazon", 10, 9.99, "2024-01-15")
        append_sales(data, "Test Book", "kobo", 5, 4.99, "2024-01-16")
        assert len(data["sales"]) == 2
        assert data["sales"][0]["platform"] == "amazon"
        assert data["sales"][1]["platform"] == "kobo"


class TestAppendPromotion:
    """Test promotion appending logic."""

    def test_append_promotion_creates_list(self):
        """Append creates promotions list if not present."""
        data = {}
        from author_kpi_tracker.cli import append_promotion
        append_promotion(data, "Test Book", "FreeBookBub Test", "freebookpromo", 200, 1500.0, "2024-01-15")
        assert "promotions" in data
        assert len(data["promotions"]) == 1
        assert data["promotions"][0]["book_title"] == "Test Book"
        assert data["promotions"][0]["units_sold"] == 200
        assert data["promotions"][0]["revenue"] == 1500.0

    def test_append_promotion_multiple(self):
        """Append multiple promotion records accumulate."""
        data = {}
        from author_kpi_tracker.cli import append_promotion
        append_promotion(data, "Test Book", "FreeBookBub Sale 1", "freebookpromo", 200, 1500.0, "2024-01-15")
        append_promotion(data, "Test Book", "BookBub Sale", "bookbub", 150, 1000.0, "2024-01-20")
        assert len(data["promotions"]) == 2
        assert data["promotions"][0]["platform"] == "freebookpromo"
        assert data["promotions"][1]["platform"] == "bookbub"