# Multan Fast Food Consumer Analysis

A statistical analysis of fast food chain preferences by age demographic in Multan, Pakistan using Foodpanda order data.

## 📊 Overview

This project analyzes **6,000 Foodpanda orders** (1,256 from Multan) to understand:
- Fast food chain preferences across age groups (Teenager, Adult, Senior)
- Order price variations among demographics
- Statistical significance of preference patterns

## 🔬 Key Findings

| Demographic | Preferred Chain | Avg Order (PKR) |
|-------------|-----------------|-----------------|
| Teenager    | Subway (23.8%)  | 832.21          |
| Adult       | Subway (22.4%)  | 776.46          |
| Senior      | Pizza Hut (21.9%)| 798.95          |

**Statistical Results:**
- **ANOVA Test**: No significant price difference among age groups (p = 0.140)
- **Chi-Square Test**: No significant relationship between age and restaurant preference (p = 0.356)

## 📁 Project Structure

```
├── Foodpanda Analysis Dataset.csv   # Raw dataset (6,000 orders)
├── multan_fastfood_analysis.py      # Main analysis script
├── create_excel.py                  # Excel report generator (ANOVA, Chi-Square)
├── create_visualizations.py         # Chart generation script
├── averagedata.py                   # Average price calculations
├── filterdata.py                    # Data filtering utilities
├── multan_anova_analysis.py         # Detailed ANOVA analysis
├── convert-multan-pdf.js            # Markdown to PDF converter
├── Multan_FastFood_Research_Final.md # Complete research paper
├── Foodpanda_Analysis_Report.xlsx   # Excel report with all sheets
└── *.pdf / *.png                    # Generated reports & visualizations
```

## 🛠️ Tech Stack

**Python Libraries:**
- `pandas` - Data manipulation
- `scipy` - Statistical testing (ANOVA, Chi-Square)
- `openpyxl` - Excel file generation

**Node.js Libraries:**
- `md-to-pdf` - Markdown to PDF conversion

## 🚀 Getting Started

### Prerequisites
- Python 3.x
- Node.js (for PDF generation)

### Installation

```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install Python dependencies
pip install pandas scipy openpyxl

# Install Node.js dependencies
npm install
```

### Running Analysis

```bash
# Run main analysis
python multan_fastfood_analysis.py

# Generate Excel report
python create_excel.py

# Generate visualizations
python create_visualizations.py

# Convert markdown to PDF
node convert-multan-pdf.js
```

## 📈 Output Files

| File | Description |
|------|-------------|
| `multan_analysis_results.txt` | Console analysis output |
| `Foodpanda_Analysis_Report.xlsx` | Multi-sheet Excel report |
| `Multan_FastFood_Research_Final.md` | Complete research paper |
| `Multan_Analysis_Charts.png` | Statistical visualizations |

## 👥 Authors

- Constantino, Solomon
- Monterola, Cristian Jee
- Arcenal, Julbren Rusty
- Potot, Mark Joseph
- Mancao, Benjie Jr.
- Caube, Riper

## 📄 License

This project is for educational purposes.

---
*Analysis Date: January 2026*
