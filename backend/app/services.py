from fastapi import APIRouter
from pydantic import BaseModel
from datetime import date
from .dbOperations import add_single_transaction,add_multiple_transactions,show_all_withdrawals,total_withdrawals


router = APIRouter(prefix="/transaction",tags=["Transaction"])
class Transaction(BaseModel):
    Amount:float
    date:date



@router.get("/items")
def get_items():
    return {"message":"Items receieved"}

@router.post("/add")
def add_transaction(transaction:Transaction):
    return add_single_transaction(transaction.dict())

@router.get("/showAll")
def show_all_transaction():
    return show_all_withdrawals()

@router.get("/showTotal")
def show_total_Amount():
    return total_withdrawals()