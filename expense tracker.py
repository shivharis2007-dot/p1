import csv
import os
import pandas as pd

print("Expense tracker")
print("1.add transaction")
print("2.view all the transactions")
print("3.view summary of the transactions")
print("4.delete transaction")
print("5. export transactions to csv")
print("6.exit")
transactions = pd.read_csv("data.csv").to_dict(orient="records")
def tran():
    print(transactions)
def add():
    l={}
    l["id"]=int(input("enter the id:"))
    l["name"]=(input("enter the task:"))
    l["amount"]=int(input("enter the amount:"))
    l["category"]=input("enter the category")
    transactions.append(l)
def summarize():
    ta=0
    for i in transactions:
        ta+=i["amount"]
    print("the total amount spent this month is:",ta)

def delete_transaction():
    transaction_id = int(input("Enter the ID of the transaction to delete: "))
    for transaction in transactions:
        if transaction["id"] == transaction_id:
            transactions.remove(transaction)
            print(f"Transaction with ID {transaction_id} has been deleted.")
            return
    print(f"No transaction found with ID {transaction_id}.")           
def export():
    with open("data.csv",mode="w+",newline="",encoding="utf-8") as file:
        fieldnames=["id","name","amount","category"] 
        writer=csv.DictWriter(file,fieldnames=fieldnames)    
        writer.writeheader()
        writer.writerows(transactions)   
    print("Saved at:", os.path.abspath("data.csv"))
def expense():
    i =int(input("enter the number:"))
    y= True if (i<7 and i>0) else False
    if y== True :
        while(i!=6):
            if y== True:            
                if i==1:
                    print("add transactions")
                    add()
                elif i==2: 
                    print("The transactions are:")
                    tran()
                elif i==3:
                    print("The summary of the transactions are listed over here:")
                    summarize()
                elif i==4:
                    print("Delete transaction")
                    delete_transaction()
                elif i==5:
                    print("Export transactions to csv")
                    export()
                i=int(input("enter the number:"))
                y= True if (i<7 and i>0) else False
                if y== False:
                    print("Invalid input") 
                   
expense()

