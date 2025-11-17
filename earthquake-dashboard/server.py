from flask import Flask, request, jsonify, render_template, send_file
from datetime import datetime
import csv
import os

app = Flask(__name__)
data_log = []

def log_to_csv(entry, filename='sensor_log.csv'):
    file_exists = os.path.isfile(filename)
    with open(filename, 'a', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=entry.keys())
        if not file_exists:
            writer.writeheader()
        writer.writerow(entry)

@app.route('/')
def index():
    return render_template('dashboard.html')

@app.route('/submit_sensor', methods=['POST'])
def receive_sensor():
    data = request.json
    nmf2 = float(data['nmf2'])
    thermal = float(data['thermal'])
    magnet_z = int(data['magnet_z'])
    radon = float(data['radon'])

    def nmf2_alert(val): return "Y007RRR" if val >= 12 else "Y007RR" if val >= 8 else "Y007OR" if val >= 6 else "Y007Y"
    def thermal_alert(val): return "Y011RRR" if val >= 1000 else "Y011RR" if val >= 900 else "Y011OR" if val >= 700 else "Y011Y"
    def magnet_alert(val): return "Y009RRR" if val >= 255 else "Y009RR" if val >= 250 else "Y009OR" if val >= 240 else "Y009Y"
    def radon_alert(val): return "Y010RRR" if val >= 265 else "Y010RR" if val >= 250 else "Y010OR" if val >= 200 else "Y010Y"

    alert_data = {
        "nmf2": nmf2, "thermal": thermal, "magnet_z": magnet_z, "radon": radon,
        "alert_nmf2": nmf2_alert(nmf2),
        "alert_thermal": thermal_alert(thermal),
        "alert_magnet": magnet_alert(magnet_z),
        "alert_radon": radon_alert(radon),
        "username": data.get("username", "unknown"),
        "timestamp": data.get("timestamp", datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
    }

    data_log.append(alert_data)
    log_to_csv(alert_data)
    return jsonify(alert_data)

@app.route('/data')
def send_data():
    return jsonify(data_log[-100:])

@app.route('/download_csv')
def download_csv():
    return send_file("sensor_log.csv", as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
