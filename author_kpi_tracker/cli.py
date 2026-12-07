"""Command-line interface for author KPI tracking."""

import argparse
import json
import os
from datetime import datetime
from typing import Any, Dict, List, Optional

import click

# Project root is the parent of the author_kpi_tracker package directory
_PROJ_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_DATAPATH = os.path.join(_PROJ_ROOT, "sales_data.json")


def _load_data() -> Dict[str, Any]:
    """Load KPI data from the JSON data file."""
    if os.path.exists(_DATAPATH):
        with open(_DATAPATH, "r") as f:
            return json.load(f)
    return {"sales": [], "promotions": []}


def _save_data(data: Dict[str, Any]) -> None:
    """Save KPI data to the JSON data file."""
    with open(_DATAPATH, "w") as f:
        json.dump(data, f, indent=2, default=str)


def append_sales(data: Dict[str, Any], book_title: str, platform: str, units: int, price: float, date: str) -> None:
    """Append a sales record to the data dict."""
    if "sales" not in data:
        data["sales"] = []
    data["sales"].append({
        "book_title": book_title,
        "platform": platform,
        "units": units,
        "price": price,
        "date": date,
    })


def append_promotion(data: Dict[str, Any], book_title: str, promotion_name: str, platform: str, units_sold: int, revenue: float, date: str) -> None:
    """Append a promotion record to the data dict."""
    if "promotions" not in data:
        data["promotions"] = []
    data["promotions"].append({
        "book_title": book_title,
        "promotion_name": promotion_name,
        "platform": platform,
        "units_sold": units_sold,
        "revenue": revenue,
        "date": date,
    })


def calculate_royalties(sales_records: List[Dict[str, Any]]) -> Dict[str, float]:
    """Calculate total royalties from sales records."""
    royalties_by_platform: Dict[str, float] = {}
    total = 0.0
    for record in sales_records:
        platform = record.get("platform", "unknown")
        units = record.get("units", 0)
        price = record.get("price", 0.0)
        rates = {"amazon": 0.35, "kobo": 0.30, "draft2digital": 0.60, "smashwords": 0.60}
        rate = rates.get(platform, 0.35)
        royalty = units * price * rate
        royalties_by_platform[platform] = royalties_by_platform.get(platform, 0.0) + royalty
        total += royalty
    return {"total": total, "by_platform": royalties_by_platform}


def format_dashboard(data: Dict[str, Any]) -> str:
    """Format a simple text dashboard from the data dict."""
    lines = []
    lines.append("=" * 50)
    lines.append("KPI TRACKER DASHBOARD")
    lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("=" * 50)

    sales = data.get("sales", [])
    if sales:
        lines.append("")
        lines.append("SALES SUMMARY")
        lines.append("-" * 30)
        total_units = sum(r.get("units", 0) for r in sales)
        total_revenue = sum(r.get("units", 0) * r.get("price", 0) for r in sales)
        lines.append(f"Total units sold: {total_units}")
        lines.append(f"Total revenue: ${total_revenue:.2f}")
        platform_units: Dict[str, int] = {}
        for r in sales:
            p = r.get("platform", "unknown")
            platform_units[p] = platform_units.get(p, 0) + r.get("units", 0)
        lines.append("By platform:")
        for p, u in sorted(platform_units.items()):
            lines.append(f"  {p}: {u} units")
    else:
        lines.append("")
        lines.append("SALES SUMMARY")
        lines.append("-" * 30)
        lines.append("No sales data yet.")

    promotions = data.get("promotions", [])
    if promotions:
        lines.append("")
        lines.append("PROMOTION SUMMARY")
        lines.append("-" * 30)
        total_promo_units = sum(r.get("units_sold", 0) for r in promotions)
        lines.append(f"Total promotion units: {total_promo_units}")
    else:
        lines.append("")
        lines.append("PROMOTION SUMMARY")
        lines.append("-" * 30)
        lines.append("No promotion data yet.")

    lines.append("")
    lines.append("ROYALTIES")
    lines.append("-" * 30)
    royalties = calculate_royalties(sales)
    lines.append(f"Total royalties: ${royalties['total']:.2f}")
    for platform, amt in sorted(royalties["by_platform"].items()):
        lines.append(f"  {platform}: ${amt:.2f}")

    lines.append("=" * 50)
    return "\n".join(lines)


@click.group()
def main():
    """author-kpi-tracker-cli: Track book sales, royalties, promotion performance, and response times."""
    pass


