from app import app
from models import db, Product

with app.app_context():
    Product.query.delete()

    for i in range(1, 9):
        db.session.add(Product(
            title=f"Product {i}",
            description="Best quality product",
            price=999*i,
            image_url="https://picsum.photos/300"
        ))

    db.session.commit()

print("Done")