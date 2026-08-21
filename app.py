"""
Flask Live Web Application
Secure Network Asset Inventory & System Information Scanner
"""

import os
import json
from datetime import datetime
from flask import Flask, render_template, jsonify, send_file, request

from scanner.core import collect_system_summary
from scanner.network import collect_network_inventory
from scanner.exporter import (
    export_to_json,
    export_to_txt,
    export_to_csv,
    export_to_markdown,
    export_to_html
)

app = Flask(__name__)

REPORTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample_reports")
os.makedirs(REPORTS_DIR, exist_ok=True)

def perform_full_scan():
    """Executes a full live audit and saves all report formats."""
    scan_data = {
        "metadata": {
            "scanner": "Secure Network Asset Inventory Scanner (Web Edition)",
            "version": "1.0.0",
            "scan_timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "auditor": "Security Analyst (Live Web GUI)"
        },
        "system": collect_system_summary(),
        "network": collect_network_inventory()
    }
    
    # Save static latest reports for instant download
    export_to_json(scan_data, os.path.join(REPORTS_DIR, "sample_inventory.json"))
    export_to_txt(scan_data, os.path.join(REPORTS_DIR, "sample_inventory.txt"))
    export_to_csv(scan_data, os.path.join(REPORTS_DIR, "sample_inventory.csv"))
    export_to_markdown(scan_data, os.path.join(REPORTS_DIR, "sample_inventory.md"))
    export_to_html(scan_data, os.path.join(REPORTS_DIR, "sample_inventory.html"))

    return scan_data

@app.route("/")
def index():
    """Serves the live interactive dashboard."""
    return render_template("index.html")

@app.route("/api/scan", methods=["GET", "POST"])
def api_scan():
    """API endpoint to trigger a real-time system & network audit."""
    data = perform_full_scan()
    return jsonify(data)

@app.route("/api/download/<fmt>")
def download_report(fmt):
    """API endpoint to download report files in specified format."""
    fmt = fmt.lower()
    mapping = {
        "json": "sample_inventory.json",
        "txt": "sample_inventory.txt",
        "csv": "sample_inventory.csv",
        "md": "sample_inventory.md",
        "html": "sample_inventory.html"
    }
    filename = mapping.get(fmt)
    if not filename:
        return jsonify({"error": "Invalid format"}), 400
    
    filepath = os.path.join(REPORTS_DIR, filename)
    if not os.path.exists(filepath):
        perform_full_scan()
    
    return send_file(filepath, as_attachment=True, download_name=filename)

if __name__ == "__main__":
    print("[+] Starting Secure Network Asset Inventory Web Application...")
    print("[+] Live URL: http://127.0.0.1:5000")
    app.run(host="127.0.0.1", port=5000, debug=False)
