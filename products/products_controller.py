from fastapi import APIRouter, Depends, Query
from sqlmodel import Session

from database.database import get_session
from .products_service import get_products_by_id_service, get_products_service, delete_products_service, create_products_service, update_products_service
from .products_dto import ProductsDto, PaginatedResponseDto, ProductResponseDto

product_router = APIRouter(tags=["products"])

@product_router.get("/", response_model=PaginatedResponseDto)
def get_products(
    page_number: int = Query(1, gt=0, description="Navigate the pages of search results"), 
    page_size: int = Query(10, gt=0, description="Number of products to be diplayed per page"),
    session: Session=Depends(get_session)
    ):
    response = get_products_service(page_number, page_size, session)
    
    return response



@product_router.get("/:id", response_model=ProductResponseDto)
def get_product_by_id(id: int, session: Session=Depends(get_session)):
    return get_products_by_id_service(id, session)



@product_router.post("/", response_model=ProductResponseDto)
def create_product(product_details: ProductsDto, session: Session=Depends(get_session)):
    return create_products_service(product_details, session)


@product_router.put("/:id", response_description="Product updated successfully")
def update_product(id: int, product_details: ProductsDto, session: Session=Depends(get_session)):
    response = update_products_service(id, product_details, session)
    return response


@product_router.delete("id", response_description="Product deleted successfully")
def delete_product(id: int, session: Session=Depends(get_session)) -> str:
    return delete_products_service(id, session)
