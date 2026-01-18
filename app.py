import streamlit as st
import numpy as np
import pandas as pd

st.set_page_config(page_title="NPV & IRR Tool", layout="centered")

st.title("📊 NPV & IRR Automation Tool")
st.subheader("Capital Budgeting Decision Support System")

st.markdown("---")

# User Inputs
initial_investment = st.number_input(
    "Initial Investment (₹)",
    min_value=0.0,
    step=1000.0
)

discount_rate = st.number_input(
    "Discount Rate (%)",
    min_value=0.0,
    step=0.5
) / 100

years = st.number_input(
    "Project Life (Years)",
    min_value=1,
    max_value=20,
    step=1
)

st.markdown("### Enter Annual Cash Flows")

cash_flows = []
for i in range(1, years + 1):
    cf = st.number_input(
        f"Cash Flow Year {i} (₹)",
        step=1000.0
    )
    cash_flows.append(cf)

# Calculation Button
if st.button("Calculate NPV & IRR"):
    cash_flow_series = [-initial_investment] + cash_flows

    # NPV Calculation
    npv = np.npv(discount_rate, cash_flow_series)

    # IRR Calculation
    irr = np.irr(cash_flow_series) * 100

    st.markdown("---")

    col1, col2 = st.columns(2)
    col1.metric("Net Present Value (NPV)", f"₹ {npv:,.2f}")
    col2.metric("Internal Rate of Return (IRR)", f"{irr:.2f} %")

    # Decision Rules
    st.markdown("### 📌 Investment Decision")
    if npv > 0 and irr > (discount_rate * 100):
        st.success("✅ ACCEPT THE PROJECT")
    else:
        st.error("❌ REJECT THE PROJECT")

    # Cash Flow Table
    df = pd.DataFrame({
        "Year": ["Initial"] + [f"Year {i}" for i in range(1, years + 1)],
        "Cash Flow (₹)": cash_flow_series
    })

    st.markdown("### Cash Flow Statement")
    st.table(df)
