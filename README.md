# Portfolio Optimization for Wine Importer "Slurpini"
**Data-Driven B2B & Retail Procurement Strategy across Italian Wine Tiers**

## Project Overview
Traditional wine sourcing relies heavily on subjective tastings and appellation prestige. This project establishes an objective, data-driven procurement framework for **Slurpini**, an independent wine importer serving both high-volume hospitality venues (B2B) and direct-to-consumer retail clients (B2C).

Analyzing a scraped Vivino dataset of **409,777 raw records** consolidated into **2,953 unique Italian wines**, this analysis evaluates price-to-quality dynamics, segments the market into four commercial price tiers, and introduces a **Log-Price Value Index** to guide capital allocation.

---

## Repository Structure
```text
slurpini-wine-procurement/
├── data/
│   ├── raw/                     # Original Vivino Excel export (16 sheets)
│   └── processed/               # Cleaned & enriched Italian wine dataset (CSV)
├── images/                      # High-resolution visualizations used in reporting
├── notebooks/
│   └── slurpini_analysis.ipynb  # End-to-end ETL, statistical validation & B2B strategy
├── src/
│   ├── __init__.py
│   └── metrics.py               # Modular functions (Mojibake repair, grape extraction, value index)
├── .gitignore
├── README.md
└── requirements.txt
```

---

## Methodology & Key Analytical Findings

### 1. Reproducible ETL & Feature Engineering (`src/metrics.py`)
* **RegEx Tuple Parsing:** Extracted unparsed CSV strings containing internal commas and stringified Python tuples without column drift.
* **Encoding Repair:** Fixed legacy Mac OS Roman Mojibake artifacts across all raw string attributes (`name`, `country`, `region`).
* **Multi-Metric Aggregation:** Consolidated duplicate retailer snapshots per unique wine using median price (mitigating outlier markups), maximum review count, and mean rating.
* **Varietal Mapping:** Extracted grape varieties for >60% of the catalog via a 40+ keyword lookup dictionary linking DOC/DOCG appellations to dominant grapes.

### 2. Price-Quality Dynamics & Statistical Validation
* **Weak Price-to-Rating Correlation:** Retail price shows a heavily right-skewed distribution (median: €80.16, mean: €182.72) with negligible linear correlation to rating ($r = 0.072$) and weak rank-order correlation (Spearman $\rho = 0.192$).
* **Review Volume Independence:** Near-zero correlation between review count and rating ($r = 0.005$) confirms that consumer scores are not inflated by mass-market volume.
* **Luxury Quality Plateau (€50+):** Ratings rise up to Tier 3 (€50–100, median 4.10) but plateau in Tier 4 (€100+, median 4.00, mean 4.05), showing that prices above €50 reflect brand equity and scarcity rather than higher consumer satisfaction.

![Correlation Analysis](images/fig_correlation_vertical.png)

### 3. Value Champions & Log-Price Value Index
To compare consumer appreciation across skewed price brackets without distorting relative price jumps, wines with $\ge 50$ reviews were scored using the **Log-Price Value Index**:

$$\text{Log-Price Value Index} = \frac{\text{Rating}}{\ln(\text{Price})}$$

* **26 Value Champions ($\le €20$, Rating $\ge 4.2$, Reviews $\ge 50$):** Led by *Luna Argenta Appassimento Rosso 2020* (€7.50, rating 4.3, Index: **2.13**), demonstrating strong margin potential in southern varieties (Primitivo, Moscato, Negroamaro).

![Price vs Rating](images/fig_slide.png)

---

## Strategic B2B Recommendations & Capital Allocation

| Portfolio Attribute | Tier 1: €0–20 (40% Budget) | Tier 2: €20–50 (35% Budget) | Tier 3: €50–100 (20% Budget) | Tier 4: €100+ (5% Budget) |
| :--- | :--- | :--- | :--- | :--- |
| **Commercial Role** | House Wines & By-the-Glass | Casual Dining Sweet Spot | Fine Dining Benchmarks | Prestige & Collector Wines |
| **Mean Log-Price Value Index** | **1.50** | **1.12** | **0.95** | **0.73** |
| **Inventory Strategy** | High-turnover core stock | Primary revenue driver | Selected fine-dining stock | Client pre-order only |
| **Top Benchmark Pick** | *Luna Argenta Appassimento Rosso 2020* (€7.50) | *San Marzano 60 Sessantanni Primitivo 2018* (€21.97) | *Antinori Cervaro della Sala 2017* (€54.23) | *Nino Negri 5 Stelle Sfursat 2018* (€101.50) |

---

Markdown
## Getting Started

1. **Clone the repository:**

   ```bash
   git clone [https://github.com/rphogers/slurpini-wine-procurement.git](https://github.com/rphogers/slurpini-wine-procurement.git)
   cd slurpini-wine-procurement
   ```

2. **Create and activate a virtual environment:**

   ```bash
   python -m venv .venv
   # Windows (PowerShell):
   .\.venv\Scripts\Activate.ps1
   # macOS / Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the notebook:**
   Open `notebooks/slurpini_analysis.ipynb` in VS Code or Jupyter, select the `.venv` kernel, and run all cells.
````