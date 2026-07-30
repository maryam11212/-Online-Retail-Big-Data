# 🛒 Online Retail Data Engineering & Analytics Project

## 📌 Project Overview

This project implements a complete **Data Engineering and Analytics Pipeline** using an Online Retail dataset.

The main goal is to collect retail transaction data, process it using distributed technologies, store the processed data efficiently, and perform analytical queries to extract meaningful business insights.

The project follows an end-to-end data pipeline:

**Data Source → ETL → Data Ingestion → Stream Processing → Storage → Data Analysis → Visualization**

---

## 🎯 Project Objectives

* Build an end-to-end data engineering pipeline.
* Ingest retail data using **Apache Kafka**.
* Process and transform data using **Apache Spark**.
* Clean and prepare the data for analysis.
* Store processed data using **Parquet** format.
* Perform sales and customer analysis.
* Visualize the extracted insights using charts.

---

## 🛠️ Technologies & Tools

* **Python**
* **Apache Kafka** – Data Ingestion
* **Apache Spark 3.0.1** – Data Processing & Analysis
* **PySpark** – Spark programming with Python
* **Jupyter Notebook** – Analysis and Visualization
* **Parquet** – Data Storage
* **Pandas** – Data manipulation and visualization preparation
* **Matplotlib** – Data Visualization
* **VMware** – Virtual Machine Environment
* **GitHub** – Project Version Control

---

## 🔄 Project Workflow

### 1. Data Source

The project uses the **Online Retail Dataset**, containing transactional information such as:

* Invoice Number
* Stock Code
* Product Description
* Quantity
* Invoice Date
* Unit Price
* Customer ID
* Country

📷 **Data Source Screenshot**

<img width="1907" height="811" alt="Screenshot 2026-07-28 210926" src="https://github.com/user-attachments/assets/74869e1b-7f58-4a10-91b9-2738351b864d" />

### 2. ETL Process

The raw retail data goes through an ETL pipeline:

* **Extract:** Read the original retail dataset.
* **Transform:** Clean and transform the data.
* **Load:** Store the processed data in Parquet format.

The following transformations were applied:

* Converted `InvoiceDate` into a timestamp.
* Calculated `TotalAmount` using:

`TotalAmount = Quantity × UnitPrice`

* Removed invalid records with:

  * Quantity ≤ 0
  * UnitPrice ≤ 0
  * TotalAmount ≤ 0

📷 **ETL / Data Cleaning Screenshot**

<img width="1920" height="1080" alt="Screenshot (930)" src="https://github.com/user-attachments/assets/e009a73e-f1d7-4876-82c7-0fc53e7841e6" />


### 3. Data Ingestion

**Apache Kafka** was used as the Data Ingestion Tool.

The retail records were published as messages to a Kafka topic.

Kafka provides a reliable way to transfer data from the data source to the processing layer.

### 4. Data Processing

**Apache Spark Structured Streaming** was used to consume and process the Kafka stream.

The Kafka message value was converted from binary format into a readable string and parsed into structured data.

The processed streaming data was then written to storage.

📷 **Spark Streaming Screenshot**
<img width="1600" height="900" alt="spark" src="https://github.com/user-attachments/assets/46a1d1c3-aee9-4377-88d4-6c850de8b287" />

---

### 5. Storage

The processed data was stored in **Parquet format**.

Parquet was selected because it is a columnar storage format that is efficient for analytical workloads and works well with Apache Spark.

Processed data was stored at:

`/home/bigdata/online_retail_processed`

The stored Parquet data was later loaded into Spark for batch analysis.


# 📊 Data Analysis

After processing and storing the data, the Parquet dataset was loaded into Spark for analytical queries.

The final analysis dataset contained:

* **180,141 valid transactions**
* **2,454 unique customers**

---
<img width="1920" height="1080" alt="Screenshot (927)" src="https://github.com/user-attachments/assets/49fc27ec-e032-4beb-878a-fb2da8a3976b" />

## 💰 Overall Sales Performance

After cleaning the dataset:

* **Total Sales:** 3,561,184.18
* **Average Transaction Value:** 19.77
* **Total Valid Transactions:** 180,141

📷 **Overall KPIs Chart**

<img width="1920" height="1080" alt="Screenshot (927)" src="https://github.com/user-attachments/assets/a5cc2b7b-1352-4d65-a958-daf50678aa9b" />



## 🌍 Sales by Country

The United Kingdom generated the highest sales by a significant margin.

