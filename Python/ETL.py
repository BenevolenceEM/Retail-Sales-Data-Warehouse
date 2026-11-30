import pandas as pd
from sqlalchemy import create_engine

#DB Connection Settings
#Database credentials have been omitted for security purposes...
USERNAME = " " #your username
PASSWORD = " " #your password
HOST = " " #your host
PORT = " " #your port
DATABASE = " " #your database name

#Connect to PostgreSQL
engine = create_engine(f"postgresql+psycopg2://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}")

#Open Excel file; Read it into memory; Store it in variable 'df'
df = pd.read_excel("C:/Users/malik/Documents/Retail-Sales-Data-Warehouse/Retail-Sales-Data-Warehouse/Data/Online Retail.xlsx")
df.columns = df.columns.str.lower()

df["customerid"] = df["customerid"].astype(str)
df["stockcode"] = df["stockcode"].astype(str)
df["country"] = df["country"].astype(str)
df["description"] = df["description"].astype(str)

print("Dataset loaded")
print(df.columns)

# -----------------------------
#Data Cleaning
#Remove rows with missing customerid
df = df.dropna(subset=["customerid"])
#Remove rows with negative quantity or unitprice
df = df[(df["quantity"] > 0) & (df["unitprice"] > 0)]

# -----------------------------
#Create a new col "revenue" by multiplying quantity & unitprice
df["revenue"] = df["quantity"] * df["unitprice"]

#Convert the invoicedate col to Python datetime format
df["invoicedate"] = pd.to_datetime(df["invoicedate"])

#Extract the day/month/quarter/year from the invoicedate col
df["day"] = df["invoicedate"].dt.day
df["month"] = df["invoicedate"].dt.month
df["quarter"] = df["invoicedate"].dt.quarter
df["year"] = df["invoicedate"].dt.year

# -----------------------------
#Dim_Date Table
dim_date = df[["day", "month", "quarter", "year"]].drop_duplicates()
dim_date.to_sql("dim_date", engine, if_exists="append", index=False)
print("Dim_Date table loaded")

#Dim_Customer Table
dim_customer = df[["customerid"]].drop_duplicates()
dim_customer.to_sql("dim_customer", engine, if_exists="append", index=False)
print("Dim_Customer table loaded")

#Dim_Product Table
dim_product = df[["stockcode", "description"]].drop_duplicates()
dim_product.to_sql("dim_product", engine, if_exists="append", index=False)
print("Dim_Product table loaded")

#Dim_Country Table
dim_country = df[["country"]].drop_duplicates()
dim_country.to_sql("dim_country", engine, if_exists="append", index=False)
print("Dim_Country table loaded")

#Reload dimensions with primary keys for fact table creation
date_lookup = pd.read_sql("SELECT * FROM dim_date", engine)
customer_lookup = pd.read_sql("SELECT * FROM dim_customer", engine)
product_lookup = pd.read_sql("SELECT * FROM dim_product", engine)
country_lookup = pd.read_sql("SELECT * FROM dim_country", engine)

customer_lookup["customerid"] = customer_lookup["customerid"].astype(str)
product_lookup["stockcode"] = product_lookup["stockcode"].astype(str)
product_lookup["description"] = product_lookup["description"].astype(str)
country_lookup["country"] = country_lookup["country"].astype(str)

# -----------------------------
#Fact_Sales Table
#Create
fact = df.merge(date_lookup, on=["day", "month", "quarter", "year"])
fact = fact.merge(customer_lookup, on="customerid")
fact = fact.merge(product_lookup, on=["stockcode", "description"])
fact = fact.merge(country_lookup, on="country")

print(fact.columns.tolist())

fact_sales = fact[["datekey", "customerkey", "productkey", "countrykey", "quantity", "revenue"]]

#Load
fact_sales.to_sql("fact_sales", engine, if_exists="append", index=False)
print("Fact_Sales table loaded")

print("ETL process completed successfully")