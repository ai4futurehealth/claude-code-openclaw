#!/bin/bash
# Quick setup script for GitHub MCP integration with Claude Code
# Usage: ./setup_mcp_github.sh

set -e

echo "🔧 Setting up GitHub MCP for Claude Code..."

# Check if claude is installed
if ! command -v claude &> /dev/null; then
    echo "❌ Claude Code is not installed."
    echo "Install it with: curl -fsSL https://claude.ai/install.sh | bash"
    exit 1
fi

# Add GitHub MCP server
echo "📦 Adding GitHub MCP server..."
claude mcp add --transport http github https://api.githubcopilot.com/mcp/

echo "✅ GitHub MCP server added successfully!"
echo ""
echo "Next steps:"
echo "1. Run 'claude' to start Claude Code"
echo "2. Use '/mcp' to authenticate with GitHub"
echo "3. Try: 'Show me my open PRs'"
echo ""
echo "Available GitHub features:"
echo "  - PR reviews and management"
echo "  - Issue tracking"
echo "  - Code search"
echo "  - Repository operations"