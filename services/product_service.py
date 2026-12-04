# product_service.py

from sqlalchemy.orm import Session
from models import Product
from schemas import ProductCreate, ProductUpdate


def get_all_product(db: Session):
    return db.query(Product).all()


def get_product_by_id(db: Session, product_id: int):
    return db.query(Product).filter(
        Product.id == product_id
        ).first()

def create_product(db: Session, product: ProductCreate):
    new_product = Product(**product.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

def update_product(db: Session, product_id :int, product: ProductCreate):
    db_product = get_product_by_id(db, product_id)

    if db_product is None:
        return None

    for key, value in product.model_dump().items():
        setattr(db_product, key, value)

    db.commit()
    db.refresh(db_product)

    return db_product

def partial_update(db: Session, product_id: int, product: ProductUpdate):
    db_product = get_product_by_id(db, product_id)

    if db_product is None:
        return None

    update_data = product.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_product, key, value)

    db.commit()
    db.refresh(db_product)
    return db_product

def delete_product(db: Session, product_id: int):
    db_product = get_product_by_id(db, product_id)

    if db_product is None:
        return False
    db.delete(db_product)
    db.commit()
    return True

