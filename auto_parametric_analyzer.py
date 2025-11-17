
from flask import Flask, request, render_template_string

app = Flask(__name__)

form_template = """
<!doctype html>
<title>Auto Parametric Code Analyzer</title>
<h2>Auto-Filled Parametric Code Analyzer</h2>
<form method=post>
  <label>Parametric Code (007 or 008):</label><br>
  <input type="text" name="code" value="007"><br><br>
  <label>Nmf2 Plasma Density:</label><br>
  <input type="number" step="any" name="nmf2" value="6.5"><br><br>
  <label>Electron Density:</label><br>
  <input type="number" step="any" name="electron_density" value="1000"><br><br>
  <label>KP Index:</label><br>
  <input type="number" step="any" name="kp_index" value="500"><br><br>
  <label>TECV Value:</label><br>
  <input type="number" step="any" name="tecv" value="1200"><br><br>
  <label>Color Index:</label><br>
  <input type="number" step="any" name="color_index" value="7"><br><br>
  <input type="submit" value="Analyze">
</form>
{% if message %}
<h3>Analysis Result:</h3>
<p>{{ message|safe }}</p>
{% endif %}
"""

@app.route('/', methods=['GET', 'POST'])
def analyze():
    message = ""
    if request.method == 'POST':
        code = request.form.get('code')
        try:
            nmf2 = float(request.form.get('nmf2', 0))
            electron_density = float(request.form.get('electron_density', 0))
            kp_index = float(request.form.get('kp_index', 0))
            tecv = float(request.form.get('tecv', 0))
            color_index = float(request.form.get('color_index', 0))
        except ValueError:
            message = "Please enter valid numeric values."
            return render_template_string(form_template, message=message)

        if code == "007":
            if 6 <= nmf2 <= 7:
                message += "Y007Y ORng for Nmf2 value x=6-7<br>"
            if 4 <= nmf2 <= 6:
                message += "Y007Y YEL for Nmf2 value x=4-6<br>"
            if 6 <= nmf2 <= 7 and 800 <= electron_density <= 1200:
                message += "Y00X7Y R for Nmf2 and electron density<br>"
            if 8 <= nmf2 <= 12 and 800 <= electron_density <= 1200 and 400 <= kp_index <= 600:
                message += "Y007Y RR for Nmf2, electron density, and KP index<br>"
            if 1000 <= tecv <= 1600:
                message += "TECV 008Y for TECV value<br>"
            if 40 <= kp_index <= 200 and 800 <= electron_density <= 1200:
                message += "Y007Y2RR for KP index and electron density<br>"

        elif code == "008":
            if 3 <= color_index <= 6:
                message += "Y008 YYel for light orange color index<br>"
            if 80 <= kp_index <= 200 and 200 <= tecv <= 600:
                message += "Y008 YYel with KP and TECV values<br>"
            if 7 <= color_index <= 8 and 200 <= tecv <= 600 and 80 <= kp_index <= 200:
                message += "Y008 YOrange for orange color index<br>"
            if 9 <= color_index <= 11 and 600 <= tecv <= 900 and 200 <= kp_index <= 500:
                message += "Y008 YRed for red color index<br>"
            if 12 <= color_index <= 13 and 900 <= tecv <= 1200 and 550 <= kp_index <= 600:
                message += "Y008 YRR for deep red color index<br>"
            if 14 <= color_index <= 16 and 950 <= tecv <= 1800 and 650 <= kp_index <= 800:
                message += "Y008 YRRR for cherry red color index<br>"
        else:
            message = "Invalid parametric code. Please enter 007 or 008."

    return render_template_string(form_template, message=message)

if __name__ == '__main__':
    app.run(port=5050, debug=True)
