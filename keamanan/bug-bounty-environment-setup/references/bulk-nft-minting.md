# Bulk NFT Minting — Multi-Wallet Script

Script for minting NFTs across multiple EVM wallets in one run. Useful for whitelisting, airdrop claiming, or testing contract interactions at scale.

## Script Location

`/root/bulk_mint.py`

## Usage

```bash
# Dry run (check balances, no tx)
python3 /root/bulk_mint.py \
  --contract 0x... \
  --rpc https://rpc... \
  --function mint \
  --price 0 \
  --dry-run

# Real mint
python3 /root/bulk_mint.py \
  --contract 0xABC... \
  --rpc https://rpc.mainnet.chain.robinhood.com \
  --function mint \
  --price 0 \
  --quantity 1 \
  --gas 200000 \
  --max-fee 5 \
  --count 100 \
  --delay 2
```

## Supported Function Types

| Function | Description | ABI |
|----------|-------------|-----|
| `mint` | Free mint, no args | `mint() -> bool` |
| `mint_address` | Mint to specific address | `mint(address) -> uint256` |
| `mintTo` | Mint to address + quantity | `mintTo(address,uint256) -> uint256` |
| `claim` | Claim with quantity | `claim(uint256) -> ()` |
| `mint_price` | Paid mint with quantity | `mint(uint256) payable -> ()` |
| `allowlistMint` | Allowlist with merkle proof | `allowlistMint(uint256,bytes32[]) payable -> ()` |

## Wallet File Format

Expects CSV at `/root/wallets.txt` (or `/root/wallets10.txt`):

```csv
no,address,private_key,mnemonic
1,0x...,0x...,word word word...
```

## RPC Endpoints

Use `/root/rpc_endpoints.json` for 40+ EVM chain RPC URLs. See `references/evm-rpc-endpoints.md`.

## Output

Results saved to `/root/mint_results.json`:

```json
[
  {"index": 1, "address": "0x...", "status": "✅ SUCCESS", "tx_hash": "0x...", "gas_used": 150000},
  {"index": 2, "address": "0x...", "status": "❌ FAILED", "tx_hash": "0x...", "gas_used": 0}
]
```

## Pitfalls

- **Gas funding**: Each wallet needs native currency for gas. Fund them before minting.
- **Contract ABI mismatch**: The script has common mint ABIs built-in, but custom contracts may have different signatures. Check the contract's verified source on Etherscan for exact function signature.
- **Nonce errors**: If minting too fast from same wallet, nonce collision can occur. Use `--delay` parameter.
- **Dry run first**: Always run with `--dry-run` to verify wallet balances and RPC connectivity before real minting.
- **Mint + List flow**: For full mint → list → sell workflow, the script handles minting only. Listing on OpenSea/Blur requires separate approve + createListing transactions.
