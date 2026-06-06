
import pandas as pd

from predictor import predict
from predictor import df

from flask import render_template
from flask import Flask
from flask import jsonify
from flask import request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

college_df = pd.read_csv(
    "college_names.csv"
)


# =========================
# HOME
# =========================

@app.route("/")
def home():
    return render_template(
        "index.html"
    )

# =========================
# HEALTH
# =========================

@app.route("/api/health")
def health():

    return jsonify({
        "status": "ok",
        "records": len(df)
    })


# =========================
# COLLEGES
# =========================

@app.route("/api/colleges")
def colleges():

    return jsonify(
        college_df.to_dict(
            orient="records"
        )
    )


# =========================
# OPTIONS
# =========================

@app.route("/api/options")
def options():

    return jsonify({

        "categories": [
            "OC",
            "BC_A",
            "BC_B",
            "BC_C",
            "BC_D",
            "BC_E",
            "SC_I",
            "SC_II",
            "SC_III",
            "ST",
            "EWS"
        ],

        "genders": [
            "M",
            "F"
        ],

        "regions": [
            "OU",
            "UR"
        ],

        "quotas": [
            "NONE",
            "NCC",
            "CAP",
            "PHA",
            "PHH",
            "PHM",
            "PHO",
            "PHV",
            "SG"
        ],

        "preferred_branches": {

            "CSE_RELATED":
                "CSE, AI, AIML, Data Science, Cyber Security, IT",

            "ECE_RELATED":
                "ECE, ECM, VLSI, EIE, ETM",

            "EEE_RELATED":
                "Electrical Engineering",

            "MECHANICAL_RELATED":
                "Mechanical, Automobile, Mechatronics",

            "CIVIL_RELATED":
                "Civil, Geo Informatics",

            "CHEMICAL_RELATED":
                "Chemical Engineering",

            "MINING_RELATED":
                "Mining Engineering",

            "METALLURGY_RELATED":
                "Metallurgical Engineering",

            "BIOMEDICAL_RELATED":
                "Biomedical Engineering",

            "TEXTILE_RELATED":
                "Textile Engineering",

            "PHARMACY_RELATED":
                "B.Pharmacy"
        }
    })


# =========================
# PREDICT
# =========================

@app.route(
    "/api/predict",
    methods=["POST"]
)
def predictor_api():

    data = request.json

    rank = int(data["rank"])

    category = data["category"]

    gender = data["gender"]

    region = data["region"]

    preferred_branches = data[
        "preferred_branches"
    ]

    result = predict(
        rank=rank,
        category=category,
        gender=gender,
        region=region,
        preferred_branches=preferred_branches
    )

    results = result.to_dict(
        orient="records"
    )

    summary = {

        "total_results": len(results),

        "dream": len(
            result[
                result["prediction"]
                == "Dream"
            ]
        ),

        "target": len(
            result[
                result["prediction"]
                == "Target"
            ]
        ),

        "safe": len(
            result[
                result["prediction"]
                == "Safe"
            ]
        )
    }

    return jsonify({

        "summary": summary,

        "results": results
    })


# =========================
# RUN
# =========================

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )