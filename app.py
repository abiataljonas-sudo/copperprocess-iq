import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import date, timedelta

st.set_page_config(
    page_title="CopperProcess IQ | Mineral Processing Intelligence",
    page_icon="⛏️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# Synthetic demonstration data
# -----------------------------
DAYS = pd.date_range(end=pd.Timestamp.today().normalize(), periods=14, freq="D")
daily = pd.DataFrame({
    "Date": DAYS,
    "Ore Feed (t)": [1820, 1760, 1890, 1935, 1810, 1875, 1990, 2020, 1950, 1880, 2050, 1980, 2100, 2140],
    "Head Grade (%)": [1.12, 1.09, 1.15, 1.17, 1.11, 1.14, 1.18, 1.16, 1.13, 1.12, 1.19, 1.17, 1.20, 1.21],
    "Recovery (%)": [86.2, 86.8, 87.1, 87.5, 86.9, 87.8, 88.1, 88.4, 87.9, 88.2, 88.6, 88.9, 89.1, 89.4],
    "Cathode Production (t)": [16.8, 16.2, 17.4, 18.1, 16.9, 17.8, 19.0, 19.4, 18.5, 17.9, 19.8, 19.2, 20.4, 21.0],
})
daily["Contained Cu (t)"] = daily["Ore Feed (t)"] * daily["Head Grade (%)"] / 100
daily["Recovered Cu (t)"] = daily["Contained Cu (t)"] * daily["Recovery (%)"] / 100

inventory = pd.DataFrame([
    ["Sulphuric Acid", "kg", 18200, 12000, 25000, "Healthy"],
    ["LIX 984N-C", "L", 620, 500, 1200, "Healthy"],
    ["Organic Diluent", "L", 8400, 5000, 15000, "Healthy"],
    ["Flocculant", "kg", 145, 180, 400, "Low"],
    ["Hydrated Lime", "kg", 2600, 1500, 5000, "Healthy"],
    ["Filter Aid", "kg", 75, 100, 250, "Low"],
], columns=["Reagent", "Unit", "On Hand", "Reorder Level", "Target Stock", "Status"])

# -----------------------------
# Styling and navigation
# -----------------------------
st.markdown("""
<style>
    .block-container {padding-top: 1.4rem; padding-bottom: 2rem;}
    [data-testid="stSidebar"] {background: #101b2b;}
    [data-testid="stSidebar"] * {color: #f4f7fb;}
    .hero {background: linear-gradient(110deg,#12243a,#1f4560); padding: 1.25rem 1.5rem; border-radius: 14px; color: white; margin-bottom: 1rem;}
    .hero h1 {font-size: 1.8rem; margin: 0 0 .25rem 0;}
    .hero p {color: #d6e4ef; margin: 0;}
    .note {font-size: .82rem; color: #687789;}
    div[data-testid="stMetric"] {background: #f4f7fa; border: 1px solid #e3e9ef; padding: 12px 14px; border-radius: 10px;}
</style>
""", unsafe_allow_html=True)

st.sidebar.markdown("## ⛏️ CopperProcess IQ")
st.sidebar.caption("Mineral Processing Operations Intelligence")
page = st.sidebar.radio(
    "WORKSPACE",
    ["Executive Overview", "Ore Intelligence & Flowsheet Advisor", "Metallurgical Accounting", "SX–EW Operations", "Reagent & Inventory", "Cost Intelligence", "Reports & Data"]
)
st.sidebar.divider()
st.sidebar.markdown("**DEMO ENVIRONMENT**")
st.sidebar.info("Fictional copper operation\n\nSynthetic data only\n\nNon-production prototype")
st.sidebar.caption("Version v02-03122026")

st.markdown("""
<div class="hero">
  <h1>CopperProcess IQ</h1>
  <p>Mineral Processing Operations Intelligence Platform · Fictional Copper Demonstration Mine</p>
</div>
""", unsafe_allow_html=True)

st.warning("ACADEMIC DEMONSTRATOR — All mine, plant, production, reagent, inventory and cost figures are synthetic. Do not use for real operational, safety, financial or production decisions.")

# -----------------------------
# Executive overview
# -----------------------------
if page == "Executive Overview":
    st.subheader("Executive Overview")
    st.caption("Fourteen-day simulated operating window · Illustrative performance indicators")
    latest = daily.iloc[-1]
    prev = daily.iloc[-2]
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Ore feed today", f"{latest['Ore Feed (t)']:,.0f} t", f"{latest['Ore Feed (t)']-prev['Ore Feed (t)']:+,.0f} t")
    c2.metric("Head grade", f"{latest['Head Grade (%)']:.2f}%", f"{latest['Head Grade (%)']-prev['Head Grade (%)']:+.2f} pp")
    c3.metric("Copper recovery", f"{latest['Recovery (%)']:.1f}%", f"{latest['Recovery (%)']-prev['Recovery (%)']:+.1f} pp")
    c4.metric("Cathode production", f"{latest['Cathode Production (t)']:.1f} t", f"{latest['Cathode Production (t)']-prev['Cathode Production (t)']:+.1f} t")

    left, right = st.columns([1.6, 1])
    with left:
        fig = px.line(daily, x="Date", y=["Recovery (%)"], markers=True, title="Copper recovery trend")
        fig.update_layout(legend_title_text="", yaxis_title="Recovery (%)", xaxis_title="")
        st.plotly_chart(fig, use_container_width=True)
    with right:
        fig2 = px.bar(daily.tail(7), x="Date", y="Cathode Production (t)", title="Daily cathode production")
        fig2.update_layout(xaxis_title="", yaxis_title="Cathode (t)")
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("#### Management attention")
    alerts = pd.DataFrame([
        ["Reagent inventory", "Flocculant and filter aid below reorder level", "Review replenishment plan"],
        ["Metallurgical performance", "Recovery trend improving in the simulated period", "Verify against validated plant balance"],
        ["Data quality", "All values are synthetic demonstration inputs", "Replace only with approved test data"],
    ], columns=["Area", "Observation", "Suggested review"])
    st.dataframe(alerts, hide_index=True, use_container_width=True)

# -----------------------------
# Metallurgical accounting
# -----------------------------

elif page == "Ore Intelligence & Flowsheet Advisor":
    st.subheader("Ore Intelligence & Flowsheet Advisor")
    st.caption("Preliminary copper-ore screening and conceptual process-route options.")
    st.warning("A photograph alone cannot reliably identify oxide, sulphide or mixed copper ore. This version displays the image for reference and uses user-entered mineralogy and assay information for preliminary route screening. It does not yet use a trained image-recognition model.")

    left, right = st.columns(2)
    with left:
        photo = st.file_uploader("Upload representative ore photograph", type=["png", "jpg", "jpeg", "webp"])
        if photo is not None:
            st.image(photo, caption="Uploaded sample — visual reference only", use_container_width=True)
        sample_ref = st.text_input("Sample reference (optional)")
    with right:
        origin = st.text_input("Deposit / location (optional)")
        features = st.multiselect("Visible features (not diagnostic)", ["Green / blue staining", "Red / brown earthy coating", "Brassy metallic grains", "Dark metallic grains", "Quartz / vein material", "Weathered / friable texture", "Mixed / uncertain"])
        mineralogy = st.selectbox("Known / suspected mineralogy", ["Unknown", "Oxide minerals suspected", "Sulphide minerals suspected", "Mixed oxide and sulphide minerals", "Other / not confirmed"])

    c1, c2, c3 = st.columns(3)
    with c1:
        total_cu = st.number_input("Total copper assay (% Cu)", 0.0, 100.0, 0.0, 0.1)
    with c2:
        acid_cu = st.number_input("Acid-soluble copper (% Cu)", 0.0, 100.0, 0.0, 0.1)
    with c3:
        sulphide_cu = st.number_input("Sulphide copper (% Cu)", 0.0, 100.0, 0.0, 0.1)
    hardness = st.selectbox("Indicative rock competency", ["Unknown", "Soft / friable", "Moderate", "Hard / competent"])
    throughput = st.number_input("Indicative throughput (t/day, optional)", 0, 100000, 0, 100)

    if st.button("Assess sample and screen process routes", type="primary"):
        cautions = []
        if mineralogy == "Oxide minerals suspected":
            category = "Oxide-dominant candidate"
        elif mineralogy == "Sulphide minerals suspected":
            category = "Sulphide-dominant candidate"
        elif mineralogy == "Mixed oxide and sulphide minerals":
            category = "Mixed / transitional candidate"
        elif acid_cu > 0 and sulphide_cu > 0:
            frac = acid_cu / (acid_cu + sulphide_cu)
            category = "Mixed / transitional candidate" if 0.2 <= frac <= 0.8 else ("Oxide-dominant candidate" if frac > 0.8 else "Sulphide-dominant candidate")
        else:
            category = "Unclassified — additional evidence required"

        if total_cu == 0: cautions.append("No total copper assay supplied; obtain a representative head-grade assay.")
        if acid_cu == 0 or sulphide_cu == 0: cautions.append("Copper deportment is incomplete; obtain appropriate acid-soluble, sulphide and residual copper assays.")
        if mineralogy in ["Unknown", "Other / not confirmed"]: cautions.append("Confirm mineral species using suitable mineralogical analysis.")
        if total_cu > 0 and acid_cu + sulphide_cu > total_cu + 0.05: cautions.append("Entered acid-soluble plus sulphide copper exceeds total copper; check assay methods, units and sample matching.")
        if features: cautions.append("Visible colour and texture are contextual only; they are not diagnostic of copper mineralogy.")

        st.markdown("### Preliminary screening result")
        st.info(f"**Screening category:** {category}")
        if sample_ref: st.write(f"**Sample reference:** {sample_ref}")
        if origin: st.write(f"**Sample origin:** {origin}")
        if total_cu > 0: st.metric("Total copper assay entered", f"{total_cu:.2f}% Cu")
        if cautions:
            st.markdown("**Evidence gaps / quality checks**")
            for warning in cautions: st.write("- " + warning)

        st.markdown("### Conceptual process route and candidate equipment")
        if "Oxide" in category:
            st.success("Route to investigate: crushing and screening → agglomeration if justified → heap or agitated leaching (testwork-led) → solution clarification / filtration as required → SX → EW.")
            rows = [
                ["Crushing / screening", "Jaw crusher, cone crusher, vibrating screens", "Feed size, hardness, throughput and target product size"],
                ["Agglomeration (if required)", "Agglomeration drum or mixer", "Fines, clay, permeability and percolation tests"],
                ["Leaching", "Engineered heap-leach pad and irrigation system, or agitated leach tanks", "Kinetics, acid consumption, recovery and permeability"],
                ["Solution conditioning", "Ponds / tanks, pumps, clarifier and/or filters", "Hydraulic balance and PLS suspended-solids requirements"],
                ["Solvent extraction", "SX mixer-settlers and organic handling system", "Isotherms, phase disengagement, selectivity and flow rates"],
                ["Electrowinning", "EW cells, rectifier, busbars and cathode handling", "Electrolyte chemistry, current density and current efficiency"]
            ]
        elif "Sulphide" in category:
            st.success("Route to investigate: crushing → grinding and classification → flotation → concentrate thickening and filtration → downstream concentrate treatment / sale assessment.")
            rows = [
                ["Crushing", "Jaw crusher, cone crusher and screens", "ROM size, hardness and throughput"],
                ["Grinding", "SAG mill, ball mill or alternative comminution circuit", "Comminution tests, liberation and energy"],
                ["Classification", "Hydrocyclones or screens", "Target grind size and circulating load"],
                ["Flotation", "Conditioning tanks and mechanical / column flotation cells", "Mineralogy, liberation, reagent response and concentrate quality"],
                ["Concentrate dewatering", "Thickener and filter press / vacuum filter", "Settling, filtration and transport moisture tests"],
                ["Tailings / water", "Tailings thickener, pumps and engineered storage / water recovery", "Geotechnical, water balance and environmental design"]
            ]
        elif "Mixed" in category:
            st.warning("Do not select one flowsheet yet. Compare separate-stream, staged-treatment and blending options through variability testwork.")
            rows = [
                ["Characterisation", "Representative sampling, preparation and mineralogy", "Variability, mineral species and copper deportment"],
                ["Oxide testwork", "Bottle-roll and column-leach test facilities", "Kinetics, acid consumption, permeability and recovery"],
                ["Sulphide testwork", "Comminution and flotation test facilities", "Liberation, grind size, flotation response and concentrate quality"],
                ["Route comparison", "Bench / pilot test facilities and mass-balance tools", "Compare separate, staged and blended treatment scenarios"]
            ]
        else:
            rows = []
            st.info("No flowsheet recommendation issued. Obtain representative assays, copper deportment and mineralogical identification first.")

        if rows:
            st.dataframe(pd.DataFrame(rows, columns=["Process stage", "Candidate equipment", "Selection basis"]), hide_index=True, use_container_width=True)
        if throughput > 0:
            st.caption(f"Indicative throughput entered: {throughput:,.0f} t/day. No equipment capacity or size is calculated in this prototype.")
        st.markdown("**Recommended next steps**")
        st.write("1. Collect representative samples and document sampling method.\n2. Obtain total copper and copper-deportment assays.\n3. Confirm mineralogy, gangue and liberation.\n4. Conduct route-specific leach and/or comminution-flotation testwork.\n5. Prepare a mass balance and compare recovery, reagent, water, energy and tailings impacts.\n6. Complete engineering, environmental, geotechnical and economic studies before selecting or sizing equipment.")
        st.caption("Conceptual screening only — not AI image identification, a laboratory result, final flowsheet selection or equipment sizing. Qualified metallurgical and engineering review is required.")

elif page == "Metallurgical Accounting":
    st.subheader("Metallurgical Accounting")
    st.caption("Illustrative daily copper mass-balance indicators. This is a simplified demonstration, not a validated plant accounting model.")
    total_feed = daily["Ore Feed (t)"].sum()
    avg_grade = daily["Head Grade (%)"].mean()
    contained = daily["Contained Cu (t)"].sum()
    recovered = daily["Recovered Cu (t)"].sum()
    avg_rec = recovered / contained * 100
    a,b,c,d = st.columns(4)
    a.metric("Total ore feed", f"{total_feed:,.0f} t")
    b.metric("Average head grade", f"{avg_grade:.2f}%")
    c.metric("Contained copper", f"{contained:,.1f} t")
    d.metric("Weighted recovery", f"{avg_rec:.1f}%")
    st.markdown("#### Daily production and recovery dataset")
    st.dataframe(daily.assign(Date=daily["Date"].dt.strftime("%d %b %Y")).round(2), hide_index=True, use_container_width=True)
    fig = px.scatter(daily, x="Contained Cu (t)", y="Recovered Cu (t)", size="Ore Feed (t)", color="Recovery (%)",
                     hover_data=["Date"], title="Contained copper versus recovered copper")
    st.plotly_chart(fig, use_container_width=True)
    st.info("Prototype limitation: the current model uses a simplified feed-grade × recovery calculation. A commercial version would require defined survey periods, stream sampling, moisture corrections, stockpile movements, assay validation and reconciliation rules.")

# -----------------------------
# SX-EW
# -----------------------------
elif page == "SX–EW Operations":
    st.subheader("SX–EW Operations")
    st.caption("Simulated hydrometallurgical operating snapshot")
    x1,x2,x3,x4 = st.columns(4)
    x1.metric("PLS flow", "30.0 m³/h", "Design reference")
    x2.metric("PLS copper", "6.0 g/L", "Synthetic")
    x3.metric("Advance electrolyte", "6.0 m³/h", "Synthetic")
    x4.metric("Cathode output", f"{daily.iloc[-1]['Cathode Production (t)']:.1f} t/day", "Simulated")
    st.markdown("#### Simulated SX operating conditions")
    sx = pd.DataFrame([
        ["PLS flow", "m³/h", 30.0, "Illustrative"],
        ["Organic circulation", "m³/h", 36.0, "Illustrative"],
        ["Raffinate return", "m³/h", 33.0, "Illustrative"],
        ["Advance electrolyte", "m³/h", 6.0, "Illustrative"],
        ["Organic extractant concentration", "% v/v", 3.6, "Illustrative"],
        ["PLS copper concentration", "g/L", 6.0, "Illustrative"],
    ], columns=["Parameter", "Unit", "Value", "Data type"])
    st.dataframe(sx, hide_index=True, use_container_width=True)
    st.markdown("#### EW operating reference")
    ew = pd.DataFrame([
        ["Installed cells", "16", "cells"],
        ["Volume per cell", "4,000", "L"],
        ["Cathodes per cell", "13", "cathodes"],
        ["Electrolyte copper", "50–55", "g/L"],
        ["Electrolyte acid", "150–180", "g/L"],
        ["Residence time", "12–20", "min"],
    ], columns=["Parameter", "Illustrative value", "Unit"])
    st.dataframe(ew, hide_index=True, use_container_width=True)
    st.info("These are fictional training values for interface evaluation. They are not plant setpoints, operating instructions or recommendations.")

# -----------------------------
# Reagent and inventory
# -----------------------------
elif page == "Reagent & Inventory":
    st.subheader("Reagent & Inventory Management")
    st.caption("Synthetic store balances and reorder thresholds")
    low = int((inventory["On Hand"] < inventory["Reorder Level"]).sum())
    a,b,c = st.columns(3)
    a.metric("Tracked reagents", len(inventory))
    b.metric("Below reorder level", low)
    c.metric("Inventory lines healthy", len(inventory)-low)
    display = inventory.copy()
    display["Stock cover indicator"] = display.apply(
        lambda r: "Below reorder" if r["On Hand"] < r["Reorder Level"] else "At/above reorder", axis=1
    )
    st.dataframe(display, hide_index=True, use_container_width=True)
    fig = go.Figure()
    fig.add_trace(go.Bar(name="On hand", x=inventory["Reagent"], y=inventory["On Hand"]))
    fig.add_trace(go.Scatter(name="Reorder level", x=inventory["Reagent"], y=inventory["Reorder Level"], mode="markers+lines"))
    fig.update_layout(title="On-hand stock versus reorder level", yaxis_title="Quantity (native unit)", xaxis_title="")
    st.plotly_chart(fig, use_container_width=True)
    st.caption("Reorder thresholds are fictional and should be configured using actual lead times, consumption rates, safety stock and supplier constraints in any real deployment.")

# -----------------------------
# Cost intelligence
# -----------------------------
elif page == "Cost Intelligence":
    st.subheader("Cost Intelligence")
    st.caption("Illustrative cost model. Adjust the inputs to explore how unit cost responds to operating assumptions.")
    feed = st.number_input("Daily ore feed (t)", min_value=100, max_value=10000, value=2000, step=100)
    acid = st.number_input("Acid consumption (kg/t ore)", min_value=0.0, max_value=100.0, value=35.0, step=1.0)
    acid_price = st.number_input("Acid unit cost (N$/kg)", min_value=0.0, value=2.8, step=0.1)
    other_cost = st.number_input("Other processing cost (N$/t ore)", min_value=0.0, value=185.0, step=5.0)
    acid_cost_t = acid * acid_price
    total_cost_t = acid_cost_t + other_cost
    ca,cb,cc = st.columns(3)
    ca.metric("Acid cost", f"N${acid_cost_t:,.2f}/t ore")
    cb.metric("Total modelled cost", f"N${total_cost_t:,.2f}/t ore")
    cc.metric("Daily modelled cost", f"N${total_cost_t*feed:,.0f}")
    st.info("This calculator is a simplified sensitivity tool using user-entered illustrative assumptions. It excludes many cost categories and is not a financial forecast or quotation.")

# -----------------------------
# Reports and data
# -----------------------------
else:
    st.subheader("Reports & Data")
    st.caption("Download the synthetic dataset used in this demonstrator.")
    csv = daily.to_csv(index=False).encode("utf-8")
    st.download_button("Download 14-day synthetic production data (CSV)", data=csv,
                       file_name="copperprocess_iq_synthetic_production.csv", mime="text/csv")
    st.markdown("#### Demonstrator scope")
    st.markdown("""
    - Executive production and recovery overview
    - Simplified copper metallurgical accounting
    - SX–EW operating snapshot
    - Reagent and inventory alerts
    - Adjustable illustrative processing-cost calculator
    - Downloadable synthetic production dataset
    """)
    st.markdown("#### Known prototype limitations")
    st.markdown("""
    - No live plant integrations, PLC/SCADA connections or real-time telemetry.
    - No user accounts or role-based access controls.
    - No validated metallurgical accounting or financial model.
    - No real mine, supplier, customer or employee data.
    """)

st.divider()
st.caption("CopperProcess IQ · TE873 student venture demonstrator · Synthetic data only · Not for production use")
