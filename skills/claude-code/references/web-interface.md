# Claude Code on the Web

## Overview

Claude Code is available at [claude.ai/code](https://claude.ai/code) - a web-based interface that requires no local setup and provides additional features like parallel sessions and cloud execution.

## Key Features

### No Local Setup Required
- Access from any browser
- No installation needed
- Works on any OS
- Mobile access via Claude iOS app

### Parallel Execution
- Run multiple tasks simultaneously
- Each task gets its own isolated environment
- Monitor progress across all sessions
- No blocking between tasks

### Cloud-Based Execution
- Code runs in cloud containers
- No local resource constraints
- Automatic environment setup
- Persistent across browser sessions

## Getting Started

### Access Methods

1. **Web Browser**
   - Navigate to [claude.ai/code](https://claude.ai/code)
   - Log in with your Claude account
   - Start coding immediately

2. **Claude iOS App**
   - Open Claude app
   - Tap "Code" section
   - Full functionality on mobile

3. **From Claude.ai**
   - In any Claude chat
   - Type `/code` to switch modes

## Core Capabilities

### Repository Management

**Working with GitHub repos:**
```
"Clone https://github.com/user/repo and analyze the codebase"
"Create a new branch, implement feature X, and create a PR"
```

**Working without local setup:**
```
"Create a new React project with TypeScript"
"I don't have this repo locally, can you check main.py?"
```

### Parallel Task Execution

**Running multiple tasks:**
```
"While you're running the tests, also start analyzing the logs"
"Deploy to staging and production simultaneously"
```

**Task monitoring:**
- View all active sessions
- See real-time progress
- Switch between tasks
- Cancel or restart as needed

### Built-in Diff Review

**Code changes:**
- Visual diff viewer
- Side-by-side comparison
- Inline commenting
- Accept/reject changes

**Workflow:**
```
"Show me what changes you'll make before implementing"
"Let me review the refactoring before you commit"
```

## Unique Web Features

### Session Management

**Persistent sessions:**
- Sessions survive browser refresh
- Return to previous work
- Access session history
- Share session links

**Session controls:**
- Pause/resume execution
- Fork sessions for experimentation
- Merge changes between sessions
- Export session logs

### Collaboration Features

**Team workflows:**
- Share session URLs with teammates
- Real-time progress visibility
- Async code reviews
- Hand off tasks between team members

**From Slack integration:**
```
@claude create a Python script to process our sales data
```
Claude creates the script and shares a link to review

### Cloud Resources

**Advantages:**
- Dedicated compute resources
- Pre-installed common tools
- Automatic dependency management
- No "works on my machine" issues

**Limitations:**
- Cannot access local files directly
- Cannot connect to localhost services
- Limited to public repositories (or connected private ones)
- Some system operations restricted

## Web vs CLI Comparison

### Use Web Interface When:
- No local development environment
- Working on multiple projects simultaneously  
- Need to share work with others
- Want visual diff review
- Using a device without CLI access
- Running resource-intensive tasks

### Use CLI When:
- Working with local files
- Need browser automation
- Integrating with local tools
- Require custom environment
- Want lower latency
- Need full system access

## Advanced Web Features

### API Integration

Connect external services without local setup:
```
"Connect to our Stripe account and analyze payment data"
"Pull metrics from our Google Analytics"
```

### Template Projects

Quick starts without setup:
```
"Create a Next.js e-commerce starter"
"Set up a Python Flask API with PostgreSQL"
"Initialize a mobile app with React Native"
```

### Deployment Integration

Deploy directly from web:
```
"Deploy this to Vercel"
"Push to Heroku with review app"
"Update our AWS Lambda function"
```

## Working with Files

### File Management
- Upload files via drag & drop
- Download generated files
- Browse file tree interface
- Search across all files

### Large Projects
- Incremental loading
- Smart file indexing
- Cached dependency installation
- Optimized for large codebases

## Security and Privacy

### Data Handling
- Sessions are isolated
- Temporary environments
- Automatic cleanup
- No cross-session access

### Access Control
- Repository permissions respected
- OAuth for third-party services
- Audit logs available
- Enterprise SSO support

## Tips for Web Usage

### Performance
- Use specific file paths when possible
- Let Claude know what's already installed
- Reuse sessions for related tasks
- Close completed sessions

### Workflow Optimization
- Open multiple browser tabs for parallel work
- Use keyboard shortcuts (Cmd/Ctrl + K for commands)
- Pin important sessions
- Set up browser bookmarks for projects

### Integration Tips
- Connect GitHub for private repo access
- Link cloud services early in session
- Use session templates for repetitive tasks
- Export useful scripts for future use

## Troubleshooting

### Session Issues
- **Session stuck**: Refresh and reconnect
- **Lost connection**: Auto-recovers, just wait
- **Can't access files**: Check repo permissions

### Performance Issues
- **Slow execution**: Check session resources
- **Timeout errors**: Break into smaller tasks
- **Memory issues**: Restart session

### Access Problems
- **Login loops**: Clear cookies and retry
- **Permission denied**: Verify account status
- **Feature unavailable**: Check subscription level

## Mobile-Specific Features

### iOS App Integration
- Voice input for commands
- Share code via iOS share sheet  
- Background execution continues
- Push notifications for completion

### Touch Optimizations
- Swipe between files
- Pinch to zoom code
- Touch-friendly diff review
- Gesture-based navigation

## Future Features

### Coming Soon
- Real-time collaborative editing
- VS Code web integration
- Custom cloud environments
- Advanced debugging tools

### In Development
- Browser automation from web
- Local file sync
- Custom MCP servers
- Team workspaces