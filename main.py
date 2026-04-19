from fastapi import FastAPI, Depends
from database import engine, Base, get_db
from sqlalchemy.orm import Session
import database_models
from database_models import Products

# Creates tables in MySQL
Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def greet():
    return "welcome to telisco tra"

# ✅ Get all products from DB
@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    return db.query(Products).all()

# ✅ Get single product by id from DB
@app.get("/product/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    product = db.query(Products).filter(Products.id == id).first()
    if product is None:
        return {"message": "Product not found"}
    return product

# ✅ Create product in DB
@app.post("/create")
def create_product(
    name: str,
    description: str,
    price: float,
    db: Session = Depends(get_db)
):
    new_product = Products(name=name, description=description, price=price)
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

# ✅ Update product in DB
@app.put("/update/{id}")
def update_product(
    id: int,
    name: str,
    description: str,
    price: float,
    db: Session = Depends(get_db)
):
    product = db.query(Products).filter(Products.id == id).first()
    if product is None:
        return {"message": "Product not found"}
    product.name = name
    product.description = description
    product.price = price
    db.commit()
    db.refresh(product)
    return product

# ✅ Delete product from DB
@app.delete("/delete/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    product = db.query(Products).filter(Products.id == id).first()
    if product is None:
        return {"message": "Product not found"}
    db.delete(product)
    db.commit()
    return {"message": f"Product {id} deleted successfully"}