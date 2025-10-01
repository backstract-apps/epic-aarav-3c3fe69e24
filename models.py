from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Products(Base):
    __tablename__ = 'products'
    product_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    price = Column(Float, primary_key=False )
    stock_quantity = Column(Integer, primary_key=False )
    category_id = Column(Integer, primary_key=False )


class Customers(Base):
    __tablename__ = 'customers'
    customer_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    address = Column(String, primary_key=False )
    contact_details = Column(String, primary_key=False )


class Orders(Base):
    __tablename__ = 'orders'
    order_id = Column(Integer, primary_key=True, autoincrement=True )
    customer_id = Column(Integer, primary_key=False )
    order_date = Column(String, primary_key=False )
    total_amount = Column(Float, primary_key=False )


class OrderItems(Base):
    __tablename__ = 'order_items'
    order_item_id = Column(Integer, primary_key=True, autoincrement=True )
    order_id = Column(Integer, primary_key=False )
    product_id = Column(Integer, primary_key=False )
    quantity = Column(Integer, primary_key=False )
    price_at_time = Column(Float, primary_key=False )


class Categories(Base):
    __tablename__ = 'categories'
    category_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )


