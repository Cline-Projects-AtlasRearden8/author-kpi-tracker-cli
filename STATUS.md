# Status: author-kpi-tracker-cli

## What was built

A Python CLI tool (`author-kpi`) for indie authors to track book sales, royalties, promotion performance, and response times across KDP and other platforms.

**Core modules:**
- `author_kpi_tracker.cli` — CLI entry point with 5 commands
- Data storage in `sales_data.json` (JSON format with sales and promotions records)
- Royalty calculation with platform-specific rates (Amazon 35%, Kobo 30%, Draft2Digital 60%, Smashwords 60%)
- Optional local LLM analysis via Ollama (with graceful fallback when Ollama is unavailable)

**CLI commands:**
- `add-sales` — Add a sales record (--book-title, --platform, --units, --price, --date)
- `add-promotion` — Add a promotion record (--book-title, --promotion-name, --platform, --units-sold, --revenue, --date)
- `dashboard` — Show a text-based KPI dashboard
- `export` — Export data to JSON or CSV format
- `analyze` — Run optional LLM analysis with Ollama (defaults to localhost:11434, llama2 model)

**Key data model:**
```json
{
  "sales": [{"book_title": "string", "platform": "amazon|kobo|draft2digital|smashwords", "units": int, "price": float, "date": "YYYY-MM-DD"}],
  "promotions": [{"book_title": "string", "promotion_name": "string", "platform": "freebookpromo|bookbub|amazon-ads|facebook", "units_sold": int, "revenue": float, "date": "YYYY-MM-DD"}]
}
```

## How to run it

```bash
# Install
pip install -e .

# Add a sales record
author-kpi add-sales \
  --book-title "The Massive AI Manual" \
  --platform amazon \
  --units 50 \
  --price 9.99

# Add a promotion record
author-kpi add-promotion \
  --book-title "The Massive AI Manual" \
  --promotion-name "FreeBookBub Summer Sale" \
  --platform freebookpromo \
  --units-sold 200 \
  --revenue 1500.00

# Show dashboard
author-kpi dashboard

# Export data
author-kpi export --output json --path my_exports/sales
author-kpi export --output csv --path my_exports/sales

# Run Ollama LLM analysis (requires Ollama running locally)
author-kpi analyze
```

## Verification results

**Tests:** 13/13 pytest tests pass, covering:
- Royalty calculation (amazon, kobo, draft2digital, smashwords, mixed platforms)
- Dashboard formatting (with and without data)
- Data load/save round-trip
- Appending sales records
- Appending promotion records (newly added)

**CLI functionality tested:**
- Adding sales records → persists to `sales_data.json`
- Adding promotion records → persists to `sales_data.json`
- Dashboard output includes sales summary, promotion summary, and royalty calculations
- JSON export creates valid JSON file
- CSV export creates valid CSV file with headers

**Files created:**
- `idea.md` — Project idea with VERDICT: BUILD
- `LICENSE` — MIT License (c) 2026 Asdale Dynamics, LLC
- `README.md` — Usage documentation with copy-paste commands, including Asdale Dynamics, LLC credit
- `author_kpi_tracker/__init__.py` — Package init
- `author_kpi_tracker/cli.py` — Main CLI module (5 commands + helpers)
- `sales_data.json` — Data storage file (auto-generated)
- `tests/test_kpi.py` — 13 pytest tests
- `.gitignore` — Excludes `__pycache__/` and `*.pyc`
- `.github/workflows/` — Not created (as specified)

**Known gaps:**
- Ollama/LLM analysis requires a running Ollama server (optional, gracefully falls back to offline analysis)
- No web dashboard or GUI — CLI only
- No authentication/API integration with KDP (data must be manually imported via CSV/JSON export)
- Promotion platforms are tracked but not integrated with live APIs
- No user authentication or multi-user support