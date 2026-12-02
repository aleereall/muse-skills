# Proxy Configuration for Bug Bounty Recon

Residential/datacenter proxies are essential for recon at scale — rate limit avoidance, geo-bypass, and IP rotation.

## Geonode Residential Proxy (Common Pattern)

Geonode exports proxy lists in `ip:port:user:pass` format. Parse and configure:

```bash
# Parse: 92.204.164.15:9000:geonode_USER-type-residential:PASS
PROXY_IP="92.204.164.15"
PROXY_PORT="9000"
PROXY_USER="geonode_XXX-type-residential"
PROXY_PASS="xxx-xxx-xxx-xxx"

# Set as environment variables (affects curl, httpx, nuclei, etc.)
export HTTP_PROXY="http://${PROXY_USER}:${PROXY_PASS}@${PROXY_IP}:${PROXY_PORT}"
export HTTPS_PROXY="http://${PROXY_USER}:${PROXY_PASS}@${PROXY_IP}:${PROXY_PORT}"
```

## Verification

```bash
# Test proxy — should show proxy IP, not your real IP
curl -s --proxy "http://${PROXY_USER}:${PROXY_PASS}@${PROXY_IP}:${PROXY_PORT}" https://api.ipify.org?format=json

# Compare with direct (real IP)
curl -s https://api.ipify.org?format=json
```

## Persistence

Add to `~/.bashrc` for survival across terminal sessions:

```bash
echo 'export HTTP_PROXY="http://USER:PASS@IP:PORT"' >> ~/.bashrc
echo 'export HTTPS_PROXY="http://USER:PASS@IP:PORT"' >> ~/.bashrc
```

## Using with Recon Tools

Most Go-based tools and curl respect `HTTP_PROXY`/`HTTPS_PROXY` env vars automatically. For explicit control:

```bash
# httpx with explicit proxy
httpx -l targets.txt -proxy http://USER:PASS@IP:PORT

# nuclei with proxy
nuclei -l targets.txt -proxy http://USER:PASS@IP:PORT

# Playwright browser automation with proxy
python3 -c "
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(proxy={'server': 'http://USER:PASS@IP:PORT'})
    page = browser.new_page()
    page.goto('https://api.ipify.org')
    print(page.inner_text('body'))
    browser.close()
"
```

## Disabling Proxy Temporarily

```bash
unset HTTP_PROXY HTTPS_PROXY
```

## Pitfalls

- **`.bashrc` source from terminal**: `source ~/.bashrc` inside the Hermes gateway process may be blocked (SIGTERM propagation). Use `export` per-command instead, or append to `.bashrc` and open a new terminal.
- **Raw IP URLs**: Security scanners may flag proxy URLs with raw IPs. This is expected — residential proxies use IP:port, not domains.
- **Proxy rotation**: Single geonode endpoint may rotate IPs automatically (residential pool). For sticky sessions, check provider docs.
- **Bandwidth limits**: Geonode residential plans have bandwidth caps (e.g. 1TB/7 days). Monitor usage on large scans.
