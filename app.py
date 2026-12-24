
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="IIIT Hyderabad Programme Intelligence",
    layout="wide"
)

# Sidebar navigation
st.sidebar.title("Programme Intelligence")

page = st.sidebar.radio(
    "Select Section",
    [
        "Market Opportunity",
        "Target Audience",
        "Competitor Analysis",
        "Proposed Programme",
        "Revenue Simulation"
    ]
)

st.title("IIIT Hyderabad")
st.subheader("AI Governance Programme Opportunity")

# PAGE 1
if page == "Market Opportunity":

    st.write(
        "Market research and programme discovery "
        "for working professionals"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Enterprises scaling AI", "86%")
    col2.metric("Comprehensive AI governance", "34%")
    col3.metric("Enterprises surveyed", "230")

    df = pd.DataFrame({
        "Metric": [
            "Enterprises scaling AI",
            "Advanced AI tools",
            "AI pilots reaching production",
            "Comprehensive AI governance",
            "Advanced AI maturity"
        ],
        "Percentage": [86, 46, 40, 34, 13]
    })

    fig = px.bar(
        df,
        x="Percentage",
        y="Metric",
        orientation="h",
        text="Percentage",
        title="Enterprise AI Adoption and Governance"
    )

    fig.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(fig, use_container_width=True)

    st.header("Strategic Opportunity")

    st.info(
        "The gap between AI adoption and governance "
        "creates an opportunity for specialised "
        "professional education."
    )

# PAGE 2
elif page == "Target Audience":

    st.header("Target Audience")

    st.write(
        "Mid-career professionals with 3–10 years "
        "of experience."
    )

    st.subheader("Who should enrol?")

    st.write("""
    - AI and Data Managers
    - Product Managers
    - Risk and Compliance Managers
    - Cybersecurity Professionals
    - Technology Consultants
    - Digital Transformation Leaders
    """)

    st.subheader("Target Industries")

    st.write("""
    - IT and ITES
    - BFSI
    - Global Capability Centres
    - Healthcare
    - Consulting
    """)

# PAGE 3
elif page == "Competitor Analysis":

    st.header("Competitor Benchmarking")

    competitors = pd.DataFrame({
        "Provider": [
            "DSCI",
            "IIM Bangalore",
            "CII – NUS ISS",
            "Proposed IIIT Hyderabad"
        ],
        "Programme": [
            "AI Governance Professional",
            "Corporate Governance in the Age of AI",
            "AI Governance Leadership",
            "AI Governance, Risk & Implementation"
        ],
        "Duration": [
            "2 Days",
            "3 Days",
            "Executive Programme",
            "6 Months"
        ],
        "Positioning": [
            "Certification",
            "Executive Education",
            "Leadership Development",
            "Applied Enterprise Governance"
        ]
    })

    st.dataframe(
        competitors,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Preliminary competitor mapping. "
        "Verify current programme details before submission."
    )

    st.divider()

    st.subheader("Competitive Positioning")

    st.markdown("""
    **Existing market offerings**

    - Short-duration certifications
    - Executive leadership workshops
    - Governance awareness programmes

    **Proposed differentiation**

    - Six-month structured learning journey
    - Technical and business perspectives
    - Enterprise risk assessment
    - Generative AI and Agentic AI governance
    - Hands-on implementation project
    """)

    st.info(
        "IIIT Hyderabad can explore positioning itself "
        "between short executive workshops and "
        "deep technical AI programmes."
    )

    st.subheader("Why IIIT Hyderabad?")

    st.write("""
    The proposed programme can leverage the institute's
    technology-oriented academic ecosystem to combine
    AI fundamentals, governance frameworks and
    enterprise implementation.
    """)

# PAGE 4
elif page == "Proposed Programme":

    st.header("Executive Programme in AI Governance")

    col1, col2, col3 = st.columns(3)

    col1.metric("Duration", "6 Months")
    col2.metric("Mode", "Online")
    col3.metric("Format", "Live Sessions")

    st.subheader("Proposed Curriculum")

    st.write("""
    1. Enterprise AI Fundamentals
    2. Responsible AI and Ethics
    3. AI Governance Frameworks
    4. AI Risk Management
    5. AI Security and Privacy
    6. AI Regulations and Compliance
    7. Generative AI and Agentic AI Governance
    8. Enterprise Capstone Project
    """)

    st.success(
        "Positioning: From AI awareness to "
        "enterprise governance implementation."
    )

# PAGE 5
elif page == "Revenue Simulation":

    st.header("Programme Revenue Simulation")

    fee = st.slider(
        "Programme Fee (₹)",
        50000, 150000, 90000, 5000
    )

    participants = st.slider(
        "Participants per Cohort",
        10, 100, 40
    )

    cohorts = st.slider(
        "Number of Cohorts per Year",
        1, 6, 2
    )

    revenue = fee * participants * cohorts

    st.metric(
        "Potential Annual Gross Revenue",
        f"₹{revenue:,.0f}"
    )

    st.caption(
        "Illustrative scenario only, not a forecast. "
        "Excludes costs, taxes and scholarships."
    )
