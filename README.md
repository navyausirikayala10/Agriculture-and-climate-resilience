# 🌱 AgriResilience AI — Climate-Smart Agronomic Advisory & Field Intelligence Platform

> **Solving for Farmer Livelihood & Global Food Security**  
> An AI-powered real-time bridge connecting raw, unstructured field conditions (diseased leaf photos, GPS coordinates, live weather signals) to expert agronomic prescriptions and weather-safe action windows.

---

## 🚀 How to Run the Application

You can run AgriResilience AI using either the **Enterprise Full-Stack Web Application** or the **Streamlit UI**.

### Option 1: Standalone Enterprise Web Dashboard (Recommended)
This runs the full-featured, zero-dependency glassmorphism web platform with camera capture, Class Activation Heatmaps, live Open-Meteo weather telemetry, multilingual voice readouts, and WhatsApp/PDF export.

```bash
# 1. Navigate to the project directory
cd d:\Agriculture

# 2. Start the server (runs with Python standard library + Pillow)
python app.py
```

Now open your web browser at:  
👉 **`http://localhost:8080`**

---

### Option 2: Streamlit Application
If you prefer running a Streamlit-native interface:

```bash
# 1. Install dependencies (if not already installed)
pip install -r requirements.txt

# 2. Run Streamlit
streamlit run streamlit_app.py
```

Now open your web browser at:  
👉 **`http://localhost:8501`**

---

## 🌟 Key Features & Enterprise Capabilities

### 1. 🔬 Unstructured Real-World Field Input Processing
- **Leaf Pathology Scanner**: Upload leaf photos, capture directly from smartphone/drone camera, or pick from preloaded high-resolution samples (*Potato Late Blight, Tomato Early Blight, Corn Common Rust, Rice Blast, Cotton Blight, Wheat Rust, Healthy Crop*).
- **Computer Vision Heatmap**: AI highlights infected lesion clusters, chlorotic halos, and calculates the exact percentage of infected leaf surface.
- **Location & Micro-Climate Signals**: One-click live GPS coordinate detection or quick selection from 10 global agricultural breadbaskets (Punjab, California, Iowa, Kenya Rift Valley, Brazil, etc.).

### 2. 🌦️ Live Weather & Spray Safety Window Engine
- **Real-Time Atmospheric Telemetry**: Fetches live Temperature, Humidity, Wind speed & gusts, Precipitation risk, and Evapotranspiration via Open-Meteo.
- **Dynamic Spray Safety Index (SSI)**:
  - **SAFE TO SPRAY** (Green): Wind < 15 km/h, 0% rain in next 4h, optimal temperature.
  - **MARGINAL RISK** (Amber): Sub-optimal wind/humidity; caution advised.
  - **DO NOT SPRAY** (Red): Rain imminent (wash-off hazard) or high wind (spray drift hazard).
- **48-Hour Hourly Spray Planner**: Interactive line chart & timetable detailing hour-by-hour spray feasibility.

### 3. 🌿 Precision Agronomic Prescriptions
- **Organic & Biocontrol Protocols**: Bio-fungicides (Bacillus, Trichoderma, neem, potassium silicate) with exact dosages.
- **Targeted Chemical Interventions**: Active ingredients, dosage per acre/liter, Pre-Harvest Intervals (PHI), and required personal protective equipment (PPE).
- **Cultural & Regenerative Measures**: Canopy pruning, drip irrigation, sanitization, resistant cultivars.

### 4. 💰 Economic Loss vs. ROI Calculator
- Quantifies estimated yield loss without intervention ($/₹ per acre).
- Calculates treatment cost vs. preserved crop value to provide a clear Return on Investment (ROI) multiplier (e.g., 26x ROI).

### 5. 🔊 Multilingual Voice Audio Advisory
- Speaks the advisory aloud using the browser Web Speech synthesizer in **6 languages**:
  - English
  - Hindi (हिंदी)
  - Spanish (Español)
  - French (Français)
  - Swahili (Kiswahili)
  - Telugu (తెలుగు)

### 6. 📱 Farmer Export & Agronomist Network
- **Printable Farmer Advisory Card**: Generates a print-ready summary card with plot ID and emergency helpline.
- **WhatsApp Share**: One-click sharing of formatted agronomic advisory to farmer groups.
- **Climate What-If Simulator**: Test sudden rainstorms, heatwaves, and wind gusts to see real-time advisory adjustments.
- **Regional Outbreak Fleet Monitor**: Aggregated field telemetry across multiple plots.

---

## 📂 Project Architecture

```
d:/Agriculture/
├── app.py                      # Full-stack HTTP server & REST API
├── streamlit_app.py            # Streamlit application alternative
├── requirements.txt            # Python dependencies
├── README.md                   # Documentation & guide
├── create_sample_assets.py     # Sample leaf image generator
├── core/
│   ├── __init__.py
│   ├── knowledge_base.py       # Agronomy ontology (30+ diseases, crops, treatments)
│   ├── vision_engine.py        # Computer vision & lesion heatmap generator
│   ├── weather_engine.py       # Live Open-Meteo weather integration & SSI calculator
│   └── advisory_engine.py      # Integrated decision engine & multilingual voice scripts
├── templates/
│   └── index.html              # Glassmorphic responsive web dashboard
└── static/
    ├── css/style.css           # Modern CSS styling, dark mode, responsive grid
    ├── js/app.js               # Client controller, camera, charts, audio synthesizer
    └── samples/                # High-res sample leaf images for instant testing
```

---

## 🌾 Designed for Global Food Security & Climate Resilience
Developed to empower smallholder farmers, cooperative agronomists, and agricultural enterprises with real-time, climate-adaptive agronomic intelligence.
