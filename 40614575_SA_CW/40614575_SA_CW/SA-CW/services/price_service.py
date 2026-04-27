# services/price_service.py
from flask import Blueprint, request, jsonify
from database import db
from models import Product

price_bp = Blueprint('price_service', __name__, url_prefix='/api/price')

@price_bp.route('/all', methods=['GET'])
def get_all_prices():
    products = Product.query.all()
    data = [
        {"id": p.id, "name": p.name, "price": p.price, "offer": p.offer}
        for p in products
    ]
    return jsonify(data), 200

@price_bp.route('/<int:product_id>', methods=['GET'])
def get_price(product_id):
    product = Product.query.get_or_404(product_id)
    return jsonify({
        "id": product.id,
        "name": product.name,
        "price": product.price,
        "offer": product.offer
    }), 200

@price_bp.route('/', methods=['POST'])
def create_or_update_price():
    data = request.get_json()
    product_id = data.get('id')
    name = data['name']
    price = data['price']
    offer = data.get('offer')

    if product_id:
        product = Product.query.get_or_404(product_id)
        product.name = name
        product.price = price
        product.offer = offer
    else:
        product = Product(name=name, price=price, offer=offer)
        db.session.add(product)

    db.session.commit()
    return jsonify({"message": "Price saved successfully", "product_id": product.id}), 201
