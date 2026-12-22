# Daily swap volume for one Raydium pool

From this directory run DuckDB against the included synthetic Parquet fixture.

```sh
duckdb < volume.sql
```

| UTC day | Swaps | USD volume |
| --- | ---: | ---: |
| 2026-01-01 | 2 | 19.75 |
| 2026-01-02 | 1 | 3.00 |

The CSV alongside the fixture contains its source rows. For a real Parquet export, map your documented fields to UTC day, pool address and one USD value per swap. Count each swap once. Adding both legs double-counts volume. Check missing prices before interpreting totals.

For program availability, dates and pricing, see [NoLimitNodes Trading Datasets](https://nolimitnodes.com/products/trading-datasets).
