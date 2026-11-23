Real Estate Investment Analyzer
Overview

The Real Estate Investment Analyzer is a machine learning application designed to estimate residential property values, evaluate renovation opportunities, and assist real estate investors in making data-driven acquisition decisions.

This project uses the Ames Housing Dataset and Random Forest Regression to estimate a property's fair market value and simulate renovation outcomes. Users can adjust property characteristics, select renovation strategies, and analyze expected profit, return on investment (ROI), and investment attractiveness.

The application transforms a traditional house-price prediction model into a practical real estate investment decision-support tool.

Business Problem

Real estate investors, house flippers, and property acquisition firms regularly need to answer several important questions:

What is a property worth today?
What could the property be worth after renovation?
How much should be invested in renovations?
Will the project generate a positive return?
Is the investment financially attractive?

Traditional valuation methods often require manual appraisal, market research, and subjective judgment. This project automates much of that analysis through machine learning.

Project Objectives
Estimate current property market value
Predict After Repair Value (ARV)
Evaluate renovation strategies
Calculate expected profit
Calculate return on investment (ROI)
Generate investment recommendations
Demonstrate deployment of a machine learning solution through an interactive Streamlit application
Dataset
Source

Ames Housing Dataset

Dataset Characteristics
1,460 residential properties
81 housing features
Target variable: SalePrice

Examples of features include:

Neighborhood
Overall Quality
Overall Condition
Living Area
Lot Area
Basement Area
Garage Capacity
Year Built
Number of Bathrooms
Exploratory Data Analysis

Several exploratory analyses were conducted to identify key drivers of property value.

Key Findings
Housing Price Distribution
Housing prices are positively skewed
Most homes sell between $100,000 and $250,000
Luxury properties extend beyond $700,000
Overall Quality vs Sale Price

OverallQual was identified as one of the strongest predictors of home value.

Higher-quality homes consistently sell for significantly higher prices.

Missing Value Analysis

Several variables contained substantial missing values, including:

PoolQC
Fence
Alley
MiscFeature

Appropriate preprocessing techniques were applied before model development.

Machine Learning Models
Linear Regression Model

A multiple linear regression model was developed as a baseline.

Performance:

Metric	Value
R²	0.872
MAE	$20,459
RMSE	$31,281
Random Forest Regressor

A Random Forest model was developed to improve prediction accuracy.

Performance:

Metric	Value
R²	0.894
MAE	$17,494
RMSE	$28,481

The Random Forest model outperformed Linear Regression across all evaluation metrics and was selected as the final predictive model.

Streamlit Deployment Model

A second Random Forest model was developed specifically for deployment.

Features Used
Neighborhood
OverallQual
OverallCond
GrLivArea
LotArea
YearBuilt
GarageCars
GarageArea
TotalBsmtSF
FullBath
Performance
Metric	Value
R²	0.897
MAE	$17,658
RMSE	$28,068

Despite using significantly fewer features, the deployment model maintained excellent predictive performance.

Feature Importance

The model identified the most influential factors affecting housing value.

Feature	Importance
OverallQual	57.8%
GrLivArea	16.3%
TotalBsmtSF	8.2%
LotArea	4.0%
YearBuilt	3.8%
GarageArea	3.1%
Key Insight

Overall property quality is the most important driver of housing value, making renovation quality a critical variable in investment decisions.

Application Features

The Streamlit application provides:

✅ Property valuation

✅ Renovation scenario modeling

✅ After Repair Value estimation

✅ ROI calculation

✅ Profit estimation

✅ Investment scoring

✅ Investment recommendation engine

✅ Downloadable investment reports

Example Analysis
Inputs
Neighborhood: NridgHt
Property Quality: 6
Living Area: 2,000 sq ft
Purchase Price: $250,000
Renovation Package: Kitchen Remodel
Outputs
Current Value: $280,000
After Repair Value: $345,000
Renovation Cost: $35,000
Expected Profit: $60,000
ROI: 21.1%
Recommendation: BUY
Project Structure

RealEstateInvestmentAnalyzer

data/

train.csv
test.csv

models/

housing_price_model.pkl
investment_analyzer_model.pkl

outputs/

predictions.csv
actual_vs_predicted.png
feature_importance.png
sale_price_distribution.png

Source Files:

app.py
app_model.py
exploratory_analysis.py
predict_test_data.py
property_value_model.py

Other Files:

requirements.txt
README.md
.gitignore
Installation

Clone repository:

git clone https://github.com/YOUR_USERNAME/RealEstateInvestmentAnalyzer.git

Navigate to project folder:

cd RealEstateInvestmentAnalyzer

Create virtual environment:

python -m venv .venv

Activate environment:

..venv\Scripts\Activate.ps1

Install dependencies:

pip install -r requirements.txt

Running the Application

Launch Streamlit:

streamlit run app.py

The application will open automatically in your browser.

If not, navigate to:

http://localhost:8501

Future Enhancements
Zillow API integration
Google Maps integration
Advanced renovation planning
PDF investor reports
Property comparison tools
Streamlit Cloud deployment
Docker containerization
Automated market analysis
Technologies Used
Python
Pandas
NumPy
Matplotlib
Seaborn
Scikit-Learn
Random Forest Regression
Joblib
Streamlit
Git
GitHub
Author

Alexis Godinez

Master of Science in Business Analytics

University of the Pacific

Stockton, California