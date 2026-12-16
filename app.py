from flask import Flask, jsonify, request, send_file
from database import save_calculation

app = Flask(__name__, static_folder='.', static_url_path='')

@app.route("/")
def home():
    return send_file('index.html')

@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.json

    appliance = data["appliance"]
    watt = float(data["watt"])
    hours = float(data["hours"])
    rate = float(data["rate"])

    daily_units = (watt * hours) / 1000
    monthly_units = daily_units * 30
    monthly_bill = monthly_units * rate

    save_calculation(
        appliance, watt, hours, rate,
        daily_units, monthly_units, monthly_bill
    )

    return jsonify({
        "daily_units": daily_units,
        "monthly_units": monthly_units,
        "monthly_bill": monthly_bill
    })

if __name__ == "__main__":
    app.run(debug=True)