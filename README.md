<h1 align="center">Solana Dataset Examples for Raydium Swaps and Raw Block Lookups</h1>

<p align="center">
  <b>Calculate daily swap volume for one Raydium pool, or find a transaction in a Solana block file.</b><br>
  <sub>Run both examples offline using the included synthetic fixtures. Each recipe includes its input, command and expected output. From <a href="https://nolimitnodes.com/products/trading-datasets">NoLimitNodes</a>.</sub>
</p>

<p align="center">
  <a href="./raydium/"><img alt="DuckDB" src="https://img.shields.io/badge/query-DuckDB-FFF000?style=flat-square"></a>
  <a href="./raw-blocks/"><img alt="Python" src="https://img.shields.io/badge/language-Python-3776AB?style=flat-square"></a>
  <a href="https://nolimitnodes.com/products/trading-datasets"><img alt="Powered by NoLimitNodes" src="https://img.shields.io/badge/powered%20by-NoLimitNodes-FBDE00?style=flat-square&amp;labelColor=000000"></a>
  <a href="https://solana.com"><img alt="Solana" src="https://img.shields.io/badge/chain-Solana-9945FF?style=flat-square"></a>
</p>

<p align="center"><a href="./raydium/">Raydium query</a> · <a href="./raw-blocks/">Block lookup</a> · <a href="#dataset-coverage">Dataset coverage</a></p>

---

## Quickstart

From the repository root, run either example.

```sh
(cd raydium && duckdb < volume.sql)
python3 raw-blocks/find_transaction.py raw-blocks/fixture example-signature
```

The query returns daily USD volumes of 19.75 and 3.00. The lookup returns `block_42.json transaction_index=0`.

## Dataset coverage

The fixtures illustrate the inputs each recipe needs. Check your export manifest for its schema.

| Task | Example | Product and coverage |
| --- | --- | --- |
| Calculate daily USD swap volume for one Raydium pool | [DuckDB recipe](raydium/) | [NoLimitNodes Trading Datasets](https://nolimitnodes.com/products/trading-datasets) |
| Find a transaction in a directory of block JSON files | [Python recipe](raw-blocks/) | [NoLimitNodes Historical Blocks](https://nolimitnodes.com/products/historical-blocks) |

## Related repositories

More open-source tools from NoLimitNodes:

- [pumpfun-historical-data](https://github.com/no-limit-nodes/pumpfun-historical-data): Pump.fun historical data sample with DuckDB backtesting recipes
- [hyperliquid-historical-data](https://github.com/no-limit-nodes/hyperliquid-historical-data): Hyperliquid historical data sample with DuckDB backtesting recipes
- [solana-block-archive-verifier](https://github.com/no-limit-nodes/solana-block-archive-verifier): Verify a Solana block archive against SHA-256 manifests

See [all NoLimitNodes repositories](https://github.com/no-limit-nodes).
