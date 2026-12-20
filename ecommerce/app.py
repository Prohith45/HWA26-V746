from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "dev-secret-key-change-me"

PRODUCTS = [
    {"id": 1, "name": "Wireless Mouse", "price": 25.00, "description": "Ergonomic 2.4GHz wireless mouse."},
    {"id": 2, "name": "Mechanical Keyboard", "price": 85.00, "description": "Brown switches, RGB backlight."},
    {"id": 3, "name": "USB-C Hub", "price": 45.00, "description": "7-in-1 hub with HDMI and SD card reader."},
    {"id": 4, "name": "Noise-Cancelling Headphones", "price": 120.00, "description": "Over-ear ANC headphones, 30h battery."},
    {"id": 5, "name": "Webcam 1080p", "description": "Full HD webcam with built-in mic.", "price": 60.00},
]


def get_cart():
    return session.setdefault("cart", {})


@app.route("/")
def index():
    return render_template("index.html", products=PRODUCTS)


@app.route("/product/<int:product_id>")
def product(product_id):
    product = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if product is None:
        return "Product not found", 404
    return render_template("product.html", product=product)


@app.route("/cart/add", methods=["POST"])
def cart_add():
    product_id = str(request.form.get("product_id"))
    quantity = int(request.form.get("quantity", 1))
    cart = get_cart()
    cart[product_id] = cart.get(product_id, 0) + quantity
    session.modified = True
    return redirect(url_for("cart_view"))


@app.route("/cart")
def cart_view():
    cart = get_cart()
    items = []
    total = 0.0
    for product_id, quantity in cart.items():
        product = next((p for p in PRODUCTS if p["id"] == int(product_id)), None)
        if product:
            items.append({"product": product, "quantity": quantity})
            total += product["price"] * quantity
    return render_template("cart.html", items=items, total=total)


@app.route("/cart/remove/<int:product_id>")
def cart_remove(product_id):
    cart = get_cart()
    cart.pop(str(product_id), None)
    session.modified = True
    return redirect(url_for("cart_view"))


@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    cart = get_cart()
    items = []
    total = 0.0
    for product_id, quantity in cart.items():
        product = next((p for p in PRODUCTS if p["id"] == int(product_id)), None)
        if product:
            items.append({"product": product, "quantity": quantity})
            total += product["price"] * quantity

    if request.method == "POST":
        name = request.form.get("name", "Customer")
        session["cart"] = {}
        session.modified = True
        return render_template("checkout_success.html", name=name, items=items, total=total)

    return render_template("checkout.html", items=items, total=total)


if __name__ == "__main__":
    app.run(debug=True)
