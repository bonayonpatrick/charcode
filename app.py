from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

OFFSET = 0
NUMCHR = 128


def encode(s: str) -> int:
    bn = 0
    for ch in s:
        bn = bn * NUMCHR + (ord(ch) - OFFSET)
    return bn


def decode(num: int) -> str:
    if num < 0:
        raise ValueError("Number must be non-negative.")
    chars = []
    while num:
        num, rem = divmod(num, NUMCHR)
        chars.append(chr(rem + OFFSET))
    return "".join(reversed(chars))


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/encode", methods=["POST"])
def api_encode():
    data = request.get_json(silent=True) or {}
    text = data.get("text", "")
    if not isinstance(text, str):
        return jsonify(error="Input must be a string."), 400
    try:
        # Send back as a STRING so JS never touches it as a float.
        return jsonify(result=str(encode(text)))
    except Exception as e:
        return jsonify(error=str(e)), 400


@app.route("/api/decode", methods=["POST"])
def api_decode():
    data = request.get_json(silent=True) or {}
    raw = data.get("number", "")
    if raw == "" or raw is None:
        return jsonify(error="Please enter a number."), 400
    try:
        # Accept string (or int); Python int() is arbitrary precision.
        number = int(str(raw).strip())
    except (ValueError, TypeError):
        return jsonify(error="Not a valid integer."), 400
    try:
        return jsonify(result=decode(number))
    except ValueError as e:
        return jsonify(error=str(e)), 400


if __name__ == "__main__":
    import os
    app.run(host=os.environ.get("HOST", "127.0.0.1"), port=int(os.environ.get("PORT", 5000)))