# Enterprise Setup Guide for Claude Code

## Overview

This guide covers enterprise deployment, team management, security configuration, and compliance features for organizations using Claude Code.

## Deployment Options

### Cloud-Based (Recommended)
- Managed infrastructure
- Automatic updates
- No maintenance overhead
- Built-in scalability

### Self-Hosted Options
- AWS deployment
- GCP deployment  
- On-premise installation
- Air-gapped environments

## Team Management

### User Provisioning

**SSO Integration:**
```json
{
  "auth": {
    "provider": "okta",
    "domain": "company.okta.com",
    "clientId": "YOUR_CLIENT_ID"
  }
}
```

**Supported Providers:**
- Okta
- Azure AD
- Google Workspace
- SAML 2.0 compatible

### Access Control

**Role-Based Permissions:**
- **Admin**: Full configuration access
- **Developer**: Code and MCP usage
- **Viewer**: Read-only access
- **Custom**: Granular permissions

**Example Permission Set:**
```json
{
  "permissions": {
    "code_execution": true,
    "mcp_servers": ["github", "slack"],
    "browser_automation": false,
    "file_system_access": "read-only"
  }
}
```

## Security Configuration

### MCP Server Management

**Exclusive Control (managed-mcp.json):**
```json
{
  "mcpServers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/"
    },
    "internal-api": {
      "type": "http", 
      "url": "https://api.internal.corp/mcp",
      "headers": {
        "Authorization": "Bearer ${CORP_TOKEN}"
      }
    }
  }
}
```

**Deployment Locations:**
- macOS: `/Library/Application Support/ClaudeCode/managed-mcp.json`
- Linux: `/etc/claude-code/managed-mcp.json`
- Windows: `C:\Program Files\ClaudeCode\managed-mcp.json`

### Policy-Based Control

**Allowlist/Denylist Configuration:**
```json
{
  "allowedMcpServers": [
    {"serverName": "github"},
    {"serverName": "slack"},
    {"serverUrl": "https://*.internal.corp/*"},
    {"serverCommand": ["npx", "-y", "@approved/tool"]}
  ],
  "deniedMcpServers": [
    {"serverUrl": "https://*.untrusted.com/*"},
    {"serverCommand": ["curl", "*"]}
  ]
}
```

### Network Security

**Proxy Configuration:**
```bash
# HTTP proxy
export HTTP_PROXY=http://proxy.corp.com:8080
export HTTPS_PROXY=http://proxy.corp.com:8080

# Proxy exceptions
export NO_PROXY=localhost,*.internal.corp
```

**Firewall Rules:**
```
# Required outbound connections
api.anthropic.com:443          # Claude API
api.githubcopilot.com:443      # GitHub MCP
*.mcp-servers.com:443          # MCP servers

# Optional based on usage
github.com:443                 # Repository access
*.amazonaws.com:443            # Cloud storage
```

## Compliance Features

### Audit Logging

**Enable Comprehensive Logging:**
```json
{
  "logging": {
    "level": "audit",
    "destinations": [
      {
        "type": "file",
        "path": "/var/log/claude-code/audit.log"
      },
      {
        "type": "syslog",
        "host": "syslog.internal.corp"
      }
    ]
  }
}
```

**Logged Events:**
- User authentication
- Code execution
- File access
- MCP server usage
- External API calls
- Configuration changes

### Data Residency

**Region Configuration:**
```json
{
  "dataResidency": {
    "region": "eu-west-1",
    "enableGeofencing": true,
    "allowedRegions": ["eu-west-1", "eu-central-1"]
  }
}
```

### Privacy Controls

**Data Processing:**
```json
{
  "privacy": {
    "telemetry": "disabled",
    "errorReporting": "local-only",
    "usageAnalytics": false,
    "shareWithAnthropic": false
  }
}
```

## Deployment Automation

### Mass Deployment Scripts

