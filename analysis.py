##      IMPORTING LIBRARIES

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

##      LOADING DATASET

ss = pd.read_csv(r"C:\Users\Asus\Desktop\Superstore_Sales_Dataset\data\Sample - Superstore.csv",encoding = "latin1")

##      DISPLAYING INFO

print(ss.head(10))
print(ss.tail(10))
print("No. of elements:",ss.size)
print("No. of rows & columns:",ss.shape)
print(ss.describe())
print(ss.info())

##      CLEANING DATA

print("Missing elements:",ss.isnull().sum())
ss.columns = ss.columns.str.strip()
print("Duplicate values:",ss.duplicated().sum())
print(ss.drop_duplicates(inplace=True))

##      PRODUCT ANALYSIS

print("Products which were sold out the most:",ss.groupby("Product Name",as_index=False)["Quantity"].sum().sort_values(by = "Quantity",ascending=False).head(10))
print("Products which gave more sales:",ss.groupby("Product Name",as_index=False)["Sales"].sum().sort_values(by="Sales",ascending=False).head(10))
print("Top 10 Products which obtained more profit",ss.sort_values(by="Profit",ascending=False).head(10))
print("Most profitable category:",ss.groupby("Category",as_index=False)["Profit"].sum().sort_values(by="Profit",ascending=False).head(10))
print("Most profitable sub-category:",ss.groupby("Sub-Category",as_index=False)["Profit"].sum().sort_values("Profit",ascending=False).head(10))
print("Products with more quantity",ss.groupby("Product Name",as_index=False)["Quantity"].sum().sort_values(by="Quantity",ascending=False))

##      SALES ANALYSIS

print("Total sales:",ss["Sales"].sum())
print("Top 10 Customers by sales:",ss.sort_values(by="Sales",ascending=False).head(10))
print("Average sales:",ss["Sales"].mean())
print("Sales made in each region:",ss.groupby("Region",as_index=False)["Sales"].sum())
print("Sales made from each category:",ss.groupby("Category",as_index=False)["Sales"].sum())
print("Sales made from each sub-category:",ss.groupby("Sub-Category",as_index=False)["Sales"].sum())
print("Sales made from each mode",ss.groupby("Ship Mode",as_index=False)["Sales"].sum())
print("Sales by segment:",ss.groupby("Segment",as_index=False)["Sales"].sum())
print("Top 5 cities according to sales:",ss.groupby("City",as_index=False)["Sales"].sum().head(5))

##      PROFIT ANALYSIS

print("Total profit:",ss["Profit"].sum())
print("Top 10 Customers by Profit:",ss.sort_values(by="Profit",ascending=False).head(10))
print("Profit by region:",ss.groupby("Region",as_index=False)["Profit"].sum())
print("Profit by category:",ss.groupby("Category",as_index=False)["Category"].sum())
print("Average profit by Category",ss.groupby("Category",as_index=False)["Profit"].mean())
print("Profit by sub-category:",ss.groupby("Sub-Category",as_index=False)["Sub-Category"].sum())
print("Profit by segment:",ss.groupby("Segment",as_index=False)["Segment"].sum())
print("Profit by mode:",ss.groupby("Ship Mode",as_index=False)["Profit"].sum())
print("Top 10 Loss making products:",ss.groupby("Product Name")["Profit"].sum().nsmallest(10))

##      DISCOUNT ANALYSIS

print("Highest discounted products:",ss.groupby("Product Name",as_index=False)["Discount"].sum().sort_values(by="Discount",ascending=False))
print("Average discount by category:",ss.groupby("Category",as_index=False)["Discount"].mean())
print(ss.groupby("Discount")["Profit"].mean().sort_index())

##      QUANTITY ANALYSIS

print("Total quantity:",ss["Quantity"].sum())
print("Quantity by region:",ss.groupby("Region",as_index=False)["Quantity"].sum())
print("Quantity by category:",ss.groupby("Category",as_index=False)["Quantity"].sum())
print("Quantity by sub-category:",ss.groupby("Sub-Category",as_index=False)["Quantity"].sum())
print("Quantity by segment:",ss.groupby("Segment",as_index=False)["Quantity"].sum())
print("Quantity by mode:",ss.groupby("Ship Mode",as_index=False)["Quantity"].sum())

##      SHIPPING ANALYSIS

print("First 10 orders:",ss.sort_values(by="Order Date",ascending=True).head(10))
print("Products which were shipped first",ss.sort_values(by="Ship Date",ascending=False))
print("Highest sales were made in:",ss.groupby("Region",as_index=False)["Sales"].sum().sort_values("Sales").head(1))

##      PROFIT MARGIN

ss["Profit Margin"] = (ss["Profit"]/ss["Sales"])*100
print(ss.groupby("Category",as_index=False)["Profit Margin"].mean())

##      MONTHLY SALES TREND

ss["Order Date"] = pd.to_datetime(ss["Order Date"])
ss["Month"]=ss["Order Date"].dt.to_period("M")
print(ss.groupby("Month")["Sales"].sum())

#       VISUALIZATION
"""
category_sales = ss.groupby("Category")["Sales"].sum()
plt.pie(category_sales.values,labels=category_sales.index,autopct="%1.1f%%",colors=["lightblue","lightgreen","lightcoral"])
plt.title("Sales by Category")
plt.show()

category_profit = ss.groupby("Category")["Profit"].sum()
plt.bar(category_profit.index,category_profit.values,color=["red","blue","orange"],width=0.5)
plt.xlabel("Category")
plt.ylabel("Profit")
plt.title("Profit by category")
plt.tight_layout()
plt.show()

top_products = ss.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(12, 7))
plt.barh(top_products.index,top_products.values,color="green",height=0.5)
plt.xlabel("Sales")
plt.ylabel("Product Name")
plt.title("Sales by Top 10 Products")
plt.subplots_adjust(left=0.5)
plt.show() """

import matplotlib.pyplot as plt

fig, ax = plt.subplots(2, 2, figsize=(14, 9))

# 1. Sales by Category
category_sales = ss.groupby("Category")["Sales"].sum()

ax[0, 0].bar(
    category_sales.index,
    category_sales.values,
    color="skyblue"
)

ax[0, 0].set_title("Sales by Category")
ax[0, 0].set_xlabel("Category")
ax[0, 0].set_ylabel("Sales")


# 2. Profit by Category
category_profit = ss.groupby("Category")["Profit"].sum()

ax[0, 1].bar(
    category_profit.index,
    category_profit.values,
    color="orange"
)

ax[0, 1].set_title("Profit by Category")
ax[0, 1].set_xlabel("Category")
ax[0, 1].set_ylabel("Profit")


# 3. Top 5 Products
top_products = (
    ss.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

ax[1, 0].barh(
    top_products.index,
    top_products.values,
    color="green"
)

ax[1, 0].set_title("Top 5 Products by Sales")
ax[1, 0].set_xlabel("Sales")

<<<<<<< HEAD

# 4. Sales vs Profit
ax[1, 1].scatter(
    ss["Sales"],
    ss["Profit"],
    color="purple",
    alpha=0.3
)

ax[1, 1].set_title("Sales vs Profit")
ax[1, 1].set_xlabel("Sales")
ax[1, 1].set_ylabel("Profit")


plt.tight_layout()
plt.show()
=======
>>>>>>> 9f607e096ffaffcbe4c0f3862a3eee9561393857
#       CLEANED DATA

ss.to_csv("data/cleaned_superstoredata.csv",index=False)

