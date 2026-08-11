"""
AgriResilience AI — Streamlit Enterprise Edition
AI-Powered Climate-Smart Agronomic Advisory Platform
"""

import streamlit as st
import base64
import io
from PIL import Image
from core.knowledge_base import AGRONOMY_KNOWLEDGE_BASE, CROP_LIST, DISEASE_REGISTRY, GLOBAL_AGRI_REGIONS
from core.vision_engine import VisionDiagnosticEngine
from core.weather_engine import AgroWeatherEngine
from core.advisory_engine import ClimateAdvisoryEngine

st.set_page_config(
    page_title="AgriResilience AI — Climate-Smart Agronomic Advisory",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling
st.markdown("""
<style>
    .main-title { font-size: 2.2rem; font-weight: 800; color: #10B981; margin-bottom: 0px; }
    .sub-title { font-size: 1.0rem; color: #9CA3AF; margin-bottom: 20px; }
    .metric-card { background: #16202E; border: 1px solid rgba(255,255,255,0.1); border-radius: 12px; padding: 16px; text-align: center; }
    .verdict-box { padding: 18px; border-radius: 12px; font-weight: bold; font-size: 1.2rem; margin-bottom: 15px; }
    .verdict-safe { background: rgba(16, 185, 129, 0.15); border-left: 6px solid #10B981; color: #10B981; }
    .verdict-marginal { background: rgba(245, 158, 11, 0.15); border-left: 6px solid #F59E0B; color: #F59E0B; }
    .verdict-danger { background: rgba(239, 68, 68, 0.15); border-left: 6px solid #EF4444; color: #EF4444; }
</style>
""", unsafe_allow_html=True)

# Initialize Engines
@st.cache_resource
def load_engines():
    return VisionDiagnosticEngine(), AgroWeatherEngine(), ClimateAdvisoryEngine()

vision_engine, weather_engine, advisory_engine = load_engines()

# Header
st.markdown('<div class="main-title">🌱 AgriResilience AI</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Real-Time Bridge between Raw Field Telemetry and Climate-Smart Agronomic Guidance</div>', unsafe_allow_html=True)

# Sidebar: Inputs
st.sidebar.header("📍 1. Farm Location & Telemetry")
region_names = [r["name"] for r in GLOBAL_AGRI_REGIONS]
selected_region_name = st.sidebar.selectbox("Preset Agricultural Region", ["Custom Location"] + region_names)

if selected_region_name != "Custom Location":
    reg = next(r for r in GLOBAL_AGRI_REGIONS if r["name"] == selected_region_name)
    lat = st.sidebar.number_input("Latitude", value=float(reg["lat"]), format="%.4f")
    lon = st.sidebar.number_input("Longitude", value=float(reg["lon"]), format="%.4f")
    default_crop = reg["crop"].split(" / ")[0]
else:
    lat = st.sidebar.number_input("Latitude", value=30.9010, format="%.4f")
    lon = st.sidebar.number_input("Longitude", value=75.8573, format="%.4f")
    default_crop = "Wheat"

st.sidebar.header("🌾 2. Crop & Plot Parameters")
crop_idx = CROP_LIST.index(default_crop) if default_crop in CROP_LIST else 0
selected_crop = st.sidebar.selectbox("Crop Focus", CROP_LIST, index=crop_idx)
farm_size = st.sidebar.number_input("Plot Size (Acres)", min_value=0.1, max_value=1000.0, value=3.0, step=0.5)
currency = st.sidebar.selectbox("Currency", ["$", "₹", "€", "KSh"])

st.sidebar.header("📸 3. Leaf Photo Input")
input_mode = st.sidebar.radio("Photo Source", ["Sample Gallery", "Upload File", "Camera Capture"])

uploaded_image = None
manual_disease = None

if input_mode == "Sample Gallery":
    sample_options = {
        "Potato Late Blight": ("static/samples/potato_late_blight.png", "potato_late_blight", "Potato"),
        "Tomato Early Blight": ("static/samples/tomato_early_blight.png", "tomato_early_blight", "Tomato"),
        "Corn Common Rust": ("static/samples/corn_common_rust.png", "corn_common_rust", "Corn (Maize)"),
        "Rice Blast": ("static/samples/rice_blast.png", "rice_blast", "Rice (Paddy)"),
        "Cotton Bacterial Blight": ("static/samples/cotton_bacterial_blight.png", "cotton_bacterial_blight", "Cotton"),
        "Wheat Stripe Rust": ("static/samples/wheat_stripe_rust.png", "wheat_stripe_rust", "Wheat"),
        "Healthy Crop Foliage": ("static/samples/healthy_foliage.png", "healthy_crop", "Tomato"),
    }
    sample_choice = st.sidebar.selectbox("Select Leaf Sample", list(sample_options.keys()))
    path, manual_disease, c_hint = sample_options[sample_choice]
    try:
        uploaded_image = Image.open(path)
    except Exception:
        pass
elif input_mode == "Upload File":
    file = st.sidebar.file_uploader("Upload Leaf Image", type=["jpg", "jpeg", "png", "webp"])
    if file:
        uploaded_image = Image.open(file)
else:
    cam_file = st.sidebar.camera_input("Take Leaf Photo")
    if cam_file:
        uploaded_image = Image.open(cam_file)

# Main Execution Trigger
if st.sidebar.button("🚀 Run Real-Time AI Diagnosis", type="primary", use_container_width=True):
    if uploaded_image is None:
        st.warning("Please select or upload a leaf photo.")
    else:
        with st.spinner("Analyzing leaf pathology & querying live Open-Meteo climate telemetry..."):
            # 1. Vision diagnosis
            diag = vision_engine.diagnose_image(
                image_data=uploaded_image,
                crop_hint=selected_crop,
                manual_override_disease=manual_disease
            )
            # 2. Weather
            weather = weather_engine.fetch_live_weather(lat, lon, selected_region_name)
            # 3. Advisory
            advisory = advisory_engine.generate_comprehensive_advisory(
                diagnosis=diag,
                weather=weather,
                farm_size_acres=farm_size,
                currency_symbol=currency
            )

        # Tabs for Layout
        tab_adv, tab_weather, tab_econ = st.tabs(["📋 Diagnostic & Action Plan", "🌦️ 48-Hour Spray Matrix", "💰 Economic ROI"])

        with tab_adv:
            # Action Verdict
            score = advisory["action_decision"]["spray_safety_score"]
            verdict_cls = "verdict-safe" if score >= 75 else ("verdict-marginal" if score >= 50 else "verdict-danger")
            st.markdown(f"""
            <div class="verdict-box {verdict_cls}">
                📢 {advisory['action_decision']['verdict']}<br>
                <span style="font-size: 0.95rem; font-weight: normal;">{advisory['action_decision']['window_guidance']}</span>
            </div>
            """, unsafe_allow_html=True)

            col1, col2 = st.columns([1, 1])
            with col1:
                st.subheader("Visual Pathology & Heatmap")
                if diag["heatmap_image_base64"]:
                    st.image(diag["heatmap_image_base64"], caption=f"AI Lesion Heatmap: {diag['disease_name']}", use_container_width=True)
                else:
                    st.image(uploaded_image, caption="Analyzed Leaf Image", use_container_width=True)

            with col2:
                st.subheader(f"Diagnosis: {diag['disease_name']}")
                st.caption(f"Scientific: *{diag['scientific_name']}* | Pathogen: {diag['pathogen_type']}")
                st.metric("AI Confidence", f"{diag['confidence_pct']}%")
                st.metric("Infected Leaf Area", f"{diag['infected_leaf_area_pct']}%")
                st.info(f"**Observed Symptoms:** {diag['symptoms_observed']}")

            st.divider()
            st.subheader("Precision Treatment Protocols")
            t_col1, t_col2 = st.columns(2)
            with t_col1:
                st.markdown("### 🌿 Organic / Biological Remedies")
                for org in advisory["treatment_protocols"]["organic_biological"]:
                    st.markdown(f"**{org['name']}**")
                    st.write(f"- Dosage: {org['dosage']}")
                    st.write(f"- Application: {org['application']}")
                    st.write(f"- Note: {org['safety_note']}")
            with t_col2:
                st.markdown("### 🧪 Targeted Chemical Interventions")
                for chem in advisory["treatment_protocols"]["chemical_precision"]:
                    st.markdown(f"**{chem['name']}**")
                    st.write(f"- Dosage: {chem['dosage']}")
                    st.write(f"- Pre-Harvest Interval: {chem['pre_harvest_interval']}")
                    st.write(f"- Required PPE: {chem['ppe_required']}")

        with tab_weather:
            st.subheader("Live Field Atmospheric Signals")
            w_curr = weather.get("current", {})
            w_col1, w_col2, w_col3, w_col4 = st.columns(4)
            w_col1.metric("Temperature", f"{w_curr.get('temp_c')} °C")
            w_col2.metric("Humidity", f"{w_curr.get('humidity_pct')} %")
            w_col3.metric("Wind Speed", f"{w_curr.get('wind_speed_kmh')} km/h")
            w_col4.metric("Spray Safety Index", f"{score}/100")

            st.subheader("48-Hour Spray Schedule")
            schedule = weather.get("48h_schedule", weather.get("hourly_forecast", []))
            st.dataframe(schedule[:24], use_container_width=True)

        with tab_econ:
            st.subheader("Economic Impact & Yield Preservation")
            econ = advisory["economic_roi_analysis"]
            e_col1, e_col2, e_col3 = st.columns(3)
            e_col1.metric("Unprotected Potential Loss", econ["estimated_unprotected_loss"])
            e_col2.metric("Prescribed Treatment Cost", econ["estimated_treatment_cost"])
            e_col3.metric("Net Preserved Value", econ["estimated_net_crop_saved"], delta=econ["projected_roi"])
else:
    st.info("👈 Select your location, crop, and leaf image on the left sidebar, then click **Run Real-Time AI Diagnosis**.")
