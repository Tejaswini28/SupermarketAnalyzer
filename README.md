# Supermarket Analyzer

An AI-powered Streamlit analyst that turns supermarket sales, inventory, expiry, pricing, and shelf allocation into clear actions.

## Run

```bash
cd "Supermarket Analyst Agent"
uv sync
uv run streamlit run app.py
```

Select **Load provided demo** to analyze the included `supermarket_mvp_sample_30_skus_3_months.csv`, or upload one CSV in the same daily-history schema.

Required fields are `Date`, `Product_ID`, `Product_Name`, `Category`, `Unit_Cost`, `Regular_Price`, `Actual_Selling_Price`, `Units_Sold`, `Ending_Inventory`, `Shelf_ID`, and `Shelf_Facings`. The supplied dataset also supports beginning inventory, received units, waste, expiry date, promotion flag, and discount percentage.

## AI chat

The dashboard works without AI credentials. For Groq-powered explanations, create `.streamlit/secrets.toml`:

```toml
GROQ_API_KEY = "your_key_here"
```

The app uses calculated findings as the source of truth; Groq only explains them in plain language.
