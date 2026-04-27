# services/inventory_service.py
from flask import Blueprint, jsonify, request
from database import db
from models import InventoryItem, Product

inventory_bp = Blueprint('inventory_service', __name__, url_prefix='/api/inventory')

LOW_STOCK_THRESHOLD = 5

@inventory_bp.route('/all', methods=['GET'])
def get_inventory():
    items = InventoryItem.query.all()
    data = []
    for item in items:
        data.append({
            "id": item.id,
            "product_id": item.product_id,
            "product_name": item.product.name,
            "quantity": item.quantity,
            "low_stock": item.quantity < LOW_STOCK_THRESHOLD
        })
    return jsonify(data), 200

@inventory_bp.route('/update', methods=['POST'])
def update_inventory():
    data = request.get_json()
    product_id = data['product_id']
    quantity = data['quantity']

    item = InventoryItem.query.filter_by(product_id=product_id).first()
    if not item:
        item = InventoryItem(product_id=product_id, quantity=quantity)
        db.session.add(item)
    else:
        item.quantity = quantity

    db.session.commit()
    return jsonify({"message": "Inventory updated"}), 200

@inventory_bp.route('/warnings', methods=['GET'])
def low_stock_warnings():
    items = InventoryItem.query.filter(InventoryItem.quantity < LOW_STOCK_THRESHOLD).all()
    warnings = [
        {
            "product_name": item.product.name,
            "quantity": item.quantity,
            "message": "Low stock – reorder required"
        }
        for item in items
    ]
    return jsonify(warnings), 200
