import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
from geopy.geocoders import Nominatim
import os
import requests

from dotenv import load_dotenv

load_dotenv()
load_dotenv()

TERRASCOUT_API_KEY = os.getenv(
    "TERRASCOUT_API_KEY"
)


# ==========================================
# LOAD MODEL AND DATA
# ==========================================

model = joblib.load(
    "models/investment_analyzer_model.pkl"
)

df = pd.read_csv("data/train.csv")
geolocator = Nominatim(
    user_agent="real_estate_investment_analyzer"
)

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Real Estate Investment Analyzer",
    page_icon="🏠",
    layout="wide"
)

st.title("🏠 Real Estate Investment Analyzer")

st.markdown(
    """
    Compare property value, renovation potential,
    and investment returns using machine learning.
    """
)

metric1, metric2, metric3 = st.columns(3)

with metric1:
    st.metric(
        "Model R²",
        "0.897"
    )

with metric2:
    st.metric(
        "Properties Analyzed",
        "1,460"
    )

with metric3:
    st.metric(
        "ROI Engine",
        "Active"
    )

st.divider()
def lookup_property(address):

    url = (
        "https://api.terrascoutx.com/v1/suggest"
    )

    try:

        response = requests.get(
            url,
            headers={
                "X-Api-Key":
                TERRASCOUT_API_KEY
            },
            params={
                "q": address,
                "limit": 5
            },
            timeout=10
        )

        if response.status_code == 200:

            return response.json()

        return None

    except Exception:

        return None
# ==========================================
# ADDRESS LOOKUP
# ==========================================
st.header("Property Lookup")

address = st.text_input(
    "Property Address",
    placeholder="3601 Pacific Ave Stockton CA"
)

selected_property = None

if address:

    property_data_api = lookup_property(
        address
    )

    if (
        property_data_api
        and
        property_data_api["results"]
    ):

        properties = (
            property_data_api["results"]
        )

        selected_property = st.selectbox(
            "Select Property",
            properties,
            format_func=lambda p:
                f"{p['address']['street']}, "
                f"{p['address']['city']}, "
                f"{p['address']['state']}"
        )

    else:

        st.warning(
            "No property found."
        )
# ==========================================
# SMART PROPERTY DEFAULTS
# ==========================================

default_quality = int(df["OverallQual"].median())
default_condition = int(df["OverallCond"].median())
default_area = int(df["GrLivArea"].median())
default_lot = int(df["LotArea"].median())
default_year = int(df["YearBuilt"].median())
default_garage_cars = int(df["GarageCars"].median())
default_garage_area = int(df["GarageArea"].median())
default_bsmt = int(df["TotalBsmtSF"].median())
default_bathrooms = int(df["FullBath"].median())
default_bedrooms = 3

# ==========================================
# API PROPERTY OVERRIDES
# ==========================================

if selected_property:

    default_area = int(
        selected_property.get(
            "livingAreaSqft",
            default_area
        )
    )

    default_lot = int(
        selected_property.get(
            "lotSizeSqft",
            default_lot
        )
    )

    default_year = int(
        selected_property.get(
            "yearBuilt",
            default_year
        )
    )

    st.subheader(
        "Property Snapshot"
    )

    st.write(
        f"📍 Address: "
        f"{selected_property['address']['street']}"
    )

    st.write(
        f"🏠 Living Area: "
        f"{default_area:,} sq ft"
    )

    st.write(
        f"🌳 Lot Size: "
        f"{default_lot:,} sq ft"
    )

    st.write(
        f"📅 Year Built: "
        f"{default_year}"
    )

    st.write(
        f"🏫 School District: "
        f"{selected_property.get('schoolDistrict','Unknown')}"
    )

# ==========================================
# PROPERTY INFORMATION
# ==========================================

st.header("Property Information")
neighborhood = "NAmes"
col1, col2 = st.columns(2)

