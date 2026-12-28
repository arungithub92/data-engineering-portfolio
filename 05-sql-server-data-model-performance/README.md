# SQL Server Data Model and Query Performance
**Stack:** SQL Server, T-SQL, stored procedures, views, indexing

Create a database named `DataEngineeringPortfolio`, then run scripts in order:
1. `sql/01_schema.sql`
2. `sql/02_sample_data.sql`
3. `sql/03_procedures_views.sql`
4. `sql/04_performance_queries.sql`

Use SQL Server Management Studio or Azure Data Studio. Compare actual execution plans and `STATISTICS IO/TIME` before and after the composite index; evaluate rather than assuming an index always improves every workload.
