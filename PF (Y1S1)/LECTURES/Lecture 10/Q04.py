#A salesman wants a program to store his daily sales for one week. Write a program which allows users to enter sales one by one for 7 days and print it at the end. Develop the above program to bring the total sales of the week.
sales = []
day = 1
while day <= 7:
    daily_sale = int(input("Enter the sale of the day: "))
    sales.append(daily_sale)
    day = day + 1
print("\nDaily Sales List:", sales)
tot_sales = sum(sales)
print(f"Total Sales for the week: {tot_sales}")