with col1:

    overall_qual = st.slider(
        "Property Quality",
        1,
        10,
        default_quality
    )

    overall_cond = st.slider(
        "Property Condition",
        1,
        10,
        default_condition
    )

    bedrooms = st.number_input(
        "Bedrooms",
        min_value=1,
        max_value=10,
        value=default_bedrooms
    )

    full_bath = st.number_input(
        "Bathrooms",
        min_value=1,
        max_value=10,
        value=default_bathrooms
    )

    gr_liv_area = st.number_input(
        "Living Area (sq ft)",
        min_value=500,
        max_value=10000,
        value=default_area
    )

with col2:

    lot_area = st.number_input(
        "Lot Area (sq ft)",
        min_value=1000,
        max_value=50000,
        value=default_lot
    )

    year_built = st.number_input(
        "Year Built",
        min_value=1900,
        max_value=2026,
        value=default_year
    )

    garage_cars = st.number_input(
        "Garage Spaces",
        min_value=0,
        max_value=6,
        value=default_garage_cars
    )

    garage_area = st.number_input(
        "Garage Area (sq ft)",
        min_value=0,
        max_value=1500,
        value=default_garage_area
    )

    total_bsmt_sf = st.number_input(
        "Basement Size (sq ft)",
        min_value=0,
        max_value=5000,
        value=default_bsmt
    )

# ==========================================
# ACQUISITION DETAILS
# ==========================================

st.header("Acquisition Details")

purchase_price = st.number_input(
    "Purchase Price ($)",
    min_value=10000,
    value=250000,
    step=5000
)

# ==========================================
# BUILD PROPERTY DATA
# ==========================================

property_data = pd.DataFrame({
    "Neighborhood": [neighborhood],
    "OverallQual": [overall_qual],
    "OverallCond": [overall_cond],
    "GrLivArea": [gr_liv_area],
    "LotArea": [lot_area],
    "YearBuilt": [year_built],
    "GarageCars": [garage_cars],
    "GarageArea": [garage_area],
    "TotalBsmtSF": [total_bsmt_sf],
    "FullBath": [full_bath]
})

current_value = model.predict(property_data)[0]

# ==========================================
# RENOVATION OPTIONS
# ==========================================

st.header("Renovation Strategy")

renovation_costs = {
    "None": 0,
    "Paint & Flooring": 12000,
    "Kitchen Remodel": 35000,
    "Bathroom Remodel": 18000,
    "Kitchen + Bathroom": 55000,
    "Moderate Remodel": 65000,
    "Full Remodel": 100000,
    "Luxury Remodel": 175000
}

quality_increase = {
    "None": 0,
    "Paint & Flooring": 1,
    "Kitchen Remodel": 2,
    "Bathroom Remodel": 1,
    "Kitchen + Bathroom": 3,
    "Moderate Remodel": 3,
    "Full Remodel": 4,
    "Luxury Remodel": 5
}

strategy = st.selectbox(
    "Renovation Package",
    list(renovation_costs.keys())
)

renovation_cost = renovation_costs[strategy]

new_quality = min(
    overall_qual +
    quality_increase[strategy],
    10
)

# ==========================================
# RENOVATED PROPERTY
# ==========================================

renovated_property = property_data.copy()

renovated_property["OverallQual"] = new_quality

renovated_value = model.predict(
    renovated_property
)[0]

# ==========================================
# INVESTMENT ANALYSIS
# ==========================================

value_gain = (
    renovated_value -
    current_value
)

total_investment = (
    purchase_price +
    renovation_cost
)

expected_profit = (
    renovated_value -
    total_investment
)

true_roi = (
    (expected_profit / total_investment) * 100
    if total_investment > 0
    else 0
)

# ==========================================
# CONFIDENCE RANGE
# ==========================================

RMSE = 28068

low_estimate = (
    renovated_value -
    RMSE
)

high_estimate = (
    renovated_value +
    RMSE
)

# ==========================================
# RESULTS
# ==========================================

st.header("Investment Analysis")

c1, c2, c3, c4, c5 = st.columns(5)

