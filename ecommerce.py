from flask import Flask, render_template_string, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'dev-secret-key'

PRODUCTS = [
    {'id': 1, 'name': 'Widget', 'price': 9.99},
    {'id': 2, 'name': 'Gadget', 'price': 19.99},
    {'id': 3, 'name': 'Doodad', 'price': 4.99},
]

HOME_TEMPLATE = """
<h1>Store</h1>
<ul>
{% for p in products %}
<li>{{ p.name }} - ${{ p.price }} <a href="{{ url_for('add_to_cart', product_id=p.id) }}">Add to cart</a></li>
{% endfor %}
</ul>
<a href="{{ url_for('view_cart') }}">View cart</a>
"""

CART_TEMPLATE = """
<h1>Cart</h1>
{% if cart %}
<ul>
{% for item in cart %}
<li>{{ item.name }} - ${{ item.price }}</li>
{% endfor %}
</ul>
<p>Total: ${{ total }}</p>
<a href="{{ url_for('checkout') }}">Checkout</a>
{% else %}
<p>Your cart is empty.</p>
{% endif %}
<a href="{{ url_for('home') }}">Continue shopping</a>
"""

CHECKOUT_TEMPLATE = """
<h1>Checkout</h1>
<p>Thank you for your order of {{ items }} item(s), total ${{ total }}.</p>
<a href="{{ url_for('home') }}">Shop again</a>
"""

@app.route('/')
def home():
    return render_template_string(HOME_TEMPLATE, products=PRODUCTS)

@app.route('/cart/add/<int:product_id>')
def add_to_cart(product_id):
    product = next((p for p in PRODUCTS if p['id'] == product_id), None)
    if product:
        cart = session.get('cart', [])
        cart.append(product)
        session['cart'] = cart
    return redirect(url_for('view_cart'))

@app.route('/cart')
def view_cart():
    cart = session.get('cart', [])
    total = sum(item['price'] for item in cart)
    return render_template_string(CART_TEMPLATE, cart=cart, total=total)

@app.route('/checkout')
def checkout():
    cart = session.get('cart', [])
    total = sum(item['price'] for item in cart)
    return render_template_string(CHECKOUT_TEMPLATE, items=len(cart), total=total)

if __name__ == '__main__':
    app.run(debug=True)
