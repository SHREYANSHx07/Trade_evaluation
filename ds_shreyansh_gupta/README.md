# Web3 Trading Team - Data Science Assignment

**Candidate:** Shreyansh Gupta  
**Submission Date:** January 2025

## 📋 Project Overview

This project analyzes the relationship between trader behavior and market sentiment using two key datasets:
1. **Bitcoin Market Sentiment Dataset** - Fear & Greed Index with daily sentiment classifications
2. **Historical Trader Data from Hyperliquid** - Detailed trading records with PnL, leverage, and execution data

## 🎯 Objective

Analyze how trading behavior (profitability, risk, volume, leverage) aligns or diverges from overall market sentiment (fear vs greed) to identify hidden trends and signals for smarter trading strategies.

## 📁 Project Structure

```
ds_shreyansh_gupta/
├── notebook_1.ipynb          # Main analysis notebook (Google Colab)
├── csv_files/                # Data files
│   ├── fear_greed_index.csv
│   ├── historical_data.csv
│   └── processed_merged_data.csv
├── outputs/                  # Generated visualizations and results
│   ├── eda_overview.png
│   ├── trading_behavior_analysis.png
│   ├── sentiment_analysis.png
│   ├── advanced_analysis.png
│   └── insights_summary.json
├── ds_report.pdf            # Final insights report
└── README.md               # This file
```

## 🚀 Setup Instructions

### Option 1: Google Colab (Recommended)
1. Open the notebook in Google Colab: [notebook_1.ipynb](https://colab.research.google.com/)
2. Upload the `csv_files` folder to your Colab environment
3. Run all cells sequentially
4. Download generated outputs from the `outputs` folder

### Option 2: Local Environment
1. Install required packages:
   ```bash
   pip install pandas numpy matplotlib seaborn plotly scipy jupyter
   ```
2. Clone/download this repository
3. Open `notebook_1.ipynb` in Jupyter Notebook
4. Run all cells

## 📊 Analysis Components

### 1. Data Loading and Exploration
- Dataset structure analysis
- Data quality assessment
- Missing value analysis

### 2. Data Preprocessing
- Date formatting and merging
- Feature engineering
- Sentiment categorization

### 3. Exploratory Data Analysis (EDA)
- Market sentiment trends over time
- Trading volume patterns
- Profitability analysis
- Risk-return profiles

### 4. Core Analysis
- Trader behavior vs market sentiment correlation
- Performance metrics by sentiment category
- Statistical significance testing

### 5. Advanced Analytics
- Risk-return analysis by sentiment
- Correlation matrices
- Effect size calculations

### 6. Insights and Recommendations
- Key findings summary
- Trading strategy recommendations
- Risk management guidelines

## 📈 Key Findings

*[Findings will be populated after running the analysis]*

## 🔧 Technical Requirements

- Python 3.7+
- pandas >= 1.3.0
- numpy >= 1.21.0
- matplotlib >= 3.4.0
- seaborn >= 0.11.0
- plotly >= 5.0.0
- scipy >= 1.7.0

## 📝 Usage Notes

1. **Data Privacy**: All trading data has been anonymized
2. **Reproducibility**: Set random seeds for consistent results
3. **Performance**: Large datasets may require significant processing time
4. **Memory**: Ensure sufficient RAM for data processing

## 🎯 Expected Outcomes

After running the complete analysis, you will have:
- Comprehensive understanding of sentiment-trading relationships
- Statistical validation of findings
- Actionable trading strategy recommendations
- Risk management guidelines
- Visual insights through charts and graphs

## 📞 Contact

**Shreyansh Gupta**  
Email: [Your Email]  
LinkedIn: [Your LinkedIn]

---

*This project is part of the Web3 Trading Team data science assignment submission.*
