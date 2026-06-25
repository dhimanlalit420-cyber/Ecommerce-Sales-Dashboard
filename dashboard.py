import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales_data.csv")

print("Dataset:")
print(df)

print("\nTotal Sales:")
print(df["Sales"].sum())

print("\nTotal Profit:")
print(df["Profit"].sum())

print("\nSales by Category:")
print(df.groupby("Category")["Sales"].sum())

print("\nSales by City:")
print(df.groupby("City")["Sales"].sum())

# Sales by City Chart
city_sales = df.groupby("City")["Sales"].sum()

plt.figure(figsize=(6,4))
city_sales.plot(kind="bar")

plt.title("Sales by City")
plt.xlabel("City")
plt.ylabel("Sales")

plt.savefig("city_sales_chart.png")
plt.show()

# Sales by Category Chart
category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(6,4))
category_sales.plot(kind="bar")

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")

plt.savefig("category_sales_chart.png")
plt.show()

print("\nBusiness Insights:")

best_city = city_sales.idxmax()
best_category = category_sales.idxmax()

print(f"Highest sales city: {best_city}")
print(f"Best category: {best_category}")

with open("project_summary.txt", "w") as file:
    file.write("E-Commerce Sales Dashboard\n\n")
    file.write(f"Total Sales: {df['Sales'].sum()}\n")
    file.write(f"Total Profit: {df['Profit'].sum()}\n")
    file.write(f"Top City: {best_city}\n")
    file.write(f"Top Category: {best_category}\n")

print("\nProject summary saved.")