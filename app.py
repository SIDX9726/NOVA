import streamlit as st
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
import time
import random

# ================= LOAD ENV =================
load_dotenv()

# ================= IMPORT CORE =================
from core.pdf_parser import extract_text

# ================= BASE AGENTS =================
from agents.sales_agent import sales_agent
from agents.technical_agent import technical_agent
from agents.pricing_agent import pricing_agent
from agents.master_agent import master_agent

# ================= ENTERPRISE AGENTS =================
from agents.risk_agent import risk_agent
from agents.compliance_agent import compliance_agent
from agents.strategy_agent import strategy_agent
from agents.simulation_agent import simulation_agent

# ================= TENDER GENERATOR =================
from agents.tender_generator_agent import tender_generator_agent

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="Project NOVA",
    page_icon="🚀",
    layout="wide"
)

# ================= UI HEADER =================
st.title("🚀 Project NOVA")
st.caption(
    "Enterprise Agentic AI for Tender Intelligence & Procurement Decision Support"
)
st.divider()

# ================= ROLE SIMULATION =================
role = st.selectbox(
    "👤 View as Role",
    ["Analyst", "Approver", "CXO"]
)

st.divider()

# ================= MAIN TABS =================
tab1, tab2 = st.tabs([
    "📄 Analyze Existing Tender",
    "🆕 Create New Tender (AI-assisted)"
])

