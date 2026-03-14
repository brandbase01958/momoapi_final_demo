from momo_api import deposit, withdraw, transfer, check_balance, get_transactions
from datetime import datetime

date = date = datetime.today().ctime()
menu = eval(input("choose:\n 1) Balance\n 2) Deposist\n 3) Withdraw\n 4) Transfer\n 5) Last Transactions\n 00) Exist\n choice: "))

if menu == 1:
    number = input('Enter your number: ')
    number = str(number)
    code = input('Enter marchan code: ')
    print(check_balance(number)) #printing is handle by api
if menu == 2:
    number = input('Enter account number: ')
    code = input('Enter marchan code: ')
    amount = (input('Enter amount: '))
    amount = int(amount)
    # print(deposit(number, amount)) test case to see if function is working well
    account_update = deposit(number, amount)
    print(f'You have recieved {amount}XAF on your Mobile Money {date} account. Your new account balance is {account_update['new_balance']}XAF. Supper Prize to win by making making Transfer 0f 100,000XAF')

if menu == 3:
    number = input("Enter account number: ")
    amount = eval(input("Enter amount to withdraw: "))
    code = input('Enter marchan code: ') #This is suppose to be enter by the user/clien
    # print(withdraw(number, amount, code)) test case to see if function is working well
    withdraw_alert = withdraw(number, amount, code)
    state = withdraw_alert['status']
    new_balance = withdraw_alert['new_balance']
    if withdraw_alert['status'] != 'error': 
        print(f"You have {state} withdraw {amount}XAF from your {number} Mobile Money account on the {date} your out standing balance is {new_balance}XAF")

if menu == 4:
    sender_number = input("Enter your account number: ") #
    receveir_number = input("Enter beneficiary account number: ")
    code = input('Enter marchan code: ')
    amount = eval(input("Enter amout to be transfer: "))
    # print(transfer("672192983", "652581620", 1000))   // test case
    transfer = transfer(sender_number, receveir_number, amount, code)
    sender_new_balance = transfer['sender balance']
    receiver_new_balance = transfer['receiver balance']
    state = transfer['status']
    if state == 'error':
        state = 'an unsucessful'
        transfer['transaction_id'] = 'None'
    else:
       print(f'You have {state} Tranfered {amount}XAF to {receveir_number} Mobile Money account. Transaction ID: {transfer["transaction_id"]}. Your new balance is {sender_new_balance} ')
        # the above is for the sender
       print(f'You have Recieve {amount}XAF from {sender_number} Mobile Money account. Transaction ID: {transfer["transaction_id"]}. Your new balance is {receiver_new_balance} ')
        
if menu == 5:
        print(get_transactions("672192983"))
if menu == 00:
    print('process ended')
    breakpoint
else:
    print('invalid input!')