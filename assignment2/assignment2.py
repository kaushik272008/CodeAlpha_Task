Stocks={}
f=open("output.txt","a")
def added_Stocks():
    Stocks[input("Enter Name Of Stock")]=int(input("Enter Value Of Stock"))
    choice=input("Do You Want To Add Another Stock yes/no" )
    if choice=="yes":
        added_Stocks()
    else:
        print(Stocks)
        print(Stocks, file=f)
def total_investment():
    invested_amount=0
    for i in Stocks:
        invested_amount+=i
    print("Your Total Invested Amount is : ",invested_amount)
added_Stocks()
total_investment()