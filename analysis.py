import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales.csv")
print(df.head())

total_sales = df["Sales"].sum()
print("Total Sales: {:.2f}".format(total_sales))

sales_by_category = df.groupby("Category")["Sales"].sum()
print(sales_by_category)

sales_by_category.plot(kind="bar")
plt.title("Sales by Category")
plt.savefig("sales_chart.png")  
plt.show()

top_customers = df.groupby("Customer Name")["Sales"].sum().sort_values(ascending=False).head(5)
print(top_customers)

sales_by_region = df.groupby("Region")["Sales"].sum()
print(sales_by_region)

worst_customer = df.groupby("Customer Name")["Sales"].sum().sort_values().head(1)
print(worst_customer)
