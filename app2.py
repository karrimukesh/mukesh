
from flask import Flask, jsonify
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
    <a href="/cart">View Cart / Add Rice</a><br><br>
    <a href="/order">Place Order</a>
    """

# View products
@app.route("/products")
def view_product():
    return jsonify(products)

# Add rice to cart
@app.route("/cart")
def add_cart():
    cart.append(products[0])
    return jsonify({
        "message": "Rice added to cart",
        "cart": cart
    })

# Place order
@app.route("/order")
def place_order():

    if not cart:
        return jsonify({"message": "Cart is empty"})

    total = sum(item["price"] for item in cart)

    order = {
        "order_id": len(orders) + 1,
        "total": total,
        "status": "Order confirmed"
    }

    orders.append(order)
    cart.clear()

    return jsonify(order)

# Run application
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )

