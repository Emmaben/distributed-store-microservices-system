# app.py
from flask import Flask, render_template
from database import init_db, db
from services import price_bp, inventory_bp, finance_bp, reporting_bp
from models import Product, InventoryItem

def seed_data():
    """Seed initial products and inventory if database is empty."""
    if Product.query.count() == 0:
        # Create products
        p1 = Product(name="Hammer", price=9.99, offer="BOGOF")
        p2 = Product(name="Electric Drill", price=79.99, offer=None)
        p3 = Product(name="Paint Bucket (5L)", price=24.50, offer="3FOR2")

        db.session.add_all([p1, p2, p3])
        db.session.commit()

        # Create inventory entries
        inv1 = InventoryItem(product_id=p1.id, quantity=15)
        inv2 = InventoryItem(product_id=p2.id, quantity=4)   # low stock example
        inv3 = InventoryItem(product_id=p3.id, quantity=10)

        db.session.add_all([inv1, inv2, inv3])
        db.session.commit()

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///de_store.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Init database and create tables
    init_db(app)

    # Seed data once
    with app.app_context():
        seed_data()

    # Register service blueprints (SOA-style internal services)
    app.register_blueprint(price_bp)
    app.register_blueprint(inventory_bp)
    app.register_blueprint(finance_bp)
    app.register_blueprint(reporting_bp)

    # UI routes
    @app.route('/')
    def index():
        return render_template('index.html')

    @app.route('/prices')
    def prices_page():
        return render_template('prices.html')

    @app.route('/inventory')
    def inventory_page():
        return render_template('inventory.html')

    @app.route('/finance')
    def finance_page():
        return render_template('finance.html')

    @app.route('/reports')
    def reports_page():
        return render_template('reports.html')

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(port=5000, debug=True)
