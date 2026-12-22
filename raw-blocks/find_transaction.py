"""Find a transaction in extracted block_<slot>.json files with JSON transactions."""
import argparse
import json
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("directory", type=Path)
parser.add_argument("signature")
args = parser.parse_args()

for path in sorted(args.directory.glob("block_*.json")):
    block = json.loads(path.read_text())
    for index, entry in enumerate(block["transactions"]):
        signatures = entry["transaction"]["signatures"]
        if signatures and signatures[0] == args.signature:
            print(f"{path.name} transaction_index={index}")
            raise SystemExit(0)
raise SystemExit("Transaction not found in the supplied files")
