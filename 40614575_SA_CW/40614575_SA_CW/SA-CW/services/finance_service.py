# services/finance_service.py
from flask import Blueprint, request, jsonify
from database import db
from models import FinanceApplication
import requests

finance_bp = Blueprint('finance_service', __name__, url_prefix='/api/finance')

EXTERNAL_API_URL = "http://127.0.0.1:5001/external/finance/approve"

@finance_bp.route('/apply', methods=['POST'])
def apply_finance():
    data = request.get_json()
    app_record = FinanceApplication(
        customer_name=data['customer_name'],
        amount=data['amount']
    )
    db.session.add(app_record)
    db.session.commit()

    # Call external finance system
    payload = {
        "application_id": app_record.id,
        "customer_name": app_record.customer_name,
        "amount": app_record.amount
    }
    resp = requests.post(EXTERNAL_API_URL, json=payload)
    ext_data = resp.json()

    app_record.status = ext_data['status']
    db.session.commit()

    return jsonify({
        "application_id": app_record.id,
        "status": app_record.status,
        "provider_ref": ext_data['reference']
    }), 200

@finance_bp.route('/all', methods=['GET'])
def all_finance_apps():
    apps = FinanceApplication.query.all()
    data = [
        {
            "id": a.id,
            "customer_name": a.customer_name,
            "amount": a.amount,
            "status": a.status,
            "created_at": a.created_at.isoformat()
        }
        for a in apps
    ]
    return jsonify(data), 200
