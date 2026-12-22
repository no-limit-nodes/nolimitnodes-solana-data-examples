# Daily swap volume for one Raydium pool

From this directory run DuckDB against the included synthetic CSV.

```sh
duckdb < volume.sql
```

| UTC day | Swaps | USD volume |
| --- | ---: | ---: |
| 2026-01-01 | 2 | 19.75 |
| 2026-01-02 | 1 | 3.00 |

For a real Parquet export, use DuckDB's read_parquet and map your documented fields to UTC day, pool address and one USD value per swap. Count each swap once. Adding both legs double-counts volume. Check missing prices before interpreting totals.

For program availability, dates and pricing, see [NoLimitNodes Trading Datasets](https://nolimitnodes.com/products/trading-datasets).
