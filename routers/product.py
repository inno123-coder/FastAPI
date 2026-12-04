# product.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from schemas import ProductCreate, ProductUpdate, ProductResponse

from services import product_service

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.get("/", response_model=list[ProductResponse])
def get_products(
    db: Session = Depends(get_db)
):
    return product_service.get_all_product(db)


@router.get("/{product_id}", response_model=ProductResponse)
def get_product(
    product_id : int,
    db: Session = Depends(get_db)
):
    product = product_service.get_product_by_id(db, product_id)
    
    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )
    return product

@router.post("/", response_model=ProductResponse)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):
    return product_service.create_product(db, product)


@router.put("/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: int,
    product: ProductCreate,
    db: Session = Depends(get_db)
):
    db_product = product_service.update_product(db, product_id, product)
    if db_product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )
    return db_product


@router.patch("/{product_id}", response_model=ProductResponse)
def partial_update_product(
    product_id: int,
    product: ProductUpdate,
    db: Session = Depends(get_db)
):
    db_product = product_service.partial_update(db, product_id, product)
    if db_product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )
    return db_product


@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    deleted = product_service.delete_product(db, product_id)
    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )
    return {"Message": "Product deleted successfully"}