with c1:
    st.metric(
        "Current Value",
        f"${current_value:,.0f}"
    )

with c2:
    st.metric(
        "After Repair Value",
        f"${renovated_value:,.0f}"
    )

with c3:
    st.metric(
        "Total Investment",
        f"${total_investment:,.0f}"
    )

with c4:
    st.metric(
        "Expected Profit",
        f"${expected_profit:,.0f}"
    )

with c5:
    st.metric(
        "ROI",
        f"{true_roi:.1f}%"
    )

# ==========================================
# CONFIDENCE RANGE
# ==========================================

st.info(
    f"""
Expected Market Value

${renovated_value:,.0f}

Likely Range

${low_estimate:,.0f}
to
${high_estimate:,.0f}
"""
)

# ==========================================
# INVESTMENT SCORE
# ==========================================

if true_roi >= 40:
    score = 10
elif true_roi >= 30:
    score = 8
elif true_roi >= 20:
    score = 6
elif true_roi >= 10:
    score = 4
else:
    score = 2

st.metric(
    "Investment Score",
    f"{score}/10"
)

# ==========================================
# RECOMMENDATION
# ==========================================

st.header("Recommendation")

if true_roi >= 25:

    recommendation = "BUY"

    st.success(
        "✅ BUY - Strong Investment Opportunity"
    )

elif true_roi >= 10:

    recommendation = "REVIEW"

    st.warning(
        "⚠️ REVIEW - Additional Due Diligence Recommended"
    )

else:

    recommendation = "PASS"

    st.error(
        "❌ PASS - Limited Return Potential"
    )

# ==========================================
# ROI SCENARIOS
# ==========================================

scenario_data = []

for quality in range(
    overall_qual,
    11
):

    scenario = property_data.copy()

    scenario["OverallQual"] = quality

    predicted = model.predict(
        scenario
    )[0]

    gain = predicted - current_value

    cost = (
        (quality - overall_qual)
        * 15000
    )

    profit = gain - cost

    roi = (
        (profit / cost) * 100
        if cost > 0
        else 0
    )

    scenario_data.append({
        "Quality": quality,
        "Estimated Value": round(predicted),
        "Profit": round(profit),
        "ROI %": round(roi, 1)
    })

scenario_df = pd.DataFrame(
    scenario_data
)

st.subheader(
    "ROI by Quality Level"
)

st.dataframe(
    scenario_df,
    width="stretch"
)

# ==========================================
# ROI CHART
# ==========================================

fig, ax = plt.subplots()

ax.plot(
    scenario_df["Quality"],
    scenario_df["ROI %"],
    marker="o"
)

ax.axhline(
    y=20,
    color="green",
    linestyle="--",
    label="Target ROI"
)

ax.set_title(
    "ROI by Renovation Level"
)

ax.set_xlabel(
    "Quality Rating"
)

ax.set_ylabel(
    "ROI (%)"
)

ax.legend()

st.pyplot(fig)

# ==========================================
# BEST SCENARIO
# ==========================================

best = scenario_df.loc[
    scenario_df["ROI %"].idxmax()
]

st.success(
    f"""
Best Scenario

Quality Rating: {best['Quality']}

ROI: {best['ROI %']}%

Expected Profit: ${best['Profit']:,.0f}
"""
)

# ==========================================
# INVESTOR REPORT
# ==========================================

summary = f"""
REAL ESTATE INVESTMENT ANALYSIS

Neighborhood: {neighborhood}

Purchase Price: ${purchase_price:,.0f}

Current Value: ${current_value:,.0f}

After Repair Value: ${renovated_value:,.0f}

Renovation Cost: ${renovation_cost:,.0f}

Total Investment: ${total_investment:,.0f}

Expected Profit: ${expected_profit:,.0f}

ROI: {true_roi:.1f}%

Investment Score: {score}/10

Recommendation: {recommendation}
"""

st.download_button(
    "📥 Download Investment Report",
    summary,
    file_name="investment_report.txt",
    mime="text/plain"
)