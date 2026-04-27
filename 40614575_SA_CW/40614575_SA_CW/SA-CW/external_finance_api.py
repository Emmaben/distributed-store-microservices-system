# external_finance_api.py
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/external/finance/approve', methods=['POST'])
def external_approve():
    data = request.get_json()
    amount = data.get('amount', 0)
    # Very dumb rule: approve if amount <= 2000
    status = "APPROVED" if amount <= 2000 else "REJECTED"
    return jsonify({
        "status": status,
        "provider": "Enabling Finance",
        "reference": "EN-" + str(data.get('application_id', 'NA'))
    }), 200

if __name__ == '__main__':
    app.run(port=5001, debug=True)
