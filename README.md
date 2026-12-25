# Crop Data Analysis with AI and ML

Analysis of US crop production data (2016-2025) using Python, a machine learning model, and Amazon Bedrock AI.

## Results

- **Indiana** gives the best average yield - about **6,140 kg/ha**
- **Corn yield is rising** - 10,655 kg/ha in 2016 to **11,867 kg/ha** in 2025
- **Rainfall matters** - Corn with high rain (950mm+): **11,853 kg/ha**; with low rain (under 800mm): **10,249 kg/ha**
- **ML model** (linear regression) predicts Corn yield from rainfall and fertilizer - **R2 accuracy 0.76**; prediction: 11,449 kg/ha for a wet year vs 10,065 kg/ha for a dry year

## Charts

**Average yield by crop**

![Yield by crop](chart_yield_by_crop.png)

**Average yield by state**

![Yield by state](chart_yield_by_state.png)

**Corn yield trend 2016-2025**

![Corn trend](chart_corn_trend.png)

## AI summary (Amazon Bedrock)

The findings were given to Amazon Bedrock (Nova 2 Lite), which wrote a simple farmer summary - see [ai_summary.md](ai_summary.md). Practical tip from the AI: in drier areas, invest in efficient irrigation to boost yields closer to high-rainfall levels.

## What this project does

- Loads crop data for 6 US states and 5 crops (Corn, Soybean, Wheat, Cotton, Rice) - 210 records
- Cleans and checks the data with pandas
- Finds average yield by crop and by state, and the 10-year Corn yield trend
- Creates 3 charts and an Excel summary file
- Trains a small ML model (scikit-learn linear regression) to predict Corn yield
- Uses Amazon Bedrock to turn the findings into a simple farmer-friendly summary

## Files

- `data/crop_yield_data.csv` - sample crop dataset
- `analyze_crops.py` - the analysis script
- `ml_yield_prediction.py` - ML model that predicts Corn yield from rainfall and fertilizer
- `ai_summary.md` - the Amazon Bedrock AI summary
- `chart_yield_by_crop.png`, `chart_yield_by_state.png`, `chart_corn_trend.png` - charts
- `crop_analysis_summary.xlsx` - Excel summary

## How to run

```
pip install pandas matplotlib openpyxl scikit-learn
python3 analyze_crops.py
python3 ml_yield_prediction.py
```

## Skills shown

Python (pandas, matplotlib), Excel reporting, data cleaning, chart building, machine learning (scikit-learn), Amazon Bedrock (generative AI)

Data note: the dataset is sample data created for learning and portfolio practice.

Built by Mallikarjunarao Nadikudi
