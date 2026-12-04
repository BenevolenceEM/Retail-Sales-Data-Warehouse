CREATE TABLE Dim_Customer (
	CustomerKey SERIAL PRIMARY KEY,
	CustomerID VARCHAR (20)
);

CREATE TABLE Dim_Product (
	ProductKey SERIAL PRIMARY KEY,
	StockCode VARCHAR (20),
	Description TEXT
);

CREATE TABLE Dim_Country (
	CountryKey SERIAL PRIMARY KEY,
	Country VARCHAR (100)
);

CREATE TABLE Dim_Date (
	DateKey SERIAL PRIMARY KEY,
	Day INTEGER,
	Month INTEGER,
	Quarter INTEGER,
	Year INTEGER
);

CREATE TABLE Fact_Sales (
	SalesKey SERIAL PRIMARY KEY,
	DateKey INTEGER REFERENCES Dim_Date(DateKey),
	CustomerKey INTEGER REFERENCES Dim_Customer(CustomerKey),
	ProductKey INTEGER REFERENCES Dim_Product(ProductKey),
	CountryKey INTEGER REFERENCES Dim_Country(CountryKey),
	Quantity INTEGER,
	Revenue NUMERIC(10,2)
);