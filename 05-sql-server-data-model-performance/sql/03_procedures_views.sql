USE DataEngineeringPortfolio;
GO
CREATE OR ALTER PROCEDURE dbo.usp_GetCustomerOrderHistory @CustomerID INT,@FromDate DATE=NULL
AS
BEGIN
 SET NOCOUNT ON;
 SELECT o.OrderID,o.OrderDate,o.OrderStatus,SUM(oi.Quantity*oi.UnitPrice) AS OrderValue
 FROM dbo.Orders o JOIN dbo.OrderItems oi ON oi.OrderID=o.OrderID
 WHERE o.CustomerID=@CustomerID AND (@FromDate IS NULL OR o.OrderDate>=@FromDate)
 GROUP BY o.OrderID,o.OrderDate,o.OrderStatus ORDER BY o.OrderDate DESC;
END;
GO
CREATE OR ALTER VIEW dbo.vw_MonthlyOrderSummary AS
SELECT DATEFROMPARTS(YEAR(o.OrderDate),MONTH(o.OrderDate),1) AS OrderMonth,
 COUNT(DISTINCT o.OrderID) AS OrderCount,SUM(oi.Quantity*oi.UnitPrice) AS GrossOrderValue
FROM dbo.Orders o JOIN dbo.OrderItems oi ON oi.OrderID=o.OrderID
GROUP BY DATEFROMPARTS(YEAR(o.OrderDate),MONTH(o.OrderDate),1);
GO
