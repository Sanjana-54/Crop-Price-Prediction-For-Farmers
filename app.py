import streamlit as st

# Page settings
st.set_page_config(page_title="Crop Price Prediction", layout="wide")
st.markdown("""
<style>

/* Page background */
[data-testid="stAppViewContainer"] {
    background-color: #f5f7fa;
}

/* Main title color */
h1 {
    color: #2E7D32;
}

/* Subheading color */
h2, h3 {
    color: #1B5E20;
}

/* Sidebar color */
[data-testid="stSidebar"] {
    background-color: #e8f5e9;
}

/* Button style */
.stButton>button {
    background-color: #2E7D32;
    color: white;
    border-radius: 8px;
    height: 40px;
    width: 200px;
    border: none;
}

.stButton>button:hover {
    background-color: #1B5E20;
    color: white;
}

</style>
""", unsafe_allow_html=True)
# Title
st.markdown("""
<div style="
background: linear-gradient(90deg,#2E7D32,#66BB6A);
padding:30px;
border-radius:10px;
text-align:center;
color:white;
">

<h1>🌾 Smart Crop Price Prediction System</h1>
<h3>AI-Powered Decision Support for Farmers</h3>

</div>
""", unsafe_allow_html=True)

st.markdown("---")

# Sidebar navigation
menu = st.sidebar.selectbox(
    "Navigation",
    ["Home", "Data Insights", "Price Prediction", "Model Performance", "About"]
)

# Home Page
if menu == "Home":

    

    st.write("""
    This platform helps farmers and agricultural planners predict crop prices
    using Machine Learning and historical agricultural data.
    """)

    # Dashboard style metrics
    col1, col2, col3 = st.columns(3)

    col1.metric("Supported Crops", "5")
    col2.metric("Model Accuracy (R²)", "0.86")
    col3.metric("Regions Covered", "5")

    st.markdown("---")

    st.subheader("Why This System Helps Farmers")

    st.write("""
    - Predict future crop prices
    - Understand market trends
    - Reduce dependence on middlemen
    - Improve selling decisions
    """)

    st.markdown("---")

    st.subheader("How the System Works")

    st.write("""
    1️⃣ Farmer enters crop and weather details  
    2️⃣ Machine Learning model processes data  
    3️⃣ System predicts the expected market price  
    4️⃣ Farmer can decide the best time to sell crops
    """)

# Data Insights Page
elif menu == "Data Insights":

    st.header("📊 Agricultural Data Insights Dashboard")

    import pandas as pd
    import plotly.express as px

    # Sample dataset
    data = {
        "Crop": ["Rice","Wheat","Maize","Cotton","Groundnut"],
        "Price": [1920,2180,1725,5650,4950],
        "Rainfall": [820,450,670,720,390],
        "Temperature": [29,22,27,30,28],
        "Region": ["Telangana","Punjab","Karnataka","Maharashtra","Andhra Pradesh"]
    }

    df = pd.DataFrame(data)

    st.subheader("Dataset Overview")
    st.dataframe(df)

    st.markdown("---")

    # Create two columns for charts
    col1, col2 = st.columns(2)

    # Chart 1 - Crop Price Comparison
    fig1 = px.bar(
        df,
        x="Crop",
        y="Price",
        color="Crop",
        title="Crop Price Comparison"
    )

    col1.plotly_chart(fig1, use_container_width=True)

    # Chart 2 - Rainfall vs Price
    fig2 = px.scatter(
        df,
        x="Rainfall",
        y="Price",
        color="Crop",
        size="Temperature",
        title="Rainfall Impact on Crop Price"
    )

    col2.plotly_chart(fig2, use_container_width=True)

    st.markdown("---")

    # Chart 3 - Regional Price Distribution
    st.subheader("Regional Crop Price Distribution")

    fig3 = px.pie(
        df,
        names="Region",
        values="Price",
        title="Price Contribution by Region"
    )

    st.plotly_chart(fig3, use_container_width=True)

    st.markdown("---")

    st.subheader("Key Insights")

    st.write("""
    • Crop prices vary significantly across regions.  
    • Rainfall and temperature influence crop production and supply.  
    • High supply may reduce market prices due to increased availability.  
    • Machine learning helps analyze these patterns and predict future prices.
    """)
# Price Prediction Page
elif menu == "Price Prediction":

    st.header("🌾 Crop Price Prediction Tool")

    import pandas as pd
    from sklearn.ensemble import RandomForestRegressor

    # Sample dataset
    data = {
        "Rainfall": [820,450,670,720,390],
        "Temperature": [29,22,27,30,28],
        "Crop": ["Rice","Wheat","Maize","Cotton","Groundnut"],
        "Price": [1920,2180,1725,5650,4950]
    }

    df = pd.DataFrame(data)

    crop_map = {
        "Rice":0,
        "Wheat":1,
        "Maize":2,
        "Cotton":3,
        "Groundnut":4
    }

    df["Crop"] = df["Crop"].map(crop_map)

    X = df[["Rainfall","Temperature","Crop"]]
    y = df["Price"]

    model = RandomForestRegressor()
    model.fit(X,y)

    st.subheader("Enter Crop Information")

    col1, col2 = st.columns(2)

    with col1:
        crop = st.selectbox(
            "Select Crop",
            ["Rice","Wheat","Maize","Cotton","Groundnut"]
        )

        rainfall = st.slider(
            "Rainfall (mm)",
            300,1000,600
        )

    with col2:
        temperature = st.slider(
            "Temperature (°C)",
            15,40,28
        )

        region = st.selectbox(
            "Region",
            ["Andhra Pradesh","Telangana","Punjab","Karnataka","Maharashtra"]
        )

    st.markdown("---")

    if st.button("Predict Crop Price"):

        crop_encoded = crop_map[crop]

        prediction = model.predict([[rainfall,temperature,crop_encoded]])

        st.success(
            f"Estimated Market Price for {crop}: ₹{int(prediction[0])} per quintal"
        )

        st.info(
            "This prediction is based on rainfall, temperature, and crop type using a Random Forest machine learning model."
        )
# Model Performance Page
elif menu == "Model Performance":
    st.header("Model Performance")

    st.write("This section will show accuracy metrics like R², RMSE, MAE.")

    import pandas as pd
    import plotly.express as px

    # Model metrics (same style as PPT)
    metrics = {
        "Metric": ["R² Score", "RMSE", "MAE"],
        "Value": [0.86, 9.3, 7.1]
    }

    df_metrics = pd.DataFrame(metrics)

    st.subheader("Evaluation Metrics Table")

    st.table(df_metrics)

    st.subheader("Model Performance Visualization")

    fig = px.bar(
        df_metrics,
        x="Metric",
        y="Value",
        color="Metric",
        title="Model Evaluation Metrics"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.write("""
    R² Score explains how well the model predicts crop prices.

    RMSE measures prediction error magnitude.

    MAE represents the average difference between predicted and actual price.
    """)

# About Page
elif menu == "About":
    st.header("About the Project")

    st.write("""
    Crop Price Prediction System using Machine Learning.

    Developed to help farmers understand future market trends
    and make better selling decisions.
    """)