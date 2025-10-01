from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Products(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[float]=None
    stock_quantity: Optional[int]=None
    category_id: Optional[int]=None


class ReadProducts(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[float]=None
    stock_quantity: Optional[int]=None
    category_id: Optional[int]=None
    class Config:
        from_attributes = True


class Customers(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    contact_details: Optional[str]=None


class ReadCustomers(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    contact_details: Optional[str]=None
    class Config:
        from_attributes = True


class Orders(BaseModel):
    customer_id: Optional[int]=None
    order_date: Optional[Any]=None
    total_amount: Optional[float]=None


class ReadOrders(BaseModel):
    customer_id: Optional[int]=None
    order_date: Optional[Any]=None
    total_amount: Optional[float]=None
    class Config:
        from_attributes = True


class OrderItems(BaseModel):
    order_id: Optional[int]=None
    product_id: Optional[int]=None
    quantity: Optional[int]=None
    price_at_time: Optional[float]=None


class ReadOrderItems(BaseModel):
    order_id: Optional[int]=None
    product_id: Optional[int]=None
    quantity: Optional[int]=None
    price_at_time: Optional[float]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    name: Optional[str]=None


class ReadCategories(BaseModel):
    name: Optional[str]=None
    class Config:
        from_attributes = True




class PostProducts(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[Any]=None
    stock_quantity: Optional[int]=None
    category_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutProductsProductId(BaseModel):
    product_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    price: Optional[Any]=None
    stock_quantity: Optional[int]=None
    category_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostCustomers(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    contact_details: Optional[str]=None

    class Config:
        from_attributes = True



class PutCustomersCustomerId(BaseModel):
    customer_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    contact_details: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrderItemsOrderItemId(BaseModel):
    order_item_id: Optional[int]=None
    order_id: Optional[int]=None
    product_id: Optional[int]=None
    quantity: Optional[int]=None
    price_at_time: Optional[Any]=None

    class Config:
        from_attributes = True



class PutCategoriesCategoryId(BaseModel):
    category_id: Optional[int]=None
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrders(BaseModel):
    customer_id: Optional[int]=None
    order_date: Optional[str]=None
    total_amount: Optional[Any]=None

    class Config:
        from_attributes = True



class PutOrdersOrderId(BaseModel):
    order_id: Optional[int]=None
    customer_id: Optional[int]=None
    order_date: Optional[str]=None
    total_amount: Optional[Any]=None

    class Config:
        from_attributes = True



class PostOrderItems(BaseModel):
    order_id: Optional[int]=None
    product_id: Optional[int]=None
    quantity: Optional[int]=None
    price_at_time: Optional[Any]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    name: Optional[str]=None

    class Config:
        from_attributes = True

