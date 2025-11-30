from datetime import datetime

name = input("enter your name: ")

lists = '''
Rice    Rs 20/Kg
Sugar   Rs 30/kg
Salt    Rs 20/kg
oil     Rs 80/kg
panner  Rs 60/kg
Boost   Rs 100/kg
Colgate Rs 80/ks
'''
print(lists)

price = 0
pricelist = []
totalprice = 0
finalprice = 0
ilist = []
qlist = []
plist = []

items = {'rice': 20, 'sugar': 30, 'salt': 20, 'oil': 80, 'panner': 60, 'boost': 100, "colgate": 80}

option = input("for list of items press 1: ")

if option == "1":
    print(lists)

for i in range(len(items)):
    inp1 = input("if you want to buy press 1 or 2 for exit: ")

    if inp1 == "2":
        break

    if inp1 == "1":
        item = input("Enter your item: ").lower()
        quantity = int(input("Enter Quantity: "))

        if item in items:
            price = quantity * items[item]
            pricelist.append((item, quantity, items[item], price))
            totalprice += price
            ilist.append(item)
            qlist.append(quantity)
            plist.append(price)

            gst = (totalprice * 5) / 100
            finalamount = gst + totalprice
        else:
            print("sorry your item is not available")

    else:
        print("you entered incorrect number")

inp = input("can I bill the items yes or no: ")
if inp.lower() == "yes":
    if totalprice != 0:

        print(25 * "=", "Super-Market", 25 * "=")
        print(28 * " ", "Pulicherla")
        print("Name:", name, 30 * " ", "Date:", datetime.now())
        print(75 * "-")
        print("sno", 8 * " ", "Item", 8 * " ", "Quantity", 5 * " ", 'Price')

        for i in range(len(pricelist)):
            print(i + 1, 10 * ' ', ilist[i], 10 * ' ', qlist[i], 8 * ' ', plist[i])

        print(75 * "-")
        print(50 * " ", 'Total Amount: Rs', totalprice)
        print('GST Amount:', 50 * " ", 'Rs', gst)
        print(75 * "-")
        print(50 * " ", 'Final Amount: Rs', finalamount)
        print(75 * "-")
        print(50 * " ", "Thanks for visiting")
        print(75 * "-")
        
