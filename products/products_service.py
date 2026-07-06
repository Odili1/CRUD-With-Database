from sqlmodel import Session, select, update
from fastapi import HTTPException
from datetime import datetime

from models.products_model import Product
from lib.get_pagination import get_pagination
from .products_dto import ProductsDto, PaginatedResponseDto



def get_products_service(page: int, size: int, session: Session) -> PaginatedResponseDto:
    offset_number = (page - 1) * size
    print("OFFSET", offset_number)
    statement = select(Product)
    response = session.exec(statement).all()

    pagination_dict = get_pagination(Product, page, size, session)

    return {
        "data": response,
        "total_items": pagination_dict["total_items"],
        "total_pages": pagination_dict["total_pages"],
        "page_number": page,
        "page_size": size
    }



def get_products_by_id_service(id: int, session: Session) -> ProductsDto:
    result = session.get(Product, id)
    return result



def create_products_service(product_details: ProductsDto, session: Session) -> ProductsDto:
    new_product = Product(**product_details.model_dump())

    session.add(new_product)
    session.commit()
    session.refresh(new_product)

    return new_product



def update_products_service(id: int, product_details: ProductsDto, session: Session)-> str:
    product = session.get(Product, id)
    print("PRODUCTS: ", product)

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    product_update = {
        **product_details.model_dump(),
        "updatedAt": datetime.now()
    }
    statement = update(Product).where(product.id == id).values(**product_update)
    session.exec(statement)
    session.commit()

    return "Products Updated successfully"



def delete_products_service(id: int, session: Session) -> str:
    product = session.get(Product, id)

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    session.delete(product)
    session.commit()

    return "Product deleted successfully"
    