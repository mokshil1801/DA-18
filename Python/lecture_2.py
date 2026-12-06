# Mini Project — Sales Performance Analyzer

sales = float(input("Enter the sales amount:"))
cost = float(input("Enter the cost amount:"))

profit = sales - cost
profit_percent = (profit / sales) * 100

if sales >= 100000 and profit >= 20000:
    performance = "Excellent"
elif sales >= 75000:
    performance = "Good"
elif sales >= 50000:
    performance = "Average"
else:
    performance = "Poor"
    
print("Sales: $", sales)
print("Cost: $",cost)
print("Profit: $",profit)
print("Profit Percentage:",profit_percent,"%")
print("Performance:", performance)


# Task - 1

num = int(input("Enter a number: "))

if num > 0:
    print("Positive number")
elif num == 0:
    print("Zero")
else:
    print("Negative number")



# Task - 3

num = int(input("Enter a number: "))

if(num %2 == 0):
    print(num, "is an even number")
else:
    print(num,"is an odd number")
    
    
# Customer Analysis

customer= input("Enter the name of customer:")
purchase = int(input("Enter the purchase amount:"))
orders = int(input("Enter the number of orders:"))

if purchase >= 100000 and orders >= 10:
    customer_segment = "Premium"
elif purchase >= 50000 and orders >= 5:
    customer_segment = "Gold"
elif purchase >= 25000:
    customer_segment = "Silver"
else:
    customer_segment  = "Regular"
    
print("Customer Name: ", customer)
print("Purchase Amount: $", purchase)
print("Number of Orders: ", orders)
print("Customer Segment: ", customer_segment)



    
