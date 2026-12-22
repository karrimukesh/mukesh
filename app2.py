
from flask import Flask, jsonify, request
import os

app = Flask(__name__)

# Grocery products
products = [
    {"id": 1, "name": "rice", "price": 60},
    {"id": 2, "name": "milk", "price": 30},
    {"id": 3, "name": "sugar", "price": 45},
    {"id": 4, "name": "tomatoes", "price": 40},
    {"id": 5, "name": "potatoes", "price": 35},
]

cart = []
orders = []

# Home page
@app.route("/")
def home():
    return """
    <h1>ONLINE GROCERY DELIVERY</h1>
    <h2>Welcome to grocery store</h2>
    <p>Python Flask Cloud Application</p>
    <a href="/products">View Products</a><br><br>
    <a href="/cart">View Cart</a><br><br>
    <a href="/order">View Orders</a>
    """

# View products
@app.route("/products", methods=["GET"])
def view_products():
    return jsonify(products)

# Add product to cart
@app.route("/cart", methods=["POST"])
def add_cart():
    data = request.get_json(silent=True) or {}
    product_id = data.get("product_id")

    product = next(
        (p for p in products if p["id"] == product_id),
        None
    )

    if product is None:
        return jsonify({"message": "Product not found"}), 404

    cart.append(product)

    return jsonify({
        "message": product["name"] + " added to cart",
        "cart": cart
    }), 200

# View cart
@app.route("/cart", methods=["GET"])
def view_cart():
    total = sum(item["price"] for item in cart)

    return jsonify({
        "cart": cart,
        "total": total
    })

# Place order
@app.route("/order", methods=["POST"])
def place_order():

    if not cart:
        return jsonify({"message": "Cart is empty"}), 400

    total = sum(item["price"] for item in cart)

    order = {
        "order_id": len(orders) + 1,
        "items": cart.copy(),
        "total": total,
        "status": "Order confirmed"
    }

    orders.append(order)
    cart.clear()

    return jsonify(order), 201

# View all orders
@app.route("/orders", methods=["GET"])
def view_orders():
    return jsonify(orders)

# Run application
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )
