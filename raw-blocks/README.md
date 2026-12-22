# Locate a transaction in a raw block window

From this directory run the Python 3 example.

```sh
python3 find_transaction.py fixture example-signature
```

Expected output is `block_42.json transaction_index=0`. The fixture is synthetic and contains only the fields used in the search. The search matches the first transaction signature and reports a zero-based index.

For a real window, extract the block files and supply their directory and the transaction ID. The script expects a block object with a transactions array and JSON-encoded transactions. For full JSON-RPC envelopes, unwrap the result object first. This sequential scan is intended for a bounded window.

For available slot ranges and delivery details see [NoLimitNodes Historical Blocks](https://nolimitnodes.com/products/historical-blocks).
