#!/bin/bash
# Health check script for Claude Code installation
# Usage: ./claude_code_health_check.sh

echo "🔍 Claude Code Health Check"
echo "=========================="
echo ""

# Check Claude Code installation
echo "1. Claude Code Installation:"
if command -v claude &> /dev/null; then
    VERSION=$(claude --version 2>/dev/null || echo "unknown")
    echo "   ✅ Installed: $VERSION"
else
    echo "   ❌ Not installed"
    echo "   Install: curl -fsSL https://claude.ai/install.sh | bash"
fi
echo ""

# Check Node.js (often required for MCP servers)
echo "2. Node.js:"
if command -v node &> /dev/null; then
    NODE_VERSION=$(node --version)
    echo "   ✅ Installed: $NODE_VERSION"
else
    echo "   ⚠️  Not installed (needed for some MCP servers)"
fi
echo ""

# Check Chrome (for browser automation)
echo "3. Google Chrome:"
if [[ "$OSTYPE" == "darwin"* ]]; then
    if [ -d "/Applications/Google Chrome.app" ]; then
        echo "   ✅ Installed"
    else
        echo "   ⚠️  Not found (needed for browser automation)"
    fi
elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
    if command -v google-chrome &> /dev/null || command -v google-chrome-stable &> /dev/null; then
        echo "   ✅ Installed"
    else
        echo "   ⚠️  Not found (needed for browser automation)"
    fi
else
    echo "   ℹ️  Check manually on Windows"
fi
echo ""

# Check MCP servers
echo "4. Configured MCP Servers:"
if command -v claude &> /dev/null; then
    MCP_LIST=$(claude mcp list 2>/dev/null || echo "")
    if [ -n "$MCP_LIST" ]; then
        echo "$MCP_LIST" | sed 's/^/   /'
    else
        echo "   ℹ️  No MCP servers configured"
    fi
else
    echo "   ⏭️  Skipped (Claude Code not installed)"
fi
echo ""

# Check network connectivity
echo "5. Network Connectivity:"
if curl -s --connect-timeout 5 https://api.anthropic.com > /dev/null 2>&1; then
    echo "   ✅ Can reach Anthropic API"
else
    echo "   ❌ Cannot reach Anthropic API"
fi
echo ""

# Summary
echo "=========================="
echo "Health check complete!"