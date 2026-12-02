#!/usr/bin/env python3
"""
Bulk NFT Mint Script — Multi-wallet
Usage: python3 bulk_mint.py --contract 0x... --rpc https://... --function mint --price 0 --count 10

Always run with --dry-run first to verify wallets and balances.
"""

import argparse
import csv
import time
import json
from web3 import Web3
from eth_account import Account

MINT_ABIS = {
    "mint": [{"name": "mint", "type": "function", "stateMutability": "nonpayable", "inputs": [], "outputs": [{"type": "bool"}]}],
    "mintTo": [{"name": "mintTo", "type": "function", "stateMutability": "nonpayable", "inputs": [{"name": "to", "type": "address"}, {"name": "quantity", "type": "uint256"}], "outputs": [{"type": "uint256"}]}],
    "mint_address": [{"name": "mint", "type": "function", "stateMutability": "nonpayable", "inputs": [{"name": "to", "type": "address"}], "outputs": [{"type": "uint256"}]}],
    "claim": [{"name": "claim", "type": "function", "stateMutability": "nonpayable", "inputs": [{"name": "quantity", "type": "uint256"}], "outputs": []}],
    "mint_price": [{"name": "mint", "type": "function", "stateMutability": "payable", "inputs": [{"name": "quantity", "type": "uint256"}], "outputs": []}],
    "allowlistMint": [{"name": "allowlistMint", "type": "function", "stateMutability": "payable", "inputs": [{"name": "quantity", "type": "uint256"}, {"name": "proof", "type": "bytes32[]"}], "outputs": []}],
}


def load_wallets(filepath, count=None):
    wallets = []
    with open(filepath, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            wallets.append({"address": row.get("address", ""), "private_key": row.get("private_key", "")})
            if count and len(wallets) >= count:
                break
    return wallets


def mint_nft(w3, wallet, contract_address, abi, function_name, price_eth, quantity, gas_limit, max_fee_gwei):
    account = Account.from_key(wallet["private_key"])
    contract = w3.eth.contract(address=Web3.to_checksum_address(contract_address), abi=abi)
    func = getattr(contract.functions, function_name)

    if function_name in ["mint"]:
        tx_build = func()
    elif function_name in ["mint_address", "mintTo"]:
        tx_build = func(account.address, quantity if function_name == "mintTo" else 0)
    elif function_name in ["claim", "mint_price"]:
        tx_build = func(quantity)
    else:
        tx_build = func()

    nonce = w3.eth.get_transaction_count(account.address)
    gas_price = w3.to_wei(max_fee_gwei, "gwei")
    tx = tx_build.build_transaction({
        "from": account.address, "nonce": nonce, "gas": gas_limit,
        "gasPrice": gas_price, "value": w3.to_wei(price_eth, "ether"),
        "chainId": w3.eth.chain_id,
    })
    signed = account.sign_transaction(tx)
    tx_hash = w3.eth.send_raw_transaction(signed.raw_transaction)
    receipt = w3.eth.wait_for_transaction_receipt(tx_hash, timeout=120)
    return tx_hash.hex(), receipt["status"], receipt["gasUsed"]


def main():
    parser = argparse.ArgumentParser(description="Bulk NFT Mint Script")
    parser.add_argument("--contract", required=True, help="NFT contract address")
    parser.add_argument("--rpc", required=True, help="RPC URL")
    parser.add_argument("--function", default="mint", choices=list(MINT_ABIS.keys()))
    parser.add_argument("--price", type=float, default=0, help="Mint price in ETH")
    parser.add_argument("--quantity", type=int, default=1)
    parser.add_argument("--gas", type=int, default=200000)
    parser.add_argument("--max-fee", type=float, default=5, help="Max gas fee in Gwei")
    parser.add_argument("--count", type=int, default=None)
    parser.add_argument("--wallets", default="/root/wallets.txt")
    parser.add_argument("--delay", type=float, default=2.0)
    parser.add_argument("--dry-run", action="store_true")

    args = parser.parse_args()
    w3 = Web3(Web3.HTTPProvider(args.rpc))
    if not w3.is_connected():
        print(f"Cannot connect to RPC: {args.rpc}")
        return

    print(f"Connected to chain ID: {w3.eth.chain_id}")
    print(f"Contract: {args.contract} | Function: {args.function} | Price: {args.price} ETH")
    print(f"Dry run: {args.dry_run}")

    wallets = load_wallets(args.wallets, args.count)
    print(f"Loaded {len(wallets)} wallets")

    abi = MINT_ABIS[args.function]
    results = []

    for i, wallet in enumerate(wallets):
        addr = wallet["address"]
        print(f"[{i+1}/{len(wallets)}] {addr[:10]}...{addr[-6:]}")
        try:
            if args.dry_run:
                balance = w3.eth.get_balance(Web3.to_checksum_address(addr))
                print(f"  DRY RUN - Balance: {w3.from_wei(balance, 'ether'):.4f} ETH")
                results.append({"index": i+1, "address": addr, "status": "dry_run"})
            else:
                tx_hash, status, gas_used = mint_nft(w3, wallet, args.contract, abi, args.function.split("_")[0], args.price, args.quantity, args.gas, args.max_fee)
                print(f"  {'SUCCESS' if status == 1 else 'FAILED'} - TX: {tx_hash[:20]}...")
                results.append({"index": i+1, "address": addr, "status": status, "tx_hash": tx_hash, "gas_used": gas_used})
        except Exception as e:
            print(f"  ERROR: {str(e)[:100]}")
            results.append({"index": i+1, "address": addr, "status": f"error: {str(e)[:100]}"})
        if args.delay > 0 and i < len(wallets) - 1:
            time.sleep(args.delay)

    with open("/root/mint_results.json", "w") as f:
        json.dump(results, f, indent=2)
    success = sum(1 for r in results if r.get("status") == 1)
    print(f"\nSuccess: {success}/{len(wallets)} | Results: /root/mint_results.json")


if __name__ == "__main__":
    main()
