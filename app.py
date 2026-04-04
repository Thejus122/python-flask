from flask import Flask, render_template, session, redirect, url_for
from models import db, Product

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.secret_key = "secret123"   # 🔥 REQUIRED for cart
db.init_app(app)

# 🏠 HOME
@app.route("/")
def home():
    products = Product.query.all()
    return render_template("home.html", products=products)

# 📦 PRODUCTS
@app.route("/products")
def products():
    products = Product.query.all()
    return render_template("products.html", products=products)

# ℹ️ ABOUT
@app.route("/about")
def about():
    return render_template("about.html")

# 📞 CONTACT
@app.route("/contact")
def contact():
    return render_template("contact.html")

# 🛒 ADD TO CART (THIS WAS MISSING ❌)
@app.route("/add_to_cart/<int:id>", methods=["POST"])
def add_to_cart(id):
    if "cart" not in session:
        session["cart"] = []

    session["cart"].append(id)
    session.modified = True

    return redirect(url_for("products"))

# 🛒 VIEW CART
@app.route("/cart")
def cart():
    cart_items = []
    total = 0

    if "cart" in session:
        for id in session["cart"]:
            product = Product.query.get(id)
            if product:
                cart_items.append(product)
                total += product.price

    return render_template("cart.html", cart_items=cart_items, total=total)

# ❌ REMOVE ITEM
@app.route("/remove_from_cart/<int:id>")
def remove_from_cart(id):
    if "cart" in session:
        if id in session["cart"]:
            session["cart"].remove(id)
            session.modified = True

    return redirect(url_for("cart"))

# 🧱 CREATE DB
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)