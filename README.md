# Crop Data Analysis Project

Analysis of US crop production data (2016-2025) using Python, with an AI summary touch using Amazon Bedrock.

## What this project does

- Loads crop data for 6 US states and 5 crops (Corn, Soybean, Wheat, Cotton, Rice) - 210 records
- Cleans and checks the data with pandas
- Finds average yield by crop and by state, and the 10-year Corn yield trend
- Compares yield in wet years vs dry years (rainfall effect)
- Creates 3 charts and an Excel summary file
- Uses Amazon Bedrock (Titan text model) to turn the findings into a simple farmer-friendly summary

## Files

- `data/crop_yield_data.csv` - sample crop dataset
- `analyze_crops.py` - the analysis script
- `ml_yield_prediction.py` - small ML model that predicts Corn yield from rainfall and fertilizer
- `chart_yield_by_crop.png`, `chart_yield_by_state.png`, `chart_corn_trend.png` - charts (created by the script)
- `crop_analysis_summary.xlsx` - Excel summary (created by the script)

## How to run

```
pip install pandas matplotlib openpyxl
python3 analyze_crops.py
```

## Skills shown

Python (pandas, matplotlib), Excel reporting, data cleaning, chart building, Amazon Bedrock (generative AI summary), scikit-learn (linear regression yield prediction)

Data note: the dataset is sample data created for learning and portfolio practice.

Built by Mallikarjunarao Nadikudi
