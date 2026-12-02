# Windows MCP Desktop Automation

- Use this skill only on a Windows 10 or Windows 11 machine, and only when the user asks an agent to drive that Windows desktop, open apps, click UI elements, or test a Windows app.
- Never try to install or run this server on Linux or macOS, and never try it in this VM, because it needs Windows UI Automation and Python 3.14 or newer.
- Prefer this skill for native Windows apps, and prefer a browser skill when the task lives entirely inside a web page.

## Know the hard limits

- Read the limits before you promise anything, because this server runs on the user's own Windows machine and nowhere else.
- Check that the machine runs Windows 10 or Windows 11 and Python 3.14 or newer, because earlier versions are not supported.
- Know that the server has full system access, so a wrong click, a wrong PowerShell command, or a wrong registry edit can change or delete data.
- Know that the server cannot play video games, and that its Type tool types text as a whole, so it is not meant for programming inside an IDE.

## Set up on Windows

- Install the uv package manager on the Windows machine first, and check its version before you continue.
- Start the server on demand with the command below, and restart it once if the first run times out while dependencies install.

```text
uvx windows-mcp serve
```

- Install it as a background task only when the user explicitly asks for a server at every login, and tell the user it creates a scheduled task named windows-mcp-server.
- Add the server to the MCP client with the standard config below, and restart the client after saving the config.

```json
{
  "mcpServers": {
    "windows-mcp": {
      "command": "uvx",
      "args": ["windows-mcp", "serve"]
    }
  }
}
```

- Turn telemetry off when the user asks for it, and record that choice in the project notes.

## Drive the desktop safely

- Ask the user before every destructive or irreversible step, and name the app, the action, and the target in the question.
- Capture first with Screenshot when you need visual context, and with Snapshot when you need clickable element ids, because guessing coordinates wastes steps.
- Click and type by element id from the snapshot, not by raw coordinates, and re-capture after each state-changing action.
- Use the DOM mode for browser automation when the task is a web page inside Chrome, Edge, or Firefox, because it filters out browser chrome and keeps the snapshot clean.
- Use PowerShell only for commands the user approved, and read the output before you run the next command.
- Use the FileSystem and Registry tools only on paths and keys the user named, and never browse the whole drive looking for secrets.
- Release desktop control when the task ends, and tell the user they can take control back at any time by moving the mouse or pressing the takeover shortcut.

## Lock down remote access

- Keep the server on localhost unless the user explicitly asks for remote access, and never expose it to the internet without authentication.
- Turn on the access controls the server offers before any remote use, and keep the allowlist narrow.
- Never share a remote URL, a token, or a password in chat, and rotate any credential the user suspects is leaked.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Windows-MCP](https://github.com/CursorTouch/Windows-MCP) for the tool list, the security policy, and the client setup guides.
- [Windows-Use](https://pypi.org/project/windows-use/) for the agent built on top of this server.

## Alternatives for better results

- Use Cua Driver when the user needs desktop automation on macOS or Linux as well as Windows, because this server is Windows only.
- Use Playwright MCP when the task is only a web page, because it needs no desktop access at all.
