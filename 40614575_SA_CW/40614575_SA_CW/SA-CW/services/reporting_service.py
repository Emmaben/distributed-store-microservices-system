# services/reporting_service.py
from flask import Blueprint, jsonify
from models import Purchase, Product
from sqlalchemy import func
from database import db

reporting_bp = Blueprint('reporting_service', __name__, url_prefix='/api/report')

@reporting_bp.route('/performance', methods=['GET'])
def performance_report():
    # total sales, total revenue, top-selling product
    total_sales = db.session.query(func.sum(Purchase.quantity)).scalar() or 0
    total_revenue = db.session.query(func.sum(Purchase.total_price)).scalar() or 0.0

    top_product = db.session.query(
        Product.name,
        func.sum(Purchase.quantity).label('qty')
    ).join(Purchase.product).group_by(Product.name).order_by(func.sum(Purchase.quantity).desc()).first()

    return jsonify({
        "total_sales": int(total_sales),
        "total_revenue": float(total_revenue),
        "top_product": top_product[0] if top_product else None,
        "top_product_quantity": int(top_product[1]) if top_product else 0
    }), 200
