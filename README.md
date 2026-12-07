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
Property valuation
Renovation scenario modeling
After Repair Value estimation
ROI calculation
Profit estimation
Investment scoring
Investment recommendation engine
Downloadable investment reports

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

## Installation and Setup
Follow the steps below to set up and run the Real Estate Investment Analyzer on your local machine.

### Prerequisites
Before beginning, ensure the following software is installed:
- Python 3.11 or newer
- Git
- Visual Studio Code 
- A terminal application:
  - PowerShell (Windows)
  - Terminal (macOS)
  - Bash (Linux)

### Clone the Repository
Download the repository to your local machine:
git clone https://github.com/alexisgodinez888-crypto/RealEstateInvestmentAnalyzer.git

### Navigate to the Project Directory
cd RealEstateInvestmentAnalyzer

### Create a Virtual Environment
Create an isolated Python environment for the project:
python -m venv .venv

### Activate the Virtual Environment
#### Windows (PowerShell)
.\.venv\Scripts\Activate.ps1

If PowerShell blocks script execution, run:
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned

Then activate again:
.\.venv\Scripts\Activate.ps1

#### macOS
source .venv/bin/activate

#### Linux
source .venv/bin/activate

A successful activation will display:
(.venv)
at the beginning of the terminal prompt.

### Install Dependencies
Install all required Python packages:
pip install -r requirements.txt

This will install all libraries required for:
- Data analysis
- Machine learning
- Visualization
- Model deployment with Streamlit

### Verify Project Structure
Your project directory should contain:
data/
models/
outputs/
app.py
app_model.py
property_value_model.py
exploratory_analysis.py
predict_test_data.py
README.md
requirements.txt
.gitignore

The application also requires the trained model:
models/investment_analyzer_model.pkl

## Running the Application

Launch the Streamlit application:
streamlit run app.py

If Streamlit is not recognized, use:
python -m streamlit run app.py

After launching, Streamlit will display a URL similar to:
http://localhost:8501
The application should automatically open in your browser.

If it does not open automatically, copy the URL from the terminal and paste it into your browser.

## Using the Application

The application allows users to:

1. Enter property characteristics:
   - Neighborhood
   - Property Quality
   - Property Condition
   - Living Area
   - Lot Size
   - Year Built
   - Garage Size
   - Basement Size
   - Number of Bathrooms

2. Enter a proposed purchase price.

3. Select a renovation strategy.

4. Review machine learning predictions including:
   - Current Property Value
   - After Repair Value (ARV)
   - Total Investment
   - Expected Profit
   - Return on Investment (ROI)
   - Investment Score
   - Buy / Review / Pass Recommendation

5. Download a summary investment report.

## Reproducing the Models

To retrain the Streamlit deployment model:
python app_model.py

To retrain the full Random Forest model:
python property_value_model.py

To score unseen properties:
python predict_test_data.py

Generated predictions and visualizations will be saved in the `outputs` directory.

## Troubleshooting

### Streamlit Not Found

Run:
python -m streamlit run app.py

### Virtual Environment Issues

Verify the environment is active by checking for:
(.venv)
at the beginning of the terminal prompt.

### Missing Dependencies

Reinstall project packages:
pip install -r requirements.txt

### Missing Model File

Verify the following file exists:
models/investment_analyzer_model.pkl

If it is missing, regenerate it by running:
python app_model.py

This will generate a new trained model and save it in the models folder.

### ENV and API key
https://terrascoutx.com/developers/
Go onto this website and register for a API key to paste in the file called ENV

After that, Address and information can be used more accurately 
