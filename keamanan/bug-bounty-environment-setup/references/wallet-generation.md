# EVM Wallet Generation at Scale

Generate multiple Ethereum/EVM-compatible wallets for testing, airdrop prep, or bot deployment.

## Script

```python
from eth_account import Account
Account.enable_unaudited_hdwallet_features()

from mnemonic import Mnemonic
num = 100  # adjust as needed
mnemo = Mnemonic("english")
lines = []
for i in range(num):
    words = mnemo.generate(strength=128)
    acct = Account.from_mnemonic(words)
    addr = acct.address
    priv = acct.key.hex()
    lines.append(f"{i+1},{addr},{priv},{words}")

output_file = "/root/wallets.txt"
with open(output_file, "w") as f:
    f.write("no,address,private_key,mnemonic\n")
    f.write("\n".join(lines) + "\n")
print(f"✅ {num} wallets saved to {output_file}")
```

## Dependencies

```bash
pip install web3 mnemonic
```

## Pitfalls

- **`Account.from_mnemonic` returns `LocalAccount`**, not a tuple. Use `acct = Account.from_mnemonic(words)` directly, then `acct.address` and `acct.key.hex()`.
- **HD wallet features disabled by default**: Must call `Account.enable_unaudited_hdwallet_features()` before using mnemonic functions.
- **`mnemonic` package not installed by web3**: Install separately via `pip install mnemonic`.
- **`pysha3` build failure**: Can be ignored — web3 uses pycryptodome for hashing internally. No need to install pysha3.
- **Do not store private keys in chat or logs**: When delivering wallet files to user, use `MEDIA:/path/to/file` — never paste raw private keys inline.
- **Security**: `chmod 600` the output file. Treat all generated wallets as disposable — never use for main funds.
