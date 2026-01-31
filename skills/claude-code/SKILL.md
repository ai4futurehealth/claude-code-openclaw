---
name: claude-code
description: Use Claude Code for AI-powered coding assistance in terminal and browser. Install, configure browser control, connect MCP tools, debug web apps, automate browser tasks, and manage Claude Code sessions. Triggers on claude-code commands, browser automation requests, MCP server setup, or questions about AI coding tools.
---

# Claude Code Skill

This skill provides comprehensive guidance for using Claude Code, the AI-powered coding assistant that works in your terminal and integrates with your browser.

## Quick Start

### Installation (30 seconds)

Choose one installation method:

```bash
# Native Install (Recommended)
curl -fsSL https://claude.ai/install.sh | bash

# Homebrew (macOS)
brew install --cask claude-code

# WinGet (Windows)
winget install Anthropic.ClaudeCode
```

### Basic Usage

```bash
cd your-project
claude

# With browser control
claude --chrome

# With specific instructions
claude -p "Fix the bug in login.js"
```

## Core Capabilities

### 1. Terminal Coding Assistant

Claude Code analyzes your entire codebase and executes actions:

```bash
# Interactive mode
claude

# Direct prompt
claude -p "Add error handling to all API endpoints"

# Pipe logs for monitoring
tail -f app.log | claude -p "Alert me if errors appear"
```

### 2. Browser Automation

Connect Chrome for web debugging and testing:

```bash
# Start with Chrome integration
claude --chrome

# Example tasks:
"Test the login form on localhost:3000"
"Extract data from this website into a CSV"
"Debug why the button click isn't working"
```

### 3. MCP Tool Integration

Connect external tools and services:

```bash
# Add GitHub integration
claude mcp add --transport http github https://api.githubcopilot.com/mcp/

# Add database access
claude mcp add --transport stdio db -- npx -y @bytebase/dbhub \
  --dsn "postgresql://user:pass@host:5432/dbname"

# List configured servers
claude mcp list
```

## Common Workflows

### Web App Development

1. **Live debugging**: "Check console errors on localhost:3000"
2. **Form testing**: "Fill and submit the contact form with test data"
3. **Visual verification**: "Compare this page with the Figma design"
4. **Cross-browser testing**: "Test the checkout flow in Chrome"

### Code Generation

1. **Feature building**: "Implement user authentication with JWT"
2. **Refactoring**: "Convert this class component to React hooks"
3. **Test writing**: "Add unit tests for the payment module"
4. **Documentation**: "Generate API docs from the codebase"

### Data Tasks

1. **Web scraping**: "Extract product listings from this e-commerce site"
2. **Database queries**: "Find users who signed up last month"
3. **Report generation**: "Create a CSV of daily active users"
4. **API integration**: "Pull data from Stripe and update our database"

## MCP Server Examples

### Popular Integrations

- **GitHub**: Code reviews, issue management, PR creation
- **Slack**: Message history, channel management
- **Notion**: Page creation, database queries
- **Google Drive**: Document access, file management
- **Sentry**: Error monitoring, debugging

For detailed MCP setup, see [references/mcp-setup.md](references/mcp-setup.md).

## Browser Control Details

### Prerequisites

1. Install [Claude in Chrome extension](https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn)
2. Update to Claude Code v2.0.73+ and Extension v1.0.36+
3. Run `claude --chrome` to connect

### Advanced Browser Tasks

For complex browser automation patterns and troubleshooting, see [references/browser-automation.md](references/browser-automation.md).

## Tips and Best Practices

### Performance

- Use `claude -p` for one-off tasks to avoid interactive overhead
- Enable browser control only when needed (`--chrome`)
- Configure MCP servers at project scope for team sharing

### Security

- Review project-scoped MCP servers before approving
- Use environment variables for sensitive API keys
- Be cautious with browser automation on sensitive sites

### Team Collaboration

- Share MCP configs via `.mcp.json` in project root
- Document custom workflows in your project README
- Use consistent naming for MCP servers across the team

## Troubleshooting

### Common Issues

1. **Chrome not detected**: Restart both Claude Code and Chrome
2. **MCP auth failures**: Run `/mcp` to re-authenticate
3. **Command not found**: Ensure claude is in your PATH

### Getting Help

```bash
# Check version
claude --version

# View all commands
claude --help

# Interactive help
claude
> /help
```

## Scripts Available

- `setup_mcp_github.sh` - Quick GitHub MCP setup
- `browser_test_runner.py` - Automated browser testing framework
- `claude_code_health_check.sh` - Verify installation and connections

See [scripts/](scripts/) for all available automation tools.

## Advanced Topics

For detailed documentation on specific features:

- [MCP Setup Guide](references/mcp-setup.md) - Complete MCP configuration
- [Browser Automation Patterns](references/browser-automation.md) - Advanced browser control
- [Claude Code on Web](references/web-interface.md) - Using claude.ai/code
- [Enterprise Setup](references/enterprise.md) - Team and security configuration