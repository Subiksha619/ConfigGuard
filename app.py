from flask import Flask, jsonify, request, send_from_directory
from validator import validate_config

app = Flask(__name__)


@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/validate", methods=["POST"])
def validate():
    try:
        config = request.get_json()

        if not config:
            return jsonify({
                "valid": False,
                "errors": ["Configuration data is missing"],
                "warnings": []
            }), 400

        result = validate_config(config)

        return jsonify(result)

    except Exception as error:
        return jsonify({
            "valid": False,
            "errors": [str(error)],
            "warnings": []
        }), 500


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "ConfigGuard"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)