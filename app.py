import streamlit as st
import pandas as pd
import plotly.express as px
import math

st.set_page_config(page_title="IIIT Hyderabad Programme Intelligence", layout="wide")
# Sidebar navigation tabs

pages = [
    "Overview",
    "Market Opportunity",
    "Target Audience",
    "Competitor Analysis",
    "Proposed Programme",
    "Learning Modules",
    "Revenue Simulation",
    "Launch Roadmap",
    "Sources & Assumptions"
]

if "page" not in st.session_state:
    st.session_state.page = "Overview"

with st.sidebar:

    st.title("Programme Intelligence")

    st.caption("IIIT Hyderabad | Programme Research")

    st.divider()

    for item in pages:

        if st.button(
            item,
            key=item,
            use_container_width=True,
            type=(
                "primary"
                if st.session_state.page == item
                else "secondary"
            )
        ):
            st.session_state.page = item

    st.divider()

    st.caption("AI Governance, Risk & Responsible AI")

page = st.session_state.page

modules = {
    "Month 1 — Enterprise AI Fundamentals": (["Machine learning", "Generative AI and LLMs", "AI agents", "Enterprise AI lifecycle", "AI failure modes"], "Create an enterprise AI inventory", "Map the lifecycle of an AI chatbot"),
    "Month 2 — Regulations and Standards": (["RBI responsible AI guidance", "DPDP Act and Rules", "EU AI Act", "NIST AI RMF", "ISO/IEC 42001 and 23894"], "Map applicable requirements", "Compare requirements for a bank chatbot"),
    "Month 3 — Responsible AI and Governance": (["Fairness and bias", "Explainability", "Human oversight", "Accountability", "AI policy and ownership"], "Draft an AI policy and ownership chart", "Assign responsibility for an incorrect AI decision"),
    "Month 4 — AI Risk Management": (["Risk identification", "Risk tiers", "Impact assessment", "Vendor risk", "Control design and audit"], "Build a risk register", "Assess an AI credit screening use case"),
    "Month 5 — Technical Governance Lab": (["AI red-teaming", "Prompt injection", "LLM evaluation", "Hallucination testing", "Guardrails", "Incident response"], "Produce a control-testing report", "Evaluate a simulated banking chatbot using synthetic data"),
    "Month 6 — Enterprise Capstone": (["Use-case selection", "AI inventory", "Risk and control matrix", "Testing evidence", "Implementation roadmap"], "Present an enterprise governance pack", "Develop a governance plan for a chatbot or fraud model")
}
sources = {
    "PwC AI Readiness and Maturity Index": "https://www.pwc.in/assets/pdfs/india-ai-readiness-and-maturity-index-2026.pdf",
    "Dataquest reporting": "https://www.dqindia.com/news/86-of-indian-firms-are-scaling-ai-but-only-13-lead-on-maturity-pwc-12939945",
    "RBI guidance": "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13782",
    "DPDP Rules": "https://egazette.gov.in/WriteReadData/2025/267650.pdf",
    "Nasscom–Zinnov GCC report": "https://www.prnewswire.com/in/news-releases/india-s-gccs-are-increasingly-leading-the-ai-mandate-for-global-enterprises-driving-global-value-creation-nasscom--zinnov-report-302817463.html",
    "Hyderabad GCCs": "https://www.peoplematters.in/amp/article/business/hyderabad-houses-515-global-capability-centres-to-add-50-70-in-next-1-year-ficci-anarock-report-52066",
    "IIM Sirmaur": "https://www.eduxll.com/programmes/certificate-programme-in-ai-governance",
    "IIM Bangalore": "https://eep.iimb.ac.in/course/corporate-governance-in-the-age-of-ai-challenges-risks-and-opportunities/",
    "IIT Kharagpur": "https://online.iitkgp.ac.in/executive-program-technology-and-ai-leadership",
    "DSCI": "https://www.dsci.in/content/dsci-certified-ai-governance-professional-dcagp",
    "IAPP": "https://store.iapp.org/ai-governance-professional-aigp-online-training/"
}

