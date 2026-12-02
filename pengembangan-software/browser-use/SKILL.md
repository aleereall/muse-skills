# Browser Use AI Browser Agent

- Use this skill when the user asks an agent to do a multi-step task in a real browser, such as booking, shopping, filling a form, or scraping a site that needs JavaScript.
- Prefer the browser tools Muse already has for a one-off read, check, or search of a public page.
- Prefer Browser Use when the task needs the model to plan, click, type, and judge its own progress in a live browser session.

## Choose the path

- Choose the cloud path when the user wants the fastest start with no local browser and no model setup, and accepts paying per browser hour.
- Choose the CLI path when the user wants to automate their own browser tasks from a coding agent on their own machine.
- Choose the Python library path when the user wants to build the agent into their own code with custom tools and typed results.
- Pin the exact version in every path, because Browser Use releases move fast and can break the API.

## Set up the cloud path

- Create an account on Browser Use Cloud and sign in once, because the default model and the default cloud browser both need the same key.
- Run the login command below once, and let it save the key, because copying a key by hand is not needed.

```text
browser-use login
```

- Keep the key out of chat, files, and logs, and never paste it anywhere.
- Know the cost before a long run, because cloud browsers bill per browser hour and new signups get a small credit only.

## Set up the local path

- Check that Python 3.11 or newer is installed before you install anything.
- Install the exact pinned version below in a virtual environment, never globally and never with an unpinned version.

```text
pip install 'browser-use==1.0.9'
```

- Install the CLI the same way with the tool installer when the user wants the CLI path, and register its skill with the skill install command.
- Run the doctor command when setup or connection fails, and follow its output before you retry.
- Use a fresh local Chromium for throwaway tasks, because it starts with its own temporary profile and deletes it afterwards.
- Use the user's open Chrome only when the user explicitly asks for their logins, and warn them that the browser opens a local debugging port with no authentication.

## Run a task safely

- State the task in one sentence and name the site before you start, and ask the user before any login, purchase, or form submit.
- Pass secrets through the sensitive data mechanism only, and never type a password as plain text in the task.
- Restrict the browser to the domains the task needs when the site list is known, and block private IP addresses for untrusted sites.
- Turn telemetry off when the user asks for it, and record that choice in the project notes.
- Never share the cloud live view link, because anyone with the link can control the browser.
- Read the judge result after a run, because it reports success, the failure reason, and whether a bot block or a CAPTCHA appeared.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Browser Use](https://github.com/browser-use/browser-use) for the library, the CLI, the quickstart, and the migration guide.
- [Browser Use Docs](https://docs.browser-use.com) for the cloud API, the hosted agent, and pricing.

## Alternatives for better results

- Use Playwright MCP when the task is deterministic clicking and typing with no planning, because it is lighter than a full agent loop.
- Use Stagehand when the task is mainly extracting structured data with a schema, because its extract step validates the result.
