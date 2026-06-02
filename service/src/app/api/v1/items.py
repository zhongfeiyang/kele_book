from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_active_user
from app.crud.crud_item import create_item, delete_item, get_item, get_items, get_items_by_owner, update_item
from app.db.models.item import Item
from app.db.models.user import User
from app.db.session import get_db
from app.schemas.item import ItemCreate, ItemUpdate, Item as ItemSchema

router = APIRouter()


@router.post("/items/", response_model=ItemSchema, status_code=status.HTTP_201_CREATED)
async def create_item_endpoint(
    item: ItemCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    return create_item(db=db, item=item, user=current_user)


@router.get("/items/", response_model=List[ItemSchema])
async def read_items(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    items = get_items(db, skip=skip, limit=limit)
    return items


@router.get("/items/me", response_model=List[ItemSchema])
async def read_my_items(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    items = get_items_by_owner(db, owner_id=current_user.id, skip=skip, limit=limit)
    return items


@router.get("/items/{item_id}", response_model=ItemSchema)
async def read_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    db_item = get_item(db, item_id=item_id)
    if db_item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    return db_item


@router.put("/items/{item_id}", response_model=ItemSchema)
async def update_item_endpoint(
    item_id: int,
    item_update: ItemUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    db_item = get_item(db, item_id=item_id)
    if db_item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    if db_item.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this item"
        )
    return update_item(db=db, db_item=db_item, item_update=item_update)


@router.delete("/items/{item_id}", response_model=ItemSchema)
async def delete_item_endpoint(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    db_item = get_item(db, item_id=item_id)
    if db_item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    if db_item.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this item"
        )
    return delete_item(db, item_id=item_id)