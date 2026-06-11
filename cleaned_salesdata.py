Python 3.14.5 (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
import pandas as pd
data=pd.read_excel(r"c:\users\vponn\Downloads\ApexPlanet_DataAnalytics_Dataset (1) - Copy.xlsx")
print(data.head())
    Order_ID  Order_Date Customer_ID  ... Quantity  Unit_Price Total_Sales
0  ORD100002  2025-02-25    CUST5529  ...        7     2829.77    19808.39
1  ORD100003  2025-10-14    CUST3127  ...        5    27906.16   139530.80
2  ORD100004  2025-05-13    CUST8887  ...        8    37491.06   299928.48
3  ORD100005  2025-12-02    CUST2515  ...        9    28541.36   256872.24
4  ORD100006  2025-11-20    CUST4796  ...       10    14036.59   140365.90

[5 rows x 12 columns]
print(data.info())
<class 'pandas.DataFrame'>
RangeIndex: 1000 entries, 0 to 999
Data columns (total 12 columns):
 #   Column         Non-Null Count  Dtype  
---  ------         --------------  -----  
 0   Order_ID       1000 non-null   str    
 1   Order_Date     1000 non-null   str    
 2   Customer_ID    1000 non-null   str    
 3   Customer_Name  1000 non-null   str    
 4   Age            980 non-null    float64
 5   Gender         1000 non-null   str    
 6   City           987 non-null    str    
 7   Product        1000 non-null   str    
 8   Category       1000 non-null   str    
 9   Quantity       1000 non-null   int64  
 10  Unit_Price     1000 non-null   float64
 11  Total_Sales    1000 non-null   float64
dtypes: float64(3), int64(1), str(8)
memory usage: 93.9 KB
None
print(data.shape)
(1000, 12)
print(data.isnull().sum())
Order_ID          0
Order_Date        0
Customer_ID       0
Customer_Name     0
Age              20
Gender            0
City             13
Product           0
Category          0
Quantity          0
Unit_Price        0
Total_Sales       0
dtype: int64
data["Age"]=
SyntaxError: invalid syntax
data["Age"] = data["Age"].fillna(data["Age"].mean())
print(data.isnull().sum())
Order_ID          0
Order_Date        0
Customer_ID       0
Customer_Name     0
Age               0
Gender            0
City             13
Product           0
Category          0
Quantity          0
Unit_Price        0
Total_Sales       0
dtype: int64
>>> data["City"] = data["City"].fillna("Unknown")
>>> print(data.isnull().sum())
Order_ID         0
Order_Date       0
Customer_ID      0
Customer_Name    0
Age              0
Gender           0
City             0
Product          0
Category         0
Quantity         0
Unit_Price       0
Total_Sales      0
dtype: int64
>>> print(data.duplicated().sum())
0
>>> print(data.columns)
Index(['Order_ID', 'Order_Date', 'Customer_ID', 'Customer_Name', 'Age',
       'Gender', 'City', 'Product', 'Category', 'Quantity', 'Unit_Price',
       'Total_Sales'],
      dtype='str')
>>> print(data.describe())
               Age     Quantity    Unit_Price    Total_Sales
count  1000.000000  1000.000000   1000.000000    1000.000000
mean     41.360204     5.435000  25486.783410  139399.439650
std      13.683533     2.838632  14179.402361  114100.051546
min      18.000000     1.000000    145.780000     437.340000
25%      30.000000     3.000000  13895.722500   47066.632500
50%      41.000000     5.000000  25398.740000  108594.025000
75%      53.000000     8.000000  37512.382500  203722.882500
max      65.000000    10.000000  49997.530000  493677.500000
>>> data["Discount"]=10
>>> print(data.head())
    Order_ID  Order_Date Customer_ID  ... Unit_Price  Total_Sales Discount
0  ORD100002  2025-02-25    CUST5529  ...    2829.77     19808.39       10
1  ORD100003  2025-10-14    CUST3127  ...   27906.16    139530.80       10
2  ORD100004  2025-05-13    CUST8887  ...   37491.06    299928.48       10
3  ORD100005  2025-12-02    CUST2515  ...   28541.36    256872.24       10
4  ORD100006  2025-11-20    CUST4796  ...   14036.59    140365.90       10

[5 rows x 13 columns]
>>> data.to_excel("cleaned_sales_data.xlsx",index=False)
>>> import os
>>> print(os.getcwd())
C:\Users\vponn\AppData\Local\Programs\Python\Python314
