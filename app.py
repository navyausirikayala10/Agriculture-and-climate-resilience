"""
AgriResilience AI - Enterprise Full-Stack Web Application & API Server
Climate-Smart Agronomic Advisory & Field Intelligence Platform
"""

import os
import sys
import json
import base64
import urllib.parse
from typing import Any, Dict, List, Optional
from http.server import HTTPServer, SimpleHTTPRequestHandler
from core.knowledge_base import AGRONOMY_KNOWLEDGE_BASE, CROP_LIST, DISEASE_REGISTRY, GLOBAL_AGRI_REGIONS
from core.vision_engine import VisionDiagnosticEngine
from core.weather_engine import AgroWeatherEngine
from core.advisory_engine import ClimateAdvisoryEngine
from create_sample_assets import create_sample_leaf_images

# Initialize Core AI Engines
vision_engine = VisionDiagnosticEngine()
weather_engine = AgroWeatherEngine()
advisory_engine = ClimateAdvisoryEngine()

# Ensure sample images exist
create_sample_leaf_images("static/samples")

# Mock Outbreak Fleet Telemetry for Agronomist Dashboard
OUTBREAK_FLEET_DATA = [
    {"plot_id": "PL-8821", "farmer": "Harpreet Singh", "region": "Punjab, India", "lat": 30.9010, "lon": 75.8573, "crop": "Wheat", "disease": "Wheat Stripe Rust", "severity": "Moderate (18%)", "ssi_score": 82, "spray_window": "SAFE TO SPRAY", "status": "Active Advisory"},
    {"plot_id": "PL-4109", "farmer": "Carlos Ramirez", "region": "California Central Valley", "lat": 36.7783, "lon": -119.4179, "crop": "Tomato", "disease": "Tomato Early Blight", "severity": "Mild (8%)", "ssi_score": 45, "spray_window": "HOLD (Wind 21 km/h)", "status": "Wind Alert"},
    {"plot_id": "PL-9932", "farmer": "Mary Wanjiku", "region": "Rift Valley, Kenya", "lat": 0.5143, "lon": 35.2698, "crop": "Potato", "disease": "Potato Late Blight", "severity": "Severe (42%)", "ssi_score": 30, "spray_window": "DO NOT SPRAY (Rain in 1h)", "status": "Rain Imminent"},
    {"plot_id": "PL-1204", "farmer": "Lucas Silveira", "region": "Mato Grosso, Brazil", "lat": -12.6819, "lon": -56.9211, "crop": "Corn", "disease": "Corn Common Rust", "severity": "Moderate (22%)", "ssi_score": 88, "spray_window": "SAFE TO SPRAY", "status": "Treated (48h ago)"},
    {"plot_id": "PL-5612", "farmer": "Nguyen Van Binh", "region": "Mekong Delta, Vietnam", "lat": 10.0452, "lon": 105.7469, "crop": "Rice", "disease": "Rice Blast", "severity": "Severe (38%)", "ssi_score": 78, "spray_window": "SAFE TO SPRAY", "status": "Urgent Action"},
    {"plot_id": "PL-3044", "farmer": "Venkatesh Rao", "region": "Andhra Pradesh, India", "lat": 16.5062, "lon": 80.6480, "crop": "Cotton", "disease": "Cotton Bacterial Blight", "severity": "Moderate (15%)", "ssi_score": 60, "spray_window": "MARGINAL (High Temp)", "status": "Dusk Spray Scheduled"},
]

class AgriRequestHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        # Allow Cross-Origin Requests for seamless local embedding
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        parsed_url = urllib.parse.urlparse(self.path)
        path = parsed_url.path
        query_params = urllib.parse.parse_qs(parsed_url.query)

        if path == "/" or path == "/index.html":
            self._serve_template("templates/index.html")
        elif path == "/api/regions":
            self._send_json(GLOBAL_AGRI_REGIONS)
        elif path == "/api/diseases":
            self._send_json(DISEASE_REGISTRY)
        elif path == "/api/crops":
            self._send_json(CROP_LIST)
        elif path == "/api/outbreak-telemetry":
            self._send_json(OUTBREAK_FLEET_DATA)
        elif path == "/api/weather":
            lat = float(query_params.get("lat", [30.9010])[0])
            lon = float(query_params.get("lon", [75.8573])[0])
            loc_name = query_params.get("name", [None])[0]
            weather_data = weather_engine.fetch_live_weather(lat, lon, loc_name)
            self._send_json(weather_data)
        elif path.startswith("/static/"):
            # Serve static files (CSS, JS, Samples)
            file_path = path.lstrip("/")
            if os.path.exists(file_path):
                self._serve_file(file_path)
            else:
                self.send_error(404, f"File Not Found: {file_path}")
        else:
            self.send_error(404, "Endpoint Not Found")

    def do_POST(self):
        parsed_url = urllib.parse.urlparse(self.path)
        path = parsed_url.path

        content_length = int(self.headers.get("Content-Length", 0))
        post_body = self.rfile.read(content_length)

        try:
            payload = json.loads(post_body.decode("utf-8")) if post_body else {}
        except Exception:
            payload = {}

        if path == "/api/diagnose":
            self._handle_diagnose(payload)
        elif path == "/api/simulate-weather":
            scenario = payload.get("scenario", "rainstorm_imminent")
            res = weather_engine.simulate_weather_scenario(scenario)
            self._send_json(res)
        else:
            self.send_error(404, "Endpoint Not Found")

    def _handle_diagnose(self, payload: dict):
        """Processes image + weather inputs and returns integrated advisory."""
        image_data = payload.get("image_data")
        crop_hint = payload.get("crop_hint")
        manual_disease = payload.get("manual_disease")
        lat = float(payload.get("lat", 30.9010))
        lon = float(payload.get("lon", 75.8573))
        loc_name = payload.get("location_name", "Farm Plot")
        farm_size = float(payload.get("farm_size_acres", 2.5))
        currency = payload.get("currency", "$")

        # 1. Computer Vision Leaf Pathology Diagnosis
        diagnosis = vision_engine.diagnose_image(
            image_data=image_data,
            crop_hint=crop_hint,
            manual_override_disease=manual_disease
        )

        # 2. Live Field Weather & Spray Safety Window
        weather = weather_engine.fetch_live_weather(lat, lon, loc_name)

        # 3. Comprehensive Climate Advisory & Action Plan
        advisory = advisory_engine.generate_comprehensive_advisory(
            diagnosis=diagnosis,
            weather=weather,
            farm_size_acres=farm_size,
            currency_symbol=currency
        )

        response = {
            "status": "success",
            "timestamp": "2026-08-11T10:45:00Z",
            "diagnosis": diagnosis,
            "weather": weather,
            "advisory": advisory,
        }
        self._send_json(response)

    def _serve_template(self, file_path: str):
        if not os.path.exists(file_path):
            self.send_error(404, f"Template {file_path} not found")
            return
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(content.encode("utf-8"))

    def _serve_file(self, file_path: str):
        content_type = "application/octet-stream"
        if file_path.endswith(".css"):
            content_type = "text/css"
        elif file_path.endswith(".js"):
            content_type = "application/javascript"
        elif file_path.endswith(".png"):
            content_type = "image/png"
        elif file_path.endswith(".jpg") or file_path.endswith(".jpeg"):
            content_type = "image/jpeg"
        elif file_path.endswith(".svg"):
            content_type = "image/svg+xml"
        elif file_path.endswith(".json"):
            content_type = "application/json"

        with open(file_path, "rb") as f:
            data = f.read()
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _send_json(self, data: Any):
        json_str = json.dumps(data, indent=2)
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json_str.encode("utf-8"))

def run_server(port: int = 8080):
    server_address = ("", port)
    httpd = HTTPServer(server_address, AgriRequestHandler)
    print(f"\n========================================================")
    print(f"🌱 AgriResilience AI Platform Started Successfully!")
    print(f"🚜 Web Dashboard: http://localhost:{port}")
    print(f"🌦️ Real-time Weather & AI Vision Engine Active")
    print(f"========================================================\n")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping AgriResilience AI Server...")
        httpd.server_close()

if __name__ == "__main__":
    port = 8080
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            pass
    run_server(port)