if page == "Overview":
    st.header("Certificate Programme in AI Governance, Risk and Responsible AI")
    st.write("A six-month programme for working professionals who need to govern AI in practice, not just write policy.")
    a,b,c=st.columns(3)
    a.metric("Proposed fee", "₹1,25,000", "Before GST")
    b.metric("Pilot batch", "30–40 learners")
    c.metric("Proposed launch", "July 2027")
    st.subheader("Why now?")
    st.write(""""
    As enterprises integrate AI into critical business processes,
    they face growing challenges around accountability, privacy,
    model reliability, regulatory compliance and security.
    This programme is designed to equip professionals with the
    practical capabilities required to evaluate, govern and
    manage AI systems responsibly.""")
    st.subheader("What will participants gain?")
    st.markdown("""
    - Develop enterprise AI governance frameworks
    - Identify and assess AI-related risks
    - Evaluate AI systems for bias, privacy and reliability
    - Implement responsible AI controls
    - Conduct AI risk assessments and red-teaming exercises
    - Build an actionable organisational AI governance roadmap
    """)
    st.subheader("Why IIIT Hyderabad?")
    st.write("""IIIT Hyderabad is well positioned to explore a technically
    grounded programme in AI Governance, Risk and Responsible AI,
    given its research capabilities across artificial intelligence,
    machine learning, cybersecurity and trustworthy AI.
    The institute's existing academic and research ecosystem
    provides an opportunity to bridge the gap between regulatory
    frameworks and the practical implementation of responsible
    AI within enterprises.""")
    st.markdown("""
    - AI Research: Established capabilities through the Kohli
      Center on Intelligent Systems.
    - Responsible AI: Existing academic engagement in fairness,
      explainability, privacy and AI governance.
    - Cybersecurity:Research capabilities in system security,
      secure computation and technology risk.
    - Industry Orientation: Opportunities to translate academic
      research into enterprise-relevant applications.
    
    - Differentiated Positioning: Potential to combine technical
      AI evaluation, governance frameworks and practical
      enterprise implementation.""")
elif page == "Market Opportunity":
    st.header("Market Opportunity")
    st.caption("PwC survey of 230 Indian enterprises, May–June 2026.")
    a,b,c=st.columns(3)
    a.metric("Scaling AI", "86%")
    b.metric("Comprehensive governance", "34%")
    c.metric("Enterprises surveyed", "230")
    df=pd.DataFrame({"Metric":["Scaling AI","Advanced AI tools","Over half of pilots reaching production","Comprehensive governance","AI agents in production","Advanced AI maturity"],"Percentage":[86,46,40,34,23,13]})
    fig=px.bar(df,x="Percentage",y="Metric",orientation="h",text="Percentage")
    fig.update_layout(yaxis={"categoryorder":"total ascending"},xaxis_range=[0,100])
    st.plotly_chart(fig,use_container_width=True)
    st.write("Comprehensive governance: 67% of GCCs versus 19% of domestic enterprises in the survey.")
    st.write("RBI's voluntary guidance and the phased DPDP Rules create reasons for organisations to build governance capability.")

elif page == "Target Audience":
    st.header("Target Audience")
    st.write("Mid-career professionals with roughly 5–15 years of experience. No coding required.")
    st.dataframe(pd.DataFrame([["AI, product and technology managers","Launching AI with controls","AI inventory"],["Risk, compliance and audit managers","Assessing risks and controls","Risk register"],["Data, security and transformation leads","Privacy and human oversight","Control matrix"]],columns=["Learner","Problem","Workplace output"]),hide_index=True,use_container_width=True)
    st.subheader("Priority sectors")
    st.write("Banks and insurers, GCCs, technology and consulting.")
    st.subheader("Who pays?")
    st.write("Prioritise employer-sponsored seats through L&D, risk, security and AI leaders; also accept self-paid learners.")