### Top Countries by Sales

| Country        |  Total Sales | Transactions |
| -------------- | -----------: | -----------: |
| United Kingdom | 3,055,559.28 |      166,999 |
| Netherlands    |    84,185.80 |          707 |
| EIRE           |    76,274.17 |        1,954 |
| Germany        |    70,881.29 |        2,703 |
| France         |    59,526.61 |        2,376 |

📷 **Sales by Country Chart**

<img width="1920" height="1080" alt="Screenshot (928)" src="https://github.com/user-attachments/assets/a29d59a1-8efb-4793-a509-263dcf1e3e5a" />

## 🛍️ Top Products by Revenue

The highest-revenue products included:

| Product                            | Total Sales |
| ---------------------------------- | ----------: |
| REGENCY CAKESTAND 3 TIER           |   92,356.30 |
| MEDIUM CERAMIC TOP STORAGE JAR     |   77,183.60 |
| DOTCOM POSTAGE                     |   70,711.68 |
| WHITE HANGING HEART T-LIGHT HOLDER |   52,357.03 |
| JUMBO BAG RED RETROSPOT            |   32,121.62 |

📷 **Top Products Chart**

<img width="1920" height="1080" alt="Screenshot (929)" src="https://github.com/user-attachments/assets/d9ace8b0-5749-4863-af88-2b1335bd6a86" />


## 📅 Monthly Sales Analysis

The monthly sales analysis shows that **December 2010** recorded the highest sales in the available period.

| Month   |  Total Sales |
| ------- | -----------: |
| 2010-12 | 1,031,857.28 |
| 2011-01 |   691,364.56 |
| 2011-02 |   523,631.89 |
| 2011-03 |   717,639.36 |
| 2011-04 |   537,808.62 |
| 2011-05 |    58,882.47 |

📷 **Monthly Sales Chart**

<img width="1920" height="1080" alt="visualization" src="https://github.com/user-attachments/assets/adbec995-e6c3-4442-9f28-fa18390287e4" />


## 👥 Customer Analysis

The dataset contains:

**2,454 unique customers**

Customer IDs were analyzed to understand the customer base and sales behavior.


# 💡 Key Business Insights

Based on the analysis:

1. 🇬🇧 **The United Kingdom is the dominant market**, generating the majority of total sales and transactions.

2. 📈 **December 2010 recorded the highest monthly sales**, indicating strong seasonal demand during the holiday period.

3. 🛍️ **REGENCY CAKESTAND 3 TIER** was the highest-revenue product in the cleaned dataset.

4. 💰 The average valid transaction value was approximately **19.77**.

5. 👥 The dataset contains **2,454 unique customers**, providing a useful customer base for further segmentation and behavioral analysis.

6. 📊 The large difference between the United Kingdom and other countries suggests that international markets may have significant potential for future growth.

---

# 🏗️ Architecture

The overall project architecture can be summarized as:

```text
Online Retail Dataset
        │
        ▼
       ETL
        │
        ▼
   Apache Kafka
   Data Ingestion
        │
        ▼
Apache Spark Streaming
    Data Processing
        │
        ▼
   Parquet Storage
        │
        ▼
 Apache Spark Analysis
        │
        ▼
 Data Visualization
        │
        ▼
 Business Insights
```

📷 **Project Architecture Diagram**

> Add your workflow/architecture image here.

---

# 📁 Project Structure

```text
Online-Retail-Data-Engineering/
│
├── Online_Retail_Analysis.ipynb
├── README.md
│
│
├── screenshots/
│   ├── kafka.png
│   ├── spark_streaming.png
│   ├── parquet_storage.png
│   ├── sales_by_country.png
│   ├── top_products.png
│   └── monthly_sales.png
│
```

---

# 🚀 Future Improvements

* Build a real-time dashboard for live retail analytics.
* Add advanced customer segmentation.
* Implement predictive sales forecasting.
* Deploy the pipeline using Docker.
* Use a cloud-based storage solution.
* Add automated monitoring for the Kafka and Spark pipeline.

---


# 📌 Conclusion

This project demonstrates a complete data engineering workflow using modern Big Data technologies.

By integrating **Apache Kafka**, **Apache Spark**, **Parquet Storage**, and **Data Visualization**, the project provides an end-to-end solution for transforming raw retail transaction data into meaningful analytical insights.

The pipeline demonstrates the key concepts covered in the course:

**ETL → Data Ingestion → Processing → Storage → Analysis → Visualization**
