import pandas as pd
import matplotlib.pyplot as plt


try:
    customer_df = pd.read_csv("customer_churn.csv")
    sales_df = pd.read_csv("sales_data.csv")
    print("Files loaded successfully.\n")
except Exception as e:
    print("Error loading files:", e)
    exit()


customer_df.columns = customer_df.columns.str.strip()
sales_df.columns = sales_df.columns.str.strip()

# Rename for merging
customer_df.rename(columns={"CustomerID": "Customer_ID"}, inplace=True)


customer_df["Customer_ID"] = customer_df["Customer_ID"].str[1:].astype(int)
customer_df["Customer_ID"] = "CUST" + customer_df["Customer_ID"].astype(str).str.zfill(3)


sales_df["Date"] = pd.to_datetime(sales_df["Date"])
sales_df["Month"] = sales_df["Date"].dt.to_period("M")


data = pd.merge(sales_df, customer_df, on="Customer_ID", how="inner")

print("Merged Data Shape:", data.shape)
print(data.head(), "\n")

if data.empty:
    print("Merge failed. Please check Customer IDs.")
    exit()


total_revenue = data["Total_Sales"].sum()
total_customers = data["Customer_ID"].nunique()
avg_order_value = data["Total_Sales"].mean()

print("----- BUSINESS SUMMARY -----")
print("Total Revenue:", total_revenue)
print("Total Customers:", total_customers)
print("Average Order Value:", round(avg_order_value, 2))


customer_revenue = data.groupby("Customer_ID")["Total_Sales"].sum()
customer_orders = data.groupby("Customer_ID")["Quantity"].count()
customer_avg = data.groupby("Customer_ID")["Total_Sales"].mean()

print("\nTop 5 Customers by Revenue:\n")
print(customer_revenue.sort_values(ascending=False).head())


region_sales = data.groupby("Region")["Total_Sales"].sum()
print("\nSales by Region:\n")
print(region_sales)


monthly_sales = data.groupby("Month")["Total_Sales"].sum()
print("\nMonthly Sales:\n")
print(monthly_sales)


best_products = data.groupby("Product")["Quantity"].sum().sort_values(ascending=False)
print("\nBest Selling Products:\n")
print(best_products)


# PIVOT TABLE

pivot = pd.pivot_table(
    data,
    values="Total_Sales",
    index="Region",
    columns="Month",
    aggfunc="sum"
)

print("\nPivot Table:\n")
print(pivot)



# 1. Monthly Revenue Trend
if not monthly_sales.empty:
    plt.figure()
    monthly_sales.plot()
    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# 2. Sales by Region
if not region_sales.empty:
    plt.figure()
    region_sales.plot(kind="bar")
    plt.title("Sales by Region")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.show()

# 3. Best Selling Products
if not best_products.empty:
    plt.figure()
    best_products.plot(kind="barh")
    plt.title("Best Selling Products")
    plt.xlabel("Quantity Sold")
    plt.tight_layout()
    plt.show()

# 4. Order Value Distribution
if not data["Total_Sales"].empty:
    plt.figure()
    data["Total_Sales"].plot(kind="hist", bins=10)
    plt.title("Order Value Distribution")
    plt.xlabel("Order Value")
    plt.tight_layout()
    plt.show()

print("\nDashboard Generated Successfully!")

