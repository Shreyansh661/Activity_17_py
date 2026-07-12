import sqlite3
import pandas as p

conn = sqlite3.connect("database.db")

print(p.read_sql_query("""SELECT Customers.name AS "Customer name" ,Salesmans.name as "Salesman name"
                       FROM Customers
                       JOIN Salesmans WHERE Salesmans.Salesman_id = Customers.Salesman_id """,conn))

print(p.read_sql_query("""SELECT * FROM Customers as "Cust"
                       WHERE Cust.name LIKE 'J%'; """,conn))

print(p.read_sql_query("""SELECT Customers.name,Customers.Customer_id,Orders.ord_no,Orders.purch_amt
                       FROM Customers
                       JOIN Orders ON Customers.Customer_id = Orders.customer_id
                       WHERE Orders.purch_amt > (SELECT AVG(purch_amt) FROM Orders)""",conn))