elif page == "Competitor Analysis":

    st.header("Competitor Benchmarking")

    df = pd.DataFrame([
        [
            "IIM Mumbai",
            "Strategic AI Leadership",
            "6 months",
            "₹2,60,000 + GST",
            "Strategy"
        ],
        [
            "IIT Kharagpur",
            "Technology and AI Leadership",
            "7 months",
            "About ₹2,00,000",
            "Leadership"
        ],
        [
            "IIM Sirmaur / eduXLL",
            "AI Governance",
            "6 months",
            "About ₹1,15,000",
            "Policy and Governance"
        ],
        [
            "IIM Bangalore",
            "Corporate Governance in the Age of AI",
            "3 days",
            "₹90,000 + GST",
            "Boards and Directors"
        ],
        [
            "DSCI",
            "Certified AI Governance Professional",
            "2 days",
            "₹42,000–₹50,000 + GST",
            "Certification"
        ],
        [
            "IAPP",
            "AI Governance Professional",
            "About 13 hours",
            "$995–$1,195",
            "Global Certification"
        ],
        [
            "Proposed IIIT Hyderabad",
            "AI Governance, Risk & Responsible AI",
            "6 months",
            "₹1,25,000 + GST",
            "Applied Enterprise Governance"
        ]
    ], columns=[
        "Provider",
        "Programme",
        "Duration",
        "Indicative Fee",
        "Positioning"
    ])

    st.dataframe(
        df,
        hide_index=True,
        use_container_width=True
    )

    st.divider()

    st.subheader("Competitor Pricing Comparison")

    pricing = pd.DataFrame({
        "Provider": [
            "IIM Mumbai",
            "IIT Kharagpur",
            "Proposed IIIT Hyderabad",
            "IIM Sirmaur",
            "IIM Bangalore",
            "DSCI"
        ],
        "Fee": [
            260000,
            200000,
            125000,
            115000,
            90000,
            50000
        ],
        "Category": [
            "Competitor",
            "Competitor",
            "Proposed Programme",
            "Competitor",
            "Competitor",
            "Competitor"
        ]
    })

    pricing["Display Fee"] = pricing["Fee"].apply(
        lambda x: f"₹{x:,.0f}"
    )

    fig = px.bar(
        pricing,
        x="Fee",
        y="Provider",
        orientation="h",
        color="Category",
        text="Display Fee",
        color_discrete_map={
            "Competitor": "#A5B1C2",
            "Proposed Programme": "#397FBA"
        },
        title="Executive Programme Fee Comparison"
    )

    fig.update_layout(
        yaxis={"categoryorder": "total ascending"},
        xaxis_title="Programme Fee (₹)",
        yaxis_title=""
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.caption(
        "Indicative pricing. DSCI uses the upper "
        "end of its fee range. IAPP is excluded "
        "from the INR chart. Verify current fees "
        "and GST before submission."
    )

    st.divider()

    st.subheader("Proposed Differentiation")

    st.write("""
    IIM Sirmaur is the closest comparable offering.
    IIIT Hyderabad could differentiate through:

    - Technical AI control testing
    - Hands-on red-teaming exercises
    - AI system evaluation
    - Indian regulatory frameworks
    - Enterprise governance implementation
    - Industry-focused capstone projects
    """)

    st.info(
        "Proposed positioning: a technically grounded "
        "AI governance programme for enterprise "
        "decision-makers."
    )

elif page == "Proposed Programme":
    st.header("Proposed Programme")
    a,b,c=st.columns(3)
    a.metric("Duration","6 months")
    b.metric("Mode","Online")
    c.metric("Format","Live weekends")
    st.write("About six hours per week, with an optional two-day campus visit. Subject to faculty and DFL approval.")
    for month,(topics,outcome,exercise) in modules.items():
        with st.expander(month):
            for topic in topics: st.write("•",topic)
            st.write("Deliverable:",outcome)

elif page == "Learning Modules":
    st.header("Learning Modules")
    selected=st.selectbox("Choose a module",list(modules))
    topics,outcome,exercise=modules[selected]
    tab1,tab2,tab3=st.tabs(["Topics","Exercise","Deliverable"])
    with tab1:
        for topic in topics: st.write("•",topic)
    with tab2:
        st.write(exercise)
        st.text_area("Your notes",key=selected)
    with tab3:
        st.write(outcome)
    if selected=="Month 5 — Technical Governance Lab":
        st.subheader("Sample lab: Banking chatbot")
        for step in ["Identify failure scenarios","Test for data leakage using synthetic data","Review misleading responses","Record risks and evidence","Recommend guardrails and escalation","Present findings to a simulated risk committee"]:
            st.write("•",step)
    st.caption("Notes are temporary and are not saved permanently.")

elif page == "Revenue Simulation":
    st.header("Revenue Simulation")
    fee=st.slider("Programme fee before GST (₹)",50000,150000,125000,5000)
    participants=st.slider("Participants per cohort",10,100,40)
    cohorts=st.slider("Cohorts per year",1,6,2)
    variable=st.number_input("Variable cost per learner (₹)",min_value=0,value=25000,step=5000)
    fixed=st.number_input("Fixed cost per cohort (₹)",min_value=0,value=1200000,step=100000)
    a,b=st.columns(2)
    a.metric("Annual gross revenue",f"₹{fee*participants*cohorts:,.0f}")
    a.metric("Annual contribution",f"₹{((fee-variable)*participants-fixed)*cohorts:,.0f}")
    if fee>variable: b.metric("Break-even learners",math.ceil(fixed/(fee-variable)))
    else: b.warning("Fee must exceed variable cost.")
    st.caption("Illustrative assumptions only. Excludes GST, discounts, overhead and revenue share.")

elif page == "Launch Roadmap":
    st.header("90-Day Validation Plan")
    st.write("**Days 1–30:** Interview 10–15 employer decision-makers and 20–30 potential learners.")
    st.write("**Days 31–60:** Run a webinar and test ₹1 lakh and ₹1.25 lakh price points.")
    st.write("**Days 61–90:** Seek deposits or written seat commitments.")
    st.success("Launch if 30 seats are committed, a faculty lead is available and DFL finance approves the costs.")

elif page == "Sources & Assumptions":
    st.header("Sources & Assumptions")
    for name,url in sources.items(): st.markdown(f"- [{name}]({url})")
    st.write("Programme, pricing and launch date are proposals, not official IIIT Hyderabad announcements.")
    st.write("Verify competitor fees, regulatory dates and delivery costs before submission.")
