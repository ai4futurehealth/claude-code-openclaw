# MCP (Model Context Protocol) Setup Guide

## Overview

MCP enables Claude Code to connect to external tools and data sources, extending its capabilities beyond basic coding assistance.

## Installation Methods

### 1. HTTP Servers (Recommended for Cloud Services)

```bash
# Basic syntax
claude mcp add --transport http <name> <url>

# With authentication
claude mcp add --transport http api https://api.example.com/mcp \
  --header "Authorization: Bearer YOUR_TOKEN"

# Multiple headers
claude mcp add --transport http secure-api https://api.company.com/mcp \
  --header "Authorization: Bearer TOKEN" \
  --header "X-API-Version: v2"
```

### 2. SSE (Server-Sent Events) Servers

```bash
# Basic SSE connection
claude mcp add --transport sse streaming https://stream.example.com/sse

# With authentication
claude mcp add --transport sse live-data https://data.company.com/sse \
  --header "X-API-Key: YOUR_KEY"
```

### 3. Stdio Servers (Local Tools)

```bash
# Local executable
claude mcp add --transport stdio local-tool -- /usr/local/bin/tool

# NPM package
claude mcp add --transport stdio fs -- npx -y @modelcontextprotocol/server-filesystem

# With environment variables
claude mcp add --transport stdio db \
  --env DATABASE_URL=postgres://localhost/mydb \
  -- npx -y db-server
```

## Popular MCP Servers

### GitHub
```bash
claude mcp add --transport http github https://api.githubcopilot.com/mcp/
# Features: PR reviews, issue management, code search
```

### Slack
```bash
claude mcp add --transport http slack https://mcp.slack.com/api
# Features: Message history, channel management, user lookup
```

### Notion
```bash
claude mcp add --transport http notion https://mcp.notion.com/mcp
# Features: Page creation, database queries, content updates
```

### Google Drive
```bash
claude mcp add --transport http gdrive https://mcp.googleapis.com/drive
# Features: File access, document creation, folder management
```

### PostgreSQL
```bash
claude mcp add --transport stdio postgres -- npx -y @bytebase/dbhub \
  --dsn "postgresql://user:pass@host:5432/dbname"
# Features: Query execution, schema inspection, data export
```

### Sentry
```bash
claude mcp add --transport http sentry https://mcp.sentry.dev/mcp
# Features: Error tracking, performance monitoring, issue details
```

### Airtable
```bash
claude mcp add --transport stdio airtable \
  --env AIRTABLE_API_KEY=YOUR_KEY \
  -- npx -y airtable-mcp-server
# Features: Record management, base operations, view queries
```

## Configuration Scopes

### Local Scope (Default)
```bash
# Only available in current project
claude mcp add --transport http api https://api.example.com
```

### Project Scope
```bash
# Shared with team via .mcp.json
claude mcp add --transport http api --scope project https://api.example.com
```

### User Scope
```bash
# Available across all projects
claude mcp add --transport http api --scope user https://api.example.com
```

## Managing MCP Servers

### List All Servers
```bash
claude mcp list
```

### Get Server Details
```bash
claude mcp get github
```

### Remove a Server
```bash
claude mcp remove github
```

### Check Status (Within Claude Code)
```
/mcp
```

## Authentication Patterns

### OAuth 2.0
Many servers support OAuth authentication:
1. Add the server
2. Run `/mcp` in Claude Code
3. Click "Authenticate" for the server
4. Follow the OAuth flow in your browser

### API Keys
```bash
# Via header
claude mcp add --transport http api https://api.example.com \
  --header "X-API-Key: YOUR_KEY"

# Via environment variable
claude mcp add --transport stdio tool \
  --env API_KEY=YOUR_KEY \
  -- ./tool
```

### Bearer Tokens
```bash
claude mcp add --transport http api https://api.example.com \
  --header "Authorization: Bearer YOUR_TOKEN"
```

## Team Configuration

### Creating Shared Config
```bash
# Add server with project scope
claude mcp add --transport http github --scope project https://api.githubcopilot.com/mcp/

# Creates/updates .mcp.json in project root
```

### .mcp.json Format
```json
{
  "mcpServers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/"
    },
    "database": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@bytebase/dbhub"],
      "env": {
        "DATABASE_URL": "${DATABASE_URL}"
      }
    }
  }
}
```

### Environment Variable Expansion
```json
{
  "mcpServers": {
    "api": {
      "type": "http",
      "url": "${API_BASE_URL:-https://api.example.com}/mcp",
      "headers": {
        "Authorization": "Bearer ${API_TOKEN}"
      }
    }
  }
}
```

## Advanced Features

### Dynamic Tool Updates
MCP servers can update their available tools without reconnection:
- Supports list_changed notifications
- Claude Code auto-refreshes capabilities
- No manual intervention needed

### Tool Search Optimization
When you have many MCP servers:
- Tools load on-demand instead of upfront
- Reduces context window usage
- Automatic when tools exceed 10% of context

Configure threshold:
```bash
# Set to 5% threshold
ENABLE_TOOL_SEARCH=auto:5 claude

# Always enable
ENABLE_TOOL_SEARCH=true claude

# Disable
ENABLE_TOOL_SEARCH=false claude
```

### MCP as Commands
Access MCP prompts as Claude Code commands:
1. Servers can expose prompt templates
2. Access via `/mcp <server> <prompt>`
3. Example: `/mcp github create-pr`

### Using Resources
Reference MCP resources with @ mentions:
```
@github:pr/123
@notion:page/meeting-notes
@gdrive:file/report.pdf
```

## Troubleshooting

### Server Not Responding
1. Check server status: `/mcp`
2. Verify URL/command is correct
3. Test authentication separately
4. Check network connectivity

### Authentication Issues
1. Re-authenticate: `/mcp` → "Authenticate"
2. Verify API keys/tokens are valid
3. Check token permissions/scopes
4. Try removing and re-adding server

### Performance Issues
1. Enable tool search for many servers
2. Use project scope to avoid duplicates
3. Remove unused servers
4. Check server response times

## Security Best Practices

### API Key Management
- Use environment variables, not hardcoded values
- Rotate keys regularly
- Use read-only keys when possible
- Limit key scopes/permissions

### Server Trust
- Verify server URLs before adding
- Review project .mcp.json files
- Use official MCP server endpoints
- Audit server permissions

### Team Security
- Document approved servers
- Use managed MCP configs for enterprises
- Review third-party server code
- Monitor server access logs