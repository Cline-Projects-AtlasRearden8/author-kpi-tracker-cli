# author-kpi-tracker-cli

Python CLI that tracks book sales, royalties, promotion performance, and response times for indie authors across KDP and other platforms.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

**Copyright (c) 2026 Asdale Dynamics, LLC**

## Usage

### Installation

```bash
pip install -e .
```

### CLI Commands

#### Add a sales record

```bash
author-kpi add-sales   --book-title "The Massive AI Manual"   --platform amazon   --units 50   --price 9.99
```

#### Add a promotion record

```bash
author-kpi add-promotion   --book-title "The Massive AI Manual"   --promotion-name "FreeBookBub Summer Sale"   --platform freebookpromo   --units-sold 200   --revenue 1500.00
```

#### Show dashboard

```bash
author-kpi dashboard
```

#### Export data

```bash
author-kpi export --output json --path my_exports/sales
author-kpi export --output csv --path my_exports/sales
```

#### Run optional LLM analysis with Ollama

```bash
author-kpi analyze
```

## Project Structure

```text
author-kpi-tracker-cli/
├── LICENSE          # MIT License (c) 2026 Asdale Dynamics, LLC
├── idea.md          # Idea definition and verdict
├── README.md        # This file
├── sales_data.json  # Auto-generated data file
└── author_kpi_tracker/
    ├── __init__.py
    └── cli.py       # Main CLI module
```

## Data Model

Sales data is stored in `sales_data.json` with the following structure:

```json
{
  "sales": [
    {
      "book_title": "string",
      "platform": "amazon|kobo|draft2digital|smashwords",
      "units": int,
      "price": float,
      "date": "YYYY-MM-DD"
    }
  ],
  "promotions": [
    {
      "book_title": "string",
      "promotion_name": "string",
      "platform": "freebookpromo|bookbub|amazon-ads|facebook",
      "units_sold": int,
      "revenue": float,
      "date": "YYYY-MM-DD"
    }
  ]
}
```

## Royalty Calculation

Royalty rates per platform:

- Amazon: 35%
- Kobo: 30%
- Draft2Digital: 60%
- Smashwords: 60%

## Development

### Run tests

```bash
pytest
```

### Add a new command

Edit `author_kpi_tracker/cli.py` and add a new `@main.command()` decorated function.

## Files Created

- `idea.md` — Project idea with VERDICT: BUILD
- `LICENSE` — MIT License (c) 2026 Asdale Dynamics, LLC
- `README.md` — Usage documentation with copy-paste commands
- `author_kpi_tracker/__init__.py` — Package init
- `author_kpi_tracker/cli.py` — Main CLI module (5 commands + helpers)
- `sales_data.json` — Data storage file (auto-generated)
- `tests/test_kpi.py` — 13 pytest tests
- `.gitignore` — Excludes `__pycache__/` and `*.pyc`
- `.github/workflows/` — Not created (as specified)
