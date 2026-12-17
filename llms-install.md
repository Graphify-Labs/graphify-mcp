# Install Graphify MCP (instructions for AI agents)

These steps are for an AI agent, such as Cline, that is adding Graphify to its own MCP settings. Follow them in order.

Graphify is a hosted remote MCP server. There is nothing to clone, build, or install, and no API key. The user signs in with OAuth in the browser.

- **Server name:** `graphify`
- **URL:** `https://api.graphify.com/mcp`
- **Transport:** Streamable HTTP
- **Authentication:** OAuth in the browser, done by the user. Do not add an `Authorization` header or any other header.

## Before you start

The user needs a Graphify account, access to a workspace, and at least one repository whose status is **Indexed**. If they have none, tell them to sign in or create a free account at https://app.graphify.com, connect a repository, and wait for indexing to finish. Do not create an account or sign in for them.

## Add the server in Cline (VS Code and other IDE extensions)

Edit Cline's MCP settings file and add this entry under `mcpServers`. Keep every server that is already there. The file is `~/.cline/data/settings/cline_mcp_settings.json` (on Windows, `%USERPROFILE%\.cline\data\settings\cline_mcp_settings.json`); the extension opens the same file from MCP Servers, then Configure, then Configure MCP Servers. Cline reloads it when it is saved.

```json
{
  "mcpServers": {
    "graphify": {
      "type": "streamableHttp",
      "url": "https://api.graphify.com/mcp"
    }
  }
}
```

Set `"type": "streamableHttp"` explicitly. Without it, Cline treats a URL entry as a legacy SSE server.

The same server can be added by hand from the **Remote Servers** tab: name it `graphify`, enter `https://api.graphify.com/mcp`, and choose **Streamable HTTP**.

## Add the server in Cline CLI

```bash
cline mcp add graphify https://api.graphify.com/mcp --transport http
```

## Sign in

The server reports that OAuth is required until the user signs in. Ask the user to complete it themselves:

- **IDE extension:** in MCP Servers, the `graphify` row shows **Authenticate**. The user clicks it and finishes the Graphify sign-in in the browser.
- **CLI:** the user runs `cline mcp`, chooses **Authorize OAuth** for `graphify`, and finishes the sign-in in the browser.

Never ask for, paste, or store a password or token.

## Verify

The connection works only when Cline lists Graphify's tools under the server. Then:

1. Call `list_workspaces` and `list_repositories`, and ask the user which repository to use.
2. Answer one question about that repository's code with a Graphify tool, such as `query_graph` or `graphify_find`, and cite the returned file and line.

Do not tell the user the setup succeeded before the tools are listed and one call has returned.

## Troubleshooting

| What you see | What to do |
| --- | --- |
| Asked for an API key | Graphify uses OAuth. Remove any header and authenticate again. |
| Server shows a 401 or "unauthenticated" | The user has not finished sign-in. Use Authenticate (extension) or Authorize OAuth (CLI). |
| No repositories listed | Nothing is indexed in the selected workspace yet. Check https://app.graphify.com. |
| Connection fails as SSE | Set `"type": "streamableHttp"` on the entry. |

Full guide: https://docs.graphify.com/integrations/other-agents#how-do-i-use-graphify-with-cline
