# EVM RPC Endpoints — Public/Free

40+ EVM chains (L1 + L2) with public RPC endpoints. File stored at `/root/rpc_endpoints.json`.

## Supported Chains

| Chain | Chain ID | Currency | Key RPC |
|-------|----------|----------|---------|
| Ethereum | 1 | ETH | `https://eth.llamarpc.com` |
| Ethereum Sepolia | 11155111 | ETH | `https://rpc.sepolia.org` |
| BNB Smart Chain | 56 | BNB | `https://bsc-dataseed.binance.org` |
| Polygon | 137 | MATIC | `https://polygon-rpc.com` |
| Arbitrum One | 42161 | ETH | `https://arb1.arbitrum.io/rpc` |
| Optimism | 10 | ETH | `https://mainnet.optimism.io` |
| Base | 8453 | ETH | `https://mainnet.base.org` |
| Avalanche | 43114 | AVAX | `https://api.avax.network/ext/bc/C/rpc` |
| Fantom | 250 | FTM | `https://rpc.ftm.tools` |
| Gnosis | 100 | xDAI | `https://rpc.gnosischain.com` |
| Celo | 42220 | CELO | `https://forno.celo.org` |
| Moonbeam | 1284 | GLMR | `https://rpc.api.moonbeam.network` |
| Blast | 81457 | ETH | `https://rpc.blast.io` |
| zkSync Era | 324 | ETH | `https://mainnet.era.zksync.io` |
| Linea | 59144 | ETH | `https://rpc.linea.build` |
| Scroll | 534352 | ETH | `https://rpc.scroll.io` |
| Mantle | 5000 | MNT | `https://rpc.mantle.xyz` |
| Cronos | 25 | CRO | `https://evm.cronos.org` |
| Metis | 1088 | METIS | `https://andromeda.metis.io/?owner=1088` |
| Canto | 7700 | CANTO | `https://canto.gravitychain.io` |
| Rootstock | 30 | RBTC | `https://public-node.rsk.co` |
| Aurora | 1313161554 | ETH | `https://mainnet.aurora.dev` |
| Kava | 2222 | KAVA | `https://evm.kava.io` |
| IoTeX | 4689 | IOTX | `https://babel-api.mainnet.iotex.io` |
| Astar | 592 | ASTR | `https://evm.astar.network` |
| Conflux eSpace | 1030 | CFX | `https://rpc.confluxnetwork.org` |
| WEMIX | 1111 | WEMIX | `https://api.wemix.com` |
| Telos | 40 | TLOS | `https://mainnet.telos.net/evm` |
| XDC | 50 | XDC | `https://rpc.xdcrpc.com` |
| Filecoin | 314 | FIL | `https://api.chain.love` |
| Harmony | 1666600000 | ONE | `https://api.harmony.one` |
| Oasis Sapphire | 23294 | ROSE | `https://sapphire.oasis.io` |
| Syscoin | 57 | SYS | `https://rpc.syscoin.org` |
| Energy Web | 246 | EWT | `https://rpc.energyweb.org` |
| Bob | 60808 | ETH | `https://gnosis-chadchain.com/rpc` |
| Robinhood Chain | 4663 | ETH | `https://rpc.mainnet.chain.robinhood.com` |

## Usage in Scripts

```python
import json
with open('/root/rpc_endpoints.json') as f:
    chains = json.load(f)

# Get Ethereum RPC
rpc = chains['ethereum']['rpc'][0]  # First available endpoint
chain_id = chains['ethereum']['chain_id']
```

## Pitfalls

- **Public RPC rate limits**: Free endpoints have rate limits (10-50 req/s). For heavy usage, use dedicated endpoints (Alchemy, Infura, QuickNode).
- **Multiple endpoints per chain**: Each chain has 2-5 fallback RPCs. If one fails, try the next in the list.
- **Chain ID must match**: When building transactions, always use the chain_id from this file, not hardcoded.
- **Robinhood Chain**: Less standard — may need dedicated RPC for reliability.
