Problem: Indie authors publishing on KDP spend 3-5 hours weekly manually copying sales data from the KDP dashboard into spreadsheets to track royalties, because the dashboard doesn't export to CSV, royalties are calculated on a complex sliding scale that's easy to get wrong, and promotion performance (FreeBooksy, BookBub, Amazon Ads) must be tracked separately in another spreadsheet, creating a fragmented view of business health. Example: A romance author with 3 books who runs a FreeBookBub promotion needs to manually reconcile 2 CSV files, calculate 35% royalty rates, and still can't tell which promotion drove the most sales.

Who: Indie authors on KDP and other platforms who publish multiple books and run periodic promotions, particularly those without a dedicated business manager or accounting staff. Self-publishers who treat writing as a business but lack time for manual data entry.

Today: They cope by manually downloading CSV reports from KDP, manually entering promotion results from services like FreeBooksy or BookBub into Excel, and using formulas to calculate royalties. This hurts because it's time-consuming (3-5 hours/week), prone to calculation errors that cost money, provides no consolidated analytics or trend analysis across books or promotions, and creates stress during tax season.

Alternatives: 
1. KDP Dashboard (amazon.kdp.amazon.com) - web-only interface, no CSV export for royalty calculations, no multi-platform tracking beyond Amazon, limited to Amazon sales data only; requires internet connection and manual navigation.
2. Publisher Rocket or BookReport - paid web SaaS tools, monthly subscription fees ($29-49/mo), closed source, no CLI or local data control, lock-in to their platforms, cannot run offline or integrate local LLMs.

Why this wins: CLI-first works offline or online, aggregates KDP + Draft2Digital + Smashwords data in one place, auto-calculates royalties per platform using correct rates, tracks promotion ROI across all channels (FreeBooksy, BookBub, Amazon Ads, Facebook), optional local LLM analysis with Ollama for trend insights and marketing recommendations, one-time payment not subscription, full data ownership, Python extensibility for custom workflows.

VERDICT: BUILD