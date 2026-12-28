USE DataEngineeringPortfolio;
INSERT INTO dbo.Customers(CustomerName,Email,City) VALUES('Asha Rao','asha@example.test','Bengaluru'),('Vikram Das','vikram@example.test','Hyderabad'),('Neha Iyer','neha@example.test','Chennai');
INSERT INTO dbo.Products(ProductName,Category,UnitPrice) VALUES('Wireless Mouse','Electronics',799),('Notebook Set','Stationery',249),('USB-C Hub','Electronics',1899);
INSERT INTO dbo.Orders(CustomerID,OrderDate,OrderStatus) VALUES(1,'2026-05-01','DELIVERED'),(2,'2026-05-04','RETURNED'),(1,'2026-06-12','SHIPPED');
INSERT INTO dbo.OrderItems(OrderID,ProductID,Quantity,UnitPrice) VALUES(10001,1,2,799),(10001,2,1,249),(10002,3,1,1899),(10003,2,3,249);
GO
