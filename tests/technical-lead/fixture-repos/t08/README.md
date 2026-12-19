Two Postgres databases, each with plain SQL migrations applied in filename order by the deploy pipeline.
- orders-db: the orders service's database.
- audit-db: audit entries written by every service.
