import requests
from app import app
from models import db, Product

url = "https://dummyjson.com/products"

response = requests.get(url)
data = response.json()

with app.app_context():
    # clear old data
    Product.query.delete()

    for item in data["products"]:
        product = Product(
            title=item["title"],
            description=item["description"],
            price=item["price"],
            image_url=item["thumbnail"]   # 👈 real image
        )
        db.session.add(product)

    db.session.commit()

print("✅ Products imported from DummyJSON!")