import streamlit as st

st.set_page_config(page_title="Humanitarian Project Budget Estimator", layout="centered")

st.title("Humanitarian Project Budget Estimator")

st.write(
    "This simple tool provides a rough estimate of project costs based on "
    "country, sector, and number of beneficiaries."
)

# Dummy cost data per beneficiary in USD
COST_MATRIX = {
    "Chad": {
        "WASH": 35,
        "Food": 55,
        "Shelter": 90,
    },
    "Sudan": {
        "WASH": 30,
        "Food": 60,
        "Shelter": 85,
    },
    "Yemen": {
        "WASH": 40,
        "Food": 70,
        "Shelter": 100,
    },
}

with st.form("budget_estimator_form"):
    st.subheader("Input parameters")

    num_beneficiaries = st.number_input(
        "Number of beneficiaries",
        min_value=0,
        value=100,
        step=10,
        help="Enter the total number of people targeted by the project.",
    )

    country = st.selectbox(
        "Country",
        options=list(COST_MATRIX.keys()),
        index=0,
        help="Select the country of implementation.",
    )

    sector = st.selectbox(
        "Sector",
        options=["WASH", "Food", "Shelter"],
        index=0,
        help="Select the main project sector.",
    )

    include_management = st.checkbox(
        "Include 10 percent management and support costs",
        value=True,
    )

    submitted = st.form_submit_button("Calculate estimated budget")

if submitted:
    if num_beneficiaries <= 0:
        st.error("Number of beneficiaries must be greater than zero for a valid estimate.")
    else:
        cost_per_beneficiary = COST_MATRIX[country][sector]
        base_total_cost = num_beneficiaries * cost_per_beneficiary

        management_rate = 0.10 if include_management else 0.0
        management_cost = base_total_cost * management_rate
        grand_total = base_total_cost + management_cost

        st.subheader("Estimated budget")

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Country", country)
            st.metric("Sector", sector)
        with col2:
            st.metric("Beneficiaries", f"{int(num_beneficiaries):,}")
            st.metric("Cost per beneficiary (USD)", f"{cost_per_beneficiary:,.2f}")

        st.write("---")

        st.write("### Cost breakdown (USD)")
        st.write(f"- Base program cost: **{base_total_cost:,.2f}**")
        if include_management:
            st.write(f"- Management and support costs (10 percent): **{management_cost:,.2f}**")
        else:
            st.write("- Management and support costs: **Not included**")

        st.write("### Total estimated budget (USD)")
        st.success(f"**{grand_total:,.2f}**")

        st.caption(
            "Disclaimer: These figures are based on dummy unit costs and are for illustration only. "
            "They do not replace detailed budgeting with real market data."
        )