@main.command()
@click.option("--book-title", required=True, help="Book title")
@click.option("--platform", type=click.Choice(["amazon", "kobo", "draft2digital", "smashwords"]), required=True, help="Sales platform")
@click.option("--units", required=True, type=int, help="Units sold")
@click.option("--price", required=True, type=float, help="Book price in USD")
@click.option("--date", default=None, help="Sale date (YYYY-MM-DD, defaults to today)")
def add_sales(book_title: str, platform: str, units: int, price: float, date: Optional[str]) -> None:
    """Add a sales record."""
    if date is None:
        date = datetime.now().strftime("%Y-%m-%d")
    data = _load_data()
    append_sales(data, book_title, platform, units, price, date)
    _save_data(data)
    click.echo(f"✓ Added sales: {book_title} on {platform}, {units} units at ${price:.2f} each on {date}")


@main.command()
@click.option("--book-title", required=True, help="Book title")
@click.option("--promotion-name", required=True, help="Promotion name (e.g. FreeBookBub, BookBub)")
@click.option("--platform", type=click.Choice(["freebookpromo", "bookbub", "amazon-ads", "facebook"]), required=True, help="Promotion platform")
@click.option("--units-sold", required=True, type=int, help="Units sold during promotion")
@click.option("--revenue", required=True, type=float, help="Revenue from promotion")
@click.option("--date", default=None, help="Promotion date (YYYY-MM-DD, defaults to today)")
def add_promotion(book_title: str, promotion_name: str, platform: str, units_sold: int, revenue: float, date: Optional[str]) -> None:
    """Add a promotion record."""
    if date is None:
        date = datetime.now().strftime("%Y-%m-%d")
    data = _load_data()
    append_promotion(data, book_title, promotion_name, platform, units_sold, revenue, date)
    _save_data(data)
    click.echo(f"✓ Added promotion: {book_title} - {promotion_name} on {platform}, {units_sold} units, ${revenue:.2f} on {date}")


@main.command()
def dashboard() -> None:
    """Show a simple text dashboard of all tracked data."""
    data = _load_data()
    print(format_dashboard(data))


@main.command()
@click.option("--output", type=click.Choice(["csv", "json"]), default="json", help="Export format")
@click.option("--path", default="sales_export", help="Output file path (without extension)")
def export(output: str, path: str) -> None:
    """Export data to CSV or JSON format."""
    data = _load_data()

    if output == "json":
        out_path = os.path.join(_PROJ_ROOT, f"{path}.json")
        _save_data(data)
        click.echo(f"✓ Exported to JSON: {out_path}")
    elif output == "csv":
        import csv
        out_path = os.path.join(_PROJ_ROOT, f"{path}.csv")
        sales = data.get("sales", [])
        with open(out_path, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["book_title", "platform", "units", "price", "date"])
            for r in sales:
                writer.writerow([r.get("book_title", ""), r.get("platform", ""), r.get("units", 0), r.get("price", 0), r.get("date", "")])
        click.echo(f"✓ Exported to CSV: {out_path}")


@main.command()
@click.option("--host", default="localhost", help="Ollama host")
@click.option("--model", default="llama2", help="Ollama model name")
def analyze(host: str, model: str) -> None:
    """Run optional local LLM analysis with Ollama."""
    import requests

    data = _load_data()
    sales = data.get("sales", [])

    if not sales:
        click.echo("No sales data to analyze.")
        return

    total_units = sum(r.get("units", 0) for r in sales)
    platform_counts: Dict[str, int] = {}
    for r in sales:
        p = r.get("platform", "unknown")
        platform_counts[p] = platform_counts.get(p, 0) + r.get("units", 0)

    summary = f"""Sales analysis summary:
- Total units sold: {total_units}
- By platform: {json.dumps(platform_counts, indent=2)}
- Records: {len(sales)}

Please provide insights on sales trends, royalty calculations, and promotion effectiveness."""

    try:
        resp = requests.post(
            f"http://{host}:11434/api/generate",
            json={"model": model, "prompt": summary},
            timeout=30,
        )
        resp.raise_for_status()
        lines = resp.iter_lines()
        analysis_text = ""
        for line in lines:
            if line:
                data = json.loads(line.decode("utf-8"))
                if "response" in data:
                    analysis_text += data["response"]

        click.echo("=" * 50)
        click.echo("OLLAMA ANALYSIS")
        click.echo("=" * 50)
        click.echo(analysis_text)
    except Exception as e:
        click.echo(f"⚠ Ollama not available or error: {e}")
        click.echo("Running offline analysis instead:")
        click.echo(f"- Total units: {total_units}")
        click.echo(f"- Platform distribution: {json.dumps(platform_counts, indent=2)}")
        if len(sales) > 5:
            click.echo(f"- Average units per sale: {total_units / len(sales):.1f}")


def load_data(path: str) -> Optional[Dict[str, Any]]:
    """Load KPI data from a JSON file (public API for tests)."""
    if not os.path.exists(path):
        return None
    with open(path, "r") as f:
        return json.load(f)


def save_data(path: str, data: Dict[str, Any]) -> None:
    """Save KPI data to a JSON file (public API for tests)."""
    with open(path, "w") as f:
        json.dump(data, f, indent=2, default=str)
