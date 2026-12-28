USE DataEngineeringPortfolio;
SET STATISTICS IO ON;
SET STATISTICS TIME ON;
SELECT OrderID,OrderDate,OrderStatus FROM dbo.Orders
WHERE CustomerID=1 AND OrderDate>='2026-01-01' ORDER BY OrderDate DESC;
GO
CREATE INDEX IX_Orders_Customer_OrderDate ON dbo.Orders(CustomerID,OrderDate DESC) INCLUDE(OrderStatus);
GO
SELECT OrderID,OrderDate,OrderStatus FROM dbo.Orders
WHERE CustomerID=1 AND OrderDate>='2026-01-01' ORDER BY OrderDate DESC;
GO
