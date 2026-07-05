import streamlit as st

# -------------------------------------------------
# Page Configuration
# -------------------------------------------------

st.set_page_config(
    page_title="Vendor Invoice Intelligence System",
    page_icon="📦",
    layout="wide"
)

# -------------------------------------------------
# Sidebar
# -------------------------------------------------

st.sidebar.title("📦 Navigation")

page = st.sidebar.radio(
    "Go To",
    [
        "Home",
        "Freight Prediction",
        "Invoice Risk Detection",
        "About"
    ]
)

# -------------------------------------------------
# Home Page
# -------------------------------------------------

if page == "Home":

    st.title("📦 Vendor Invoice Intelligence System")

    st.markdown(
        """
        ### Intelligent Procurement Analytics using Machine Learning

        This application helps procurement teams by:

        - 🚚 Predicting Freight Cost
        - ⚠ Detecting High-Risk Vendor Invoices
        - 📉 Reducing Manual Invoice Verification
        - 🤖 Supporting Data-Driven Procurement Decisions
        """
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("📊 Machine Learning Models")

        st.success("Freight Cost Prediction")
        st.write("**Model:** Linear Regression")
        st.write("**R² Score:** 97%")

        st.success("Invoice Risk Detection")
        st.write("**Model:** Random Forest")
        st.write("**F1 Score:** 97.3%")

    with col2:

        st.subheader("🛠 Technologies Used")

        st.write("""
        - Python
        - SQLite
        - Pandas
        - Scikit-Learn
        - Streamlit
        - Joblib
        """)

    st.divider()

    st.subheader("📋 Workflow")

    st.markdown("""
    1. Extract data from SQLite Database
    2. Perform Feature Engineering
    3. Train Machine Learning Models
    4. Predict Freight Cost
    5. Detect High-Risk Invoices
    """)

# -------------------------------------------------
# Freight Prediction
# -------------------------------------------------

elif page == "Freight Prediction":

    from src.predict_freight import predict_freight

    st.title("🚚 Freight Cost Prediction")

    st.write("Enter invoice details below.")

    col1, col2 = st.columns(2)

    with col1:

        quantity = st.number_input(
            "Quantity",
            min_value=1,
            value=100
        )

        dollars = st.number_input(
            "Invoice Amount ($)",
            min_value=0.0,
            value=5000.0
        )

    with col2:

        days_to_invoice = st.number_input(
            "Days to Invoice",
            min_value=0,
            value=5
        )

        days_to_pay = st.number_input(
            "Days to Pay",
            min_value=0,
            value=30
        )

    st.divider()

    if st.button("Predict Freight Cost", use_container_width=True):

        prediction = predict_freight(
            quantity,
            dollars,
            days_to_invoice,
            days_to_pay,
        )

        st.metric(
            label="💰 Predicted Freight Cost",
            value=f"${prediction:.2f}"
        )

# -------------------------------------------------
# Risk Page
# -------------------------------------------------

elif page == "Invoice Risk Detection":

    from src.predict_risk import predict_risk

    st.title("⚠ Invoice Risk Detection")

    st.write("Enter invoice details below.")

    col1, col2 = st.columns(2)

    with col1:

        purchase_cost = st.number_input(
            "Purchase Cost ($)",
            min_value=0.0,
            value=10000.0,
            key="purchase"
        )

        invoice_cost = st.number_input(
            "Invoice Cost ($)",
            min_value=0.0,
            value=10000.0,
            key="invoice"
        )

    with col2:

        freight = st.number_input(
            "Freight Cost ($)",
            min_value=0.0,
            value=350.0,
            key="freight"
        )

        receiving_delay = st.number_input(
            "Receiving Delay (Days)",
            min_value=0,
            value=8,
            key="delay"
        )

    st.divider()

    if st.button("Predict Risk", use_container_width=True):

        prediction = predict_risk(
            purchase_cost,
            invoice_cost,
            freight,
            receiving_delay,
        )

        if prediction == "High Risk":

            st.metric(
                label="Invoice Status",
                value="🔴 HIGH RISK"
            )

            st.error("Manual verification is recommended before approval.")

        else:

            st.metric(
                label="Invoice Status",
                value="🟢 NORMAL"
            )

            st.success("Invoice appears to be normal.")

# -------------------------------------------------
# About
# -------------------------------------------------

else:

    st.title("ℹ About Project")

    st.markdown("""
    ## Vendor Invoice Intelligence System

    This project predicts freight costs and identifies potentially risky vendor invoices using Machine Learning.

    ### Dataset

    - SQLite Database
    - Vendor Invoice Records
    - Purchase Records
    - 5,543 Vendor Invoices

    ### Machine Learning Models

    #### Freight Prediction
    - Linear Regression

    #### Invoice Risk Detection
    - Random Forest Classifier

    ### Technologies

    - Python
    - Pandas
    - Scikit-Learn
    - SQLite
    - Streamlit
    - Joblib

    ### Developed By

    Deep Shirude
    """)

# -------------------------------------------------
# Footer
# -------------------------------------------------

st.divider()

st.caption(
    "Vendor Invoice Intelligence System | Built using Python, SQLite, Scikit-Learn & Streamlit"
)