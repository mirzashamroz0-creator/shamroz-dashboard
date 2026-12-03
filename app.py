"""Web interface for the calculator (Flask).

Run:
    pip install -r requirements.txt
    python app.py
Then open http://127.0.0.1:5000
"""

import os

from flask import Flask, jsonify, render_template, request

from calculator import CalculatorError, evaluate, format_result

app = Flask(__name__)

MAX_EXPRESSION_LENGTH = 200


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/calculate")
def calculate():
    data = request.get_json(silent=True) or {}
    expression = data.get("expression")
    ans = data.get("ans", 0)

    if not isinstance(expression, str) or not expression.strip():
        return jsonify(error="Please enter an expression"), 400
    if len(expression) > MAX_EXPRESSION_LENGTH:
        return jsonify(error="Expression is too long"), 400
    if isinstance(ans, bool) or not isinstance(ans, (int, float)):
        ans = 0

    try:
        result = evaluate(expression, {"ans": ans})
    except CalculatorError as exc:
        return jsonify(error=str(exc)), 400

    return jsonify(result=format_result(result), value=result)


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
