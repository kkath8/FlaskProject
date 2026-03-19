from flask import Flask, render_template, request, redirect, session, url_for

app = Flask(__name__)
app.secret_key = 'secret123'

USER = {"username": "user", "password": "1234"}

products = [
    {"name": "Polo Shirt", "price": 699, "image": "shirt.jpg"},
    {"name": "Shoes", "price": 999, "image": "shoes.jpg"},
    {"name": "Jacket", "price": 1200, "image": "jacket.jpg"},
    {"name": "Classic Shirt", "price": 1100, "image": "shirt2.jpg"}
]

# LOGIN FIRST PAGE
@app.route('/')
def index():
    return redirect(url_for('login'))

# LOGIN PAGE
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        if request.form['username'] == USER['username'] and request.form['password'] == USER['password']:
            session['user'] = request.form['username']
            return redirect(url_for('home'))
        return render_template('login.html', error="Invalid login")

    return render_template('login.html')

# HOMEPAGE
@app.route('/home')
def home():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('home.html')

# PRODUCTS' PAGE
@app.route('/products')
def product_list():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('products.html', items=products)

# ADD TO CART
@app.route('/add/<name>')
def add(name):
    if 'cart' not in session:
        session['cart'] = []

    for p in products:
        if p['name'] == name:
            session['cart'].append(p)

    return redirect(url_for('cart'))

# CART PAGE
@app.route('/cart')
def cart():
    return render_template('cart.html', items=session.get('cart', []))

# REMOVE ITEM
@app.route('/remove/<name>')
def remove(name):
    if 'cart' in session:
        session['cart'] = [item for item in session['cart'] if item['name'] != name]
    return redirect(url_for('cart'))

# LOGOUT 
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
