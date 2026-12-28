import streamlit as st

st.set_page_config(page_title="SIP Calculator", page_icon="📈")
st.title("📈 SIP Calculator")

monthly = st.number_input("Monthly investment amount", min_value=0.0, value=5000.0, step=500.0)
annual_rate = st.number_input("Expected annual return (%)", min_value=0.0, value=12.0, step=0.5)
years = st.number_input("Investment period (years)", min_value=0.5, value=10.0, step=0.5)
inflation = st.number_input("Expected yearly inflation (%)", min_value=0.0, value=5.0, step=0.5)
status = st.radio("Are you a filer?", ["Yes", "No"], horizontal=True)

if st.button("Calculate", type="primary"):
    tax_rate = 0.15 if status == "Yes" else 0.30

    i = annual_rate / 12 / 100
    n = years * 12

    if i == 0:
        future_value = monthly * n
    else:
        future_value = monthly * (((1 + i) ** n - 1) / i) * (1 + i)

    invested = monthly * n
    profit = future_value - invested
    tax = profit * tax_rate
    after_tax_value = future_value - tax
    real_value = after_tax_value / ((1 + inflation / 100) ** years)

    st.subheader("SIP Calculation Result")
    col1, col2 = st.columns(2)
    col1.metric("Total invested", f"{invested:,.2f}")
    col2.metric("Estimated returns", f"{profit:,.2f}")
    st.metric("Future value", f"{future_value:,.2f}")

    st.divider()
    col3, col4 = st.columns(2)
    col3.metric("Tax", f"{tax:,.2f}")
    col4.metric("Value after tax", f"{after_tax_value:,.2f}")

    st.divider()
    st.metric("Inflation adjusted value", f"{real_value:,.2f}")