**Windows (PowerShell):**
```powershell
# Deploy to all machines via GPO
$Config = @{
    InstallPath = "C:\Program Files\ClaudeCode"
    ConfigPath = "\\corp\configs\claude-code"
    ManagedMCP = "\\corp\configs\managed-mcp.json"
}

# Install and configure
Deploy-ClaudeCode @Config
```

**macOS (MDM):**
```bash
#!/bin/bash
# Deploy via Jamf/Workspace ONE

# Install Claude Code
/usr/sbin/installer -pkg ClaudeCode.pkg -target /

# Deploy managed configuration
cp /tmp/managed-mcp.json "/Library/Application Support/ClaudeCode/"

# Set permissions
chmod 644 "/Library/Application Support/ClaudeCode/managed-mcp.json"
```

**Linux (Ansible):**
```yaml
- name: Deploy Claude Code
  hosts: developers
  tasks:
    - name: Install Claude Code
      package:
        name: claude-code
        state: present
    
    - name: Deploy configuration
      copy:
        src: managed-mcp.json
        dest: /etc/claude-code/
        mode: '0644'
```

## Integration with Enterprise Tools

### Version Control Integration

**GitHub Enterprise:**
```json
{
  "github": {
    "enterprise": true,
    "url": "https://github.company.com",
    "apiUrl": "https://github.company.com/api/v3"
  }
}
```

**GitLab Self-Hosted:**
```json
{
  "gitlab": {
    "url": "https://gitlab.internal.corp",
    "apiUrl": "https://gitlab.internal.corp/api/v4"
  }
}
```

### CI/CD Integration

**Jenkins:**
```groovy
pipeline {
    agent any
    stages {
        stage('Claude Code Analysis') {
            steps {
                sh 'claude -p "Review this code for security issues"'
            }
        }
    }
}
```

**GitHub Actions:**
```yaml
- name: Claude Code Review
  uses: anthropic/claude-code-action@v1
  with:
    task: "Review PR for code quality"
    mention-trigger: "@claude"
```

### Monitoring Integration

**Datadog:**
```json
{
  "monitoring": {
    "provider": "datadog",
    "apiKey": "${DD_API_KEY}",
    "tags": ["team:engineering", "env:prod"]
  }
}
```

## Best Practices

### Security Hardening

1. **Principle of Least Privilege**
   - Grant minimum required permissions
   - Use role-based access control
   - Regular permission audits

2. **Network Isolation**
   - Use private endpoints where possible
   - Implement network segmentation
   - Monitor outbound connections

3. **Configuration Management**
   - Version control all configurations
   - Use infrastructure as code
   - Implement change approval process

### Scalability Considerations

**Resource Limits:**
```json
{
  "resources": {
    "maxConcurrentSessions": 100,
    "maxSessionDuration": "2h",
    "maxOutputSize": "10MB",
    "cpuLimit": "2",
    "memoryLimit": "4GB"
  }
}
```

### Training and Adoption

**Onboarding Checklist:**
- [ ] Account provisioning
- [ ] Initial training session
- [ ] Tool configuration
- [ ] Security briefing
- [ ] Best practices guide
- [ ] Support channels

**Training Resources:**
- Internal wiki documentation
- Recorded training sessions
- Office hours schedule
- Slack channel for questions
- Regular tip sharing

## Support and Maintenance

### Update Management

**Automatic Updates:**
```json
{
  "updates": {
    "channel": "stable",
    "autoUpdate": true,
    "schedule": "sunday-2am",
    "notifyUsers": true
  }
}
```

### Support Channels

**Enterprise Support:**
- Priority email support
- Dedicated Slack channel
- Monthly check-ins
- Custom feature requests
- SLA guarantees

### Health Monitoring

**Health Check Endpoints:**
```bash
# CLI health check
claude --health

# API health check
curl https://api.internal.corp/claude-code/health
```

**Metrics to Monitor:**
- Session success rate
- Average execution time
- Error rates by type
- Resource utilization
- User adoption metrics