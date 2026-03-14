import time
from datetime import datetime
from random import randint
from database import client, transaction


# TRANSACTION DATABASE
# transaction = {}

# RECORD TRANSACTION
def record_transaction(user_id, action, amount, machan="none"):
    date = datetime.today().date()
    # time = datetime.time().now()

    transaction_id =  f'DX{randint(1000000, 9999999)}'

    data = {
        "action": action,
        "machan": machan,
        "transaction_id": transaction_id,
        "amount": amount
    }

    if user_id not in transaction:
        transaction[user_id] = {}

    transaction[user_id][date] = data
    transaction_id = transaction[user_id][date]
    

    return transaction_id


# CHECK BALANCE
def check_balance(phone):
    if phone not in client:
        return "User not found!\n Enter a valid number"  
    print('Your balance is: ',client[phone]["account_balance"])
    
    
# DEPOSIT (MoMo cash in)
def deposit(phone, amount):
    amount = int(amount)
    if phone not in client:
        return {"status": "error", "message": "User not found"}

    if amount <= 0:
        return {"status": "error", "message": "Invalid deposit amount"}

    try:
        client[phone]["account_balance"] += amount
        print('executed')

        return {
            "status": "success",
            "new_balance": client[phone]["account_balance"]
        }
    except:
        return {"status": "error", "message": 'check input'}



# WITHDRAW (agent withdrawal)
def withdraw(phone, amount, machan):
    amount = int(amount)
    if phone not in client:
        return {"status": "error", "message": "User not found"}

    if client[phone]["account_balance"] < amount:
        return {"status": "error", "message": "Insufficient balance"}
    if machan != client[str(phone)]['machan code']:
        print("Enter The right code")

    else:
        client[phone]["account_balance"] -= amount
        return {
        "status": "successfully",
        "new_balance": client[phone]["account_balance"]
        }


# TRANSFER BETWEEN USERS
def transfer(sender_phone, receiver_phone, amount, machan):

    if sender_phone not in client or receiver_phone not in client:
        return {"status": "error", "message": "User not found"}
    if machan != client[str(sender_phone)]['machan code']:
        print("Enter The right code")


    if client[sender_phone]["account_balance"] < amount:
        return {"status": "error", "message": "Insufficient balance"}

    client[sender_phone]["account_balance"] -= amount
    client[receiver_phone]["account_balance"] += amount
    #balance must have be modify and over writen
    receiver_balance = client[receiver_phone]["account_balance"]
    sender_balance = client[sender_phone]["account_balance"]
    

    sender_id = client[sender_phone]["id"]
    receiver_id = client[receiver_phone]["id"]
    record_transaction(receiver_id, "receive", amount)

    return {
        "status": "success",
        'receiver balance': receiver_balance, #logicaly amount sent = amount received
        'sender balance': sender_balance,
        "transaction_id": receiver_id + '/' + sender_id
    }


# GET USER TRANSACTIONS
def get_transactions(phone):

    if phone not in client:
        return {"status": "error", "message": "User not found"}

    user_id = client[phone]["id"]

    return transaction.get(user_id, {})