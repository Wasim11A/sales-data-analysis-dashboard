# 📊 Sales Data Analysis & Business Insights Dashboard

## 📌 Project Overview

The **Sales Data Analysis & Business Insights Dashboard** is a Data Science project developed to analyze historical sales data and generate meaningful business insights.

The project uses the **Superstore Sales Dataset** to identify sales trends, high-performing products, profitable regions, category performance, and potential business problems. The analysis is performed using Python and data visualization libraries, while an interactive dashboard is developed using Streamlit.

---

## 🎯 Objectives

* Clean and preprocess transactional sales data.
* Analyze sales performance over time.
* Identify top-performing products.
* Compare sales performance across different regions.
* Analyze category-wise sales.
* Analyze profit and loss patterns.
* Study the relationship between sales, discount, and profit.
* Create visual summaries for business stakeholders.
* Develop an interactive sales dashboard.

---

## 🛠️ Technologies Used

* **Python**
* **Pandas**
* **NumPy**
* **Matplotlib**
* **Seaborn**
* **Streamlit**
* **Jupyter Notebook**
* **Git & GitHub**

---

## 📚 Data Science Techniques

* Exploratory Data Analysis (EDA)
* Data Cleaning
* Data Preprocessing
* Time-Series Exploration
* Business Analytics
* Data Visualization
* KPI Analysis

---

## 📂 Dataset

The project uses the **Superstore Sales Dataset**.

Dataset Source:

https://www.kaggle.com/datasets/vivek468/superstore-dataset-final

---

## 📊 Dashboard Features

The interactive dashboard provides:

* 💰 Total Sales
* 📈 Total Profit
* 🛒 Total Orders
* 📦 Quantity Sold
* 📈 Monthly Sales Trend
* 🌍 Sales by Region
* 🏷️ Sales by Category
* 🏆 Top 10 Products by Sales
* 💵 Profit by Region
* 💡 Key Business Insights

---

## 🔍 Key Business Insights

Based on the analysis:

* **West** is the best-performing region in terms of sales.
* **Technology** is the highest-selling category.
* **Canon imageCLASS 2200 Advanced Copier** is the top-selling product.
* **West** generates the highest total profit among the regions.
* The dataset contains several products with negative overall profit, highlighting potential areas for pricing, discount, or cost optimization.

---

## 📈 Project Workflow

```text
Raw Sales Data
      ↓
Data Cleaning
      ↓
Data Preprocessing
      ↓
Exploratory Data Analysis
      ↓
Sales & Profit Analysis
      ↓
Visualization
      ↓
Business Insights
      ↓
Interactive Dashboard
```

---

## 📁 Project Structure

```text
Sales_Data_Analysis/
│
├── dashboard.py
├── sales_data_analysis.ipynb
├── README.md
│
├── data/
│   └── Superstore.csv
│
├── outputs/
│   ├── charts/
│   └── cleaned_data/
│
└── screenshots/
```

---

## ▶️ How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/Wasim11A/sales-data-analysis-dashboard.git
```

### 2. Open the project folder

```bash
cd sales-data-analysis-dashboard
```

### 3. Install required libraries

```bash
pip install pandas numpy matplotlib seaborn streamlit jupyter
```

### 4. Run the dashboard

```bash
python -m streamlit run dashboard.py
```

The dashboard will open in your browser.

---
## 📊 Dashboard Preview

### Dashboard Overview

![Sales Business Dashboard](screenshots/dashboard_top.png)

### Dashboard Analysis

![Sales Dashboard Analysis](screenshots/dashboard_bottom.png)
```

---

## 💼 Business Value

This project demonstrates how Data Science can support business decision-making by converting raw transactional data into meaningful information.

The analysis helps businesses understand:

* Which regions perform best.
* Which products generate high sales.
* Which categories contribute most to revenue.
* Where profit is being generated or lost.
* How sales change over time.
* Where management attention may be required.

---

## 👨‍💻 Author

**MD Wasim Ansari**

B.Tech Computer Science & Engineering

Data Science Minor Project

---

## 🔗 Project Links

**GitHub Repository:**
https://github.com/Wasim11A/sales-data-analysis-dashboard

**Dataset:**
https://www.kaggle.com/datasets/vivek468/superstore-dataset-final

#Spython -m streamlit run dashboard.py