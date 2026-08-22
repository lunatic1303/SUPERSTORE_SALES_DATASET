# Superstore Sales Analysis

## 📌 Project Overview

This project performs an exploratory analysis of the **Superstore Sales Dataset** using **Python, Pandas, and Matplotlib**.

The aim of this project is to analyze sales, profit, products, categories, regions, discounts, shipping information, and monthly sales trends to identify useful business insights.

---

## 🛠️ Technologies Used

* Python
* Pandas
* Matplotlib
* CSV Dataset

---

## 📂 Project Structure

```text
Superstore-Sales-Analysis/
│
├── data/
│   ├── superstoredata.csv
│   └── cleaned_superstoredata.csv
│
├── superstore_analysis.py
│
└── README.md
```

---

## 📊 Dataset

The dataset contains information about Superstore orders, including:

* Order Date
* Ship Date
* Customer Details
* Product Name
* Category
* Sub-Category
* Region
* Sales
* Quantity
* Discount
* Profit
* Shipping information

---

## 🔍 Analysis Performed

### 1. Data Cleaning

The dataset was loaded using Pandas and prepared for analysis.

Tasks included:

* Checking and handling data types
* Converting `Order Date` into datetime format
* Creating a `Month` column for monthly analysis
* Creating a `Profit Margin` column
* Saving the cleaned dataset as a new CSV file

---

### 2. Product Analysis

The project analyzes product-level performance, including:

* Total sales by product
* Top 10 products based on sales
* Top profitable products
* Loss-making products

---

### 3. Sales Analysis

Sales were analyzed based on different categories and regions.

The project identifies:

* Total sales by category
* Sales by region
* Highest-selling region
* Top-selling products
* Monthly sales trends

---

### 4. Profit Analysis

Profitability was analyzed to understand which categories and products contribute most to overall profit.

The analysis includes:

* Total profit by category
* Most profitable products
* Loss-making products
* Profit margin by category

---

### 5. Discount Analysis

The relationship between discounts and profit was analyzed to understand how discounts can affect profitability.

---

### 6. Quantity Analysis

The dataset was also analyzed based on the quantity of products ordered to understand order patterns.

---

### 7. Shipping Analysis

Shipping information was analyzed using:

* Order Date
* Ship Date
* Shipping sequence
* Orders shipped earlier/later

---

### 8. Monthly Sales Trend

A monthly sales analysis was performed by extracting the month from the order date.

A line chart was used to visualize changes in sales over time.

---

## 📈 Data Visualization

Matplotlib was used to create visualizations for better understanding of the data.

### Visualizations included:

* **Sales by Category** — Pie Chart
* **Profit by Category** — Bar Chart
* **Top 10 Products by Sales** — Horizontal Bar Chart
* **Monthly Sales Trend** — Line Chart

These visualizations make it easier to identify patterns and compare different categories and products.

---

## 💾 Cleaned Dataset

After performing the required preprocessing and analysis, the cleaned dataset is exported as:

```text
data/cleaned_superstoredata.csv
```

The `index=False` parameter is used while exporting so that Pandas does not add an unnecessary index column.

---

## 🎯 Key Objectives

The main objectives of this project are:

1. Understand and clean a real-world dataset.
2. Perform exploratory data analysis using Pandas.
3. Analyze sales and profit performance.
4. Identify top-performing and loss-making products.
5. Study the effect of discounts on profit.
6. Analyze regional and category-wise sales.
7. Understand monthly sales trends.
8. Create meaningful data visualizations using Matplotlib.
9. Export the cleaned dataset for further use.

---

## 🚀 What I Learned

Through this project, I practiced:

* Data loading using Pandas
* Data cleaning and preprocessing
* `groupby()` and aggregation
* Sorting and filtering data
* Working with dates using Pandas
* Creating calculated columns
* Sales and profit analysis
* Exploratory Data Analysis (EDA)
* Data visualization using Matplotlib
* Creating pie, bar, horizontal bar, and line charts
* Exporting cleaned data to CSV

---

## 🔮 Future Improvements

Possible future improvements include:

* Adding more advanced visualizations
* Creating an interactive dashboard
* Performing statistical analysis
* Using SQL for data analysis
* Building a Power BI dashboard
* Applying machine learning for sales or profit prediction

---

## 👩‍💻 Author

**Varsha Ghadge**

Second Year Computer Engineering Student
Mumbai University

---

## ⭐ Conclusion

The **Superstore Sales Analysis** project demonstrates how Python can be used to clean, analyze, and visualize real-world business data.

Using **Pandas and Matplotlib**, the project provides insights into sales, profit, products, categories, regions, discounts, shipping, and sales trends while building practical skills in **Exploratory Data Analysis and Data Visualization**.
