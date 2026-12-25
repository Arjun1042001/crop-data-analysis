# Crop Data Analysis - Step Sheet (simple)

Run every step yourself, one by one. Take a screenshot after each big step.

## Part 1 - Python analysis (about 40 minutes)

1. Open AWS CloudShell (or your laptop terminal) and open this project folder.
2. Install tools (one time):
   `pip install pandas matplotlib openpyxl`
3. Run the analysis:
   `python3 analyze_crops.py`
4. See the output: rows loaded, average yield by crop, by state, corn trend.
5. Open the 3 chart files and check they look right:
   - chart_yield_by_crop.png
   - chart_yield_by_state.png
   - chart_corn_trend.png
6. Open crop_analysis_summary.xlsx - it has 3 sheets (crop, state, corn trend).

## Part 2 - Write your 3 findings (your own words, 1 line each)

Example shape only - write what YOU see in your charts:
1. Which crop gives the highest average yield?
2. Which state gives the best average yield?
3. Wet years (rain 950mm+) vs dry years (under 800mm) - how big is the yield gap?

## Part 3 - AI touch with Amazon Bedrock (about 15 minutes)

1. AWS Console - search "Bedrock" - open it (region: N. Virginia, us-east-1).
2. Left menu - "Model access" - find an Amazon Titan text model - enable access (Amazon models usually turn on fast).
3. Left menu - "Chat / Text playground" - select the Titan model.
4. Paste this prompt, with YOUR 3 findings in it:

   "I analyzed US crop yield data from 2016 to 2025. My findings are: (paste your 3 findings here). Write a short, simple summary for a farmer in 5 lines: what the data says, and one practical suggestion."

5. Run it. Screenshot the AI summary - it goes in the project README as the AI section.

Note: if model access takes time, finish Part 1 and 2 first - the project is complete without the AI part. The AI part is a bonus touch.

## Part 4 - Finish

1. Put the 3 charts + AI screenshot in a screenshots folder.
2. Push the project to GitHub (new public repo: crop-data-analysis).
3. The AgriTech resume gets this project after the push is verified.

## Part 5 - ML touch: yield prediction (about 15 minutes)

1. Install the ML library (one time):
   `pip install scikit-learn`
2. Run it:
   `python3 ml_yield_prediction.py`
3. See: model accuracy (R2 score) + predicted Corn yield for a wet year (1000mm) vs a dry year (700mm).
4. Screenshot the output - this is your ML proof.
5. Interview line: "I trained a small regression model - give it rainfall and fertilizer, it predicts the crop yield."
