from flask import Flask, jsonify
import pandas as pd

app = Flask(__name__)

@app.route("/sales")
def sales():

    df = pd.read_csv("supermarket_live_data - super_market.csv")

    return jsonify(
        df.tail(100).to_dict(orient="records")
    )

app.run(host="0.0.0.0", port=5000)