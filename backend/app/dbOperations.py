from .database import db
import pandas as pd
import numpy as np

withdraw_collection = db["withdrawals"]

def add_single_transaction(val):
    try:
        val["date"] = str(val["date"])
        result = withdraw_collection.insert_one(val)
        return {
            "message":"Insert success",
            "id": str(result.inserted_id)
            }
    except Exception as e:
        print(f"Error inserting transaction: {e}")


def add_multiple_transactions(val):
    try:
        result = withdraw_collection.insert_many(val)
        return result.inserted_ids
    except Exception as e:
        print(f"Error inserting transaction: {e}")


def show_all_withdrawals():
    try:
        withdrawals = []
        for x in withdraw_collection.find({},{"date":1,"_id":0,"Amount":1}):
            withdrawals.append({
                "date": x["date"],
                "Amount": int(x["Amount"])
            })

        return withdrawals
    except Exception as e:
        print(e)

def total_withdrawals():
    try:
        pipeline = [
            {"$group":{"_id":None,"total":{"$sum":"$Amount"}}}
        ]
        result = list(withdraw_collection.aggregate(pipeline))
        totalAmount = result[0]["total"]
        return {"message":f"Total of transactions are : Rs. {totalAmount}"}
    except Exception as e:
        print(e)