# parcel-tracker: deliberately simple sample API for the Container Security course.
# (c) vinaylabs.com | Vinay | Licensed to enrolled Udemy students for personal study only | Not for redistribution. Intentionally NOT hardened.
from flask import Flask, jsonify, abort

app = Flask(__name__)

PARCELS = {
    "PT-1001": {"status": "in transit", "hub": "north depot"},
    "PT-1002": {"status": "out for delivery", "hub": "city centre"},
    "PT-1003": {"status": "delivered", "hub": "east depot"},
}


@app.get("/healthz")
def healthz():
    return jsonify(ok=True)


@app.get("/parcels")
def parcels():
    return jsonify(PARCELS)


@app.get("/parcels/<parcel_id>")
def parcel(parcel_id):
    if parcel_id not in PARCELS:
        abort(404)
    return jsonify({parcel_id: PARCELS[parcel_id]})


if __name__ == "__main__":
    # Listens on a high port and writes nothing outside /tmp.
    app.run(host="0.0.0.0", port=8080)
