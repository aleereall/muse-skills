# Playwright Browser Automation for Web3 Tasks

Playwright is the go-to tool for automating browser interactions — wallet form submissions, game state manipulation, dApp testing, and web scraping with JS injection.

## Installation

```bash
pip install playwright
python -m playwright install-deps chromium
python -m playwright install chromium
```

## Key Patterns

### JS Injection (for game state manipulation, hooking fetch, etc.)

```python
page.evaluate(js_script)
# Or for scripts that need to run before page load:
page.add_init_script(js_script)
page.reload()
```

### Form Filling + Submit Loop

```python
for i, wallet in enumerate(wallets):
    addr = wallet['address']
    try:
        page.fill("input[type='text']", addr)
        page.click("button:has-text('Save')")
        results.append(f"✅ Submitted: {addr}")
    except Exception as e:
        results.append(f"❌ Failed: {addr} ({e})")
```

### Console Log Capture (for hooking fetch responses)

```python
page.on('console', msg => {
    text = msg.text()
    if 'PAYLOAD' in text or 'RESPON' in text:
        print(f"[LOG]: {text}")
})
```

### Proxy Integration

```python
browser = p.chromium.launch(
    proxy={'server': 'http://USER:PASS@IP:PORT'}
)
```

## Pitfalls

- **Timeout limits**: Foreground terminal calls max at 600s. For long runs (100+ wallets), use `background=true` + `notify_on_complete=true`.
- **Headless vs visible**: Use `headless=False` for debugging, `headless=True` for production automation.
- **JS injection timing**: Scripts that manipulate React state need the page fully loaded. Use `page.wait_for_load_state('networkidle')` before injecting.
- **fetch hooking**: To capture API requests, override `window.fetch` BEFORE the page makes requests. Use `add_init_script` + `reload`.
