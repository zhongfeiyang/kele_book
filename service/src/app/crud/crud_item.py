from typing import Optional

from sqlalchemy.orm import Session

from app.db.models.item import Item
from app.db.models.user import User
from app.schemas.item import ItemCreate, ItemUpdate


def get_item(db: Session, item_id: int) -> Optional[Item]:
    return db.query(Item).filter(Item.id == item_id).first()


def get_items(db: Session, skip: int = 0, limit: int = 100) -> list[Item]:
    return db.query(Item).offset(skip).limit(limit).all()


def get_items_by_owner(db: Session, owner_id: int, skip: int = 0, limit: int = 100) -> list[Item]:
    return db.query(Item).filter(Item.owner_id == owner_id).offset(skip).limit(limit).all()


def create_item(db: Session, item: ItemCreate, user: User) -> Item:
    db_item = Item(
        title=item.title,
        description=item.description,
        owner_id=user.id
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


def update_item(db: Session, db_item: Item, item_update: ItemUpdate) -> Item:
    if item_update.title:
        db_item.title = item_update.title
    if item_update.description:
        db_item.description = item_update.description
    db.commit()
    db.refresh(db_item)
    return db_item


def delete_item(db: Session, item_id: int) -> Optional[Item]:
    db_item = get_item(db, item_id)
    if db_item:
        db.delete(db_item)
        db.commit()
    return db_item