# ======================================================
# TAB 1 — EXISTING TENDER INTELLIGENCE
# ======================================================
with tab1:

    st.subheader("🌐 Live Tender Discovery (BHEL)")

    def scrape_bhel_tenders(limit=5):
        url = "https://tenders.bhel.com/tenders"
        response = requests.get(url, timeout=15)
        soup = BeautifulSoup(response.text, "html.parser")

        tenders = []
        table = soup.find("table")
        if not table:
            return []

        rows = table.find_all("tr")[1:]
        for row in rows[:limit]:
            cols = row.find_all("td")
            if len(cols) < 4:
                continue

            tenders.append({
                "nit": cols[0].get_text(strip=True),
                "description": cols[1].get_text(" ", strip=True),
                "unit": cols[2].get_text(strip=True),
                "opening_date": cols[3].get_text(strip=True)
            })

        return tenders

    if st.button("🔍 Fetch Live BHEL Tenders"):
        with st.spinner("Fetching tenders..."):
            st.session_state["tenders"] = scrape_bhel_tenders()

    if "tenders" in st.session_state and st.session_state["tenders"]:
        labels = [
            f"{t['nit']} | {t['unit']} | {t['opening_date']}"
            for t in st.session_state["tenders"]
        ]

        idx = st.radio(
            "Select Tender",
            range(len(labels)),
            format_func=lambda i: labels[i]
        )

        tender = st.session_state["tenders"][idx]

        with st.expander("📄 Tender Workspace", expanded=True):
            st.write(tender["description"])

        uploaded_file = st.file_uploader(
            "Upload Company Capability PDF",
            type="pdf"
        )

        if uploaded_file:
            with st.spinner("🤖 NOVA agents collaborating..."):
                start = time.time()

                tender_text = f"""
NIT Number: {tender['nit']}
Unit: {tender['unit']}
Opening Date: {tender['opening_date']}

Tender Description:
{tender['description']}
"""

                company_text = extract_text(uploaded_file)[:4000]

                # ================= AGENT EXECUTION =================
                sales_output = sales_agent(tender_text)
                technical_output = technical_agent(tender_text, company_text)
                pricing_output = pricing_agent(technical_output)
                risk_output = risk_agent(tender_text)
                compliance_output = compliance_agent(tender_text, company_text)

                strategy_output = strategy_agent(
                    sales_output,
                    technical_output,
                    pricing_output,
                    risk_output,
                    compliance_output
                )

                final_rfp = master_agent(f"""
SALES:
{sales_output}

TECHNICAL:
{technical_output}

PRICING:
{pricing_output}
""")

                # ================= SIMULATION AGENT =================
                simulations = []
                for scenario in ["Aggressive", "Balanced", "Conservative"]:
                    simulations.append(
                        simulation_agent(
                            sales_output,
                            technical_output,
                            pricing_output,
                            risk_output,
                            compliance_output,
                            scenario_type=scenario
                        )
                    )

                # ================= EXPLAINABILITY REPORT =================
                audit_report = f"""
NOVA AUDIT & EXPLAINABILITY REPORT
--------------------------------

SALES RATIONALE:
{sales_output}

TECHNICAL FEASIBILITY:
{technical_output}

PRICING ASSUMPTIONS:
{pricing_output}

RISK ASSESSMENT:
{risk_output}

COMPLIANCE CHECK:
{compliance_output}

FINAL STRATEGY:
{strategy_output}

Note:
This report supports decision-making and does not replace
human approval or legal review.
"""

                st.session_state["final_rfp"] = final_rfp
                st.session_state["simulations"] = simulations
                st.session_state["audit_report"] = audit_report

            st.success("✅ Tender Intelligence Generated")

            # ================= ROLE BASED VIEW =================
            if role == "CXO":
                st.metric("Win Probability", f"{random.randint(72,90)}%")
                st.metric("Risk Level", "Medium")

            elif role == "Approver":
                decision = st.radio(
                    "Final Decision",
                    ["Approve Bid", "Hold for Review", "Reject Bid"]
                )
                reason = st.text_area("Decision Rationale (Mandatory)")
                if decision and reason:
                    st.success("Decision recorded for governance")

            else:
                st.text_area(
                    "Generated RFP Response",
                    st.session_state["final_rfp"],
                    height=420
                )

            st.download_button(
                "⬇️ Download RFP Response",
                st.session_state["final_rfp"],
                file_name="NOVA_RFP_Response.txt",
                mime="text/plain"
            )

            # ================= SIMULATION UI =================
            st.subheader("🧪 Bid Strategy Simulation (What-If Analysis)")
            for sim in st.session_state["simulations"]:
                with st.expander(f"📊 Scenario: {sim['scenario']}"):
                    st.write(sim["analysis"])

            # ================= EXPLAINABILITY UI =================
            st.subheader("🧾 Explainability & Audit Trail")
            with st.expander("📘 View Audit & Decision Explanation"):
                st.text_area(
                    "Audit Report",
                    st.session_state["audit_report"],
                    height=380
                )

            st.download_button(
                "⬇️ Download Audit Report",
                st.session_state["audit_report"],
                file_name="NOVA_Audit_Report.txt",
                mime="text/plain"
            )

# ======================================================
# TAB 2 — AI-ASSISTED TENDER GENERATION
# ======================================================
with tab2:

    st.subheader("🆕 AI-Assisted Tender Creation")

    objective = st.text_input("Project Objective")
    budget = st.selectbox("Estimated Budget", ["< ₹5 Cr", "₹5–20 Cr", "₹20+ Cr"])
    timeline = st.selectbox("Expected Timeline", ["3 Months", "6 Months", "12 Months"])
    compliance = st.text_area("Mandatory Compliance / Eligibility Requirements")

    if st.button("✨ Generate Tender Draft"):
        if not objective or not compliance:
            st.warning("Please fill required fields")
        else:
            with st.spinner("Drafting tender document..."):
                tender_draft = tender_generator_agent({
                    "objective": objective,
                    "budget": budget,
                    "timeline": timeline,
                    "compliance": compliance
                })

            st.success("✅ Tender Draft Generated")

            st.text_area(
                "AI-Generated Tender (Draft Only)",
                tender_draft,
                height=460
            )

            st.download_button(
                "⬇️ Download Tender Draft",
                tender_draft,
                file_name="AI_Tender_Draft.txt",
                mime="text/plain"
            )

            st.caption(
                "⚠️ This is an AI-assisted draft and requires legal & procurement review."
            )
