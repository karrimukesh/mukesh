from flask import Flask, jsonify
import os

app = Flask(_name_)

# Grocery products
products = [
	{"id":1, "name": "rice","price": 60},
	{"id":2, "name": "milk","price": 30},
	{"id":3, "name": "suger","price": 45},
	{"id":4, "name": "tomatoes","price": 40},
	{"id":5, "name": "potatoes","price": 35},
]

cart = []
orders = []

#Home page
@app.route("/")
def home():
    return """
    <h1>ONLINE GROCERY DELIVERY</h1>
    <h2>welcome to grocery store</h2>
    <p>Python Flask Cloud Application</p>
    <a href="/products">view products</a><br><br>
    <a href="/cart">view cart</a><br><br>
    <a href="/orders">place order</a>
    """
# View products
@app.route("/products")
def view_product():
    return jsonify(products)

# add rice to cart
@app.route("/cart")
def add_cart():
    cart.append(products[0])
    return jsonify({"message":"rice added to cart","cart":cart})

#place order
@app.route("/order")
def place_order():

    if not cart:
       return jsonify({"message":"cart is empty"})
    total = sum(item["price"]for item in cart)
    order = {"order_id":len(orders) +1,
    "total":total,
    "status":"Order confirmed"

   }

   orders.append(order)
   cart.clear()
   
   return jsonify(order)



#Run application
if_name_=="_main_":
   app.run(
       host="0.0.0.0",
       port=int(os.environ.get("PORT",5000))
       )

