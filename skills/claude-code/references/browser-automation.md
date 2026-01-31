# Browser Automation with Claude Code

## Setup and Prerequisites

### Initial Setup
1. Install [Claude in Chrome extension](https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn)
2. Ensure Claude Code CLI v2.0.73+ installed
3. Chrome extension v1.0.36+ required
4. Run `claude --chrome` to start with browser control

### First Connection
```bash
# Start Claude Code with Chrome
claude --chrome

# Or enable within session
/chrome
```

## Core Browser Actions

### Navigation
```
"Open example.com"
"Navigate to https://app.example.com/dashboard"
"Go back to the previous page"
"Refresh the current page"
```

### Element Interaction
```
"Click the Submit button"
"Type 'hello@example.com' in the email field"
"Select 'Premium' from the plan dropdown"
"Check the 'Remember me' checkbox"
"Hover over the menu icon"
```

### Form Handling
```
"Fill out the contact form with test data"
"Submit the registration form"
"Clear all form fields"
"Upload profile.jpg to the file input"
```

### Page Analysis
```
"Take a screenshot of the page"
"Read the console logs"
"Check for JavaScript errors"
"Extract all email addresses from the page"
"Find broken links on this page"
```

## Advanced Automation Patterns

### Multi-Step Workflows
```
"Go to the admin panel, create a new user with email test@example.com, 
assign them the editor role, and send an invitation"
```

### Data Extraction
```
"Visit the product catalog, extract name, price, and availability 
for all items, and save as products.csv"
```

### Testing Sequences
```
"Test the checkout flow: add item to cart, proceed to checkout, 
fill shipping info, and verify the total calculation"
```

### Cross-Tab Operations
```
"Open my calendar in one tab, LinkedIn in another, and for each 
meeting tomorrow, look up the attendees' companies"
```

## Working with Dynamic Content

### Waiting for Elements
```
"Click Submit and wait for the success message to appear"
"Wait for the loading spinner to disappear before continuing"
"After clicking Search, wait for results to load"
```

### Handling Popups
```
"Accept the cookie consent popup if it appears"
"Close any promotional popups"
"Handle the location permission request"
```

### AJAX and SPAs
```
"Click Load More until all products are visible"
"Navigate through the single-page app to the settings section"
"Wait for the API call to complete after submitting"
```

## Authentication and Sessions

### Login Flows
```
"Log into the app using credentials from my password manager"
"Handle the two-factor authentication prompt"
"Check if I'm already logged in before attempting login"
```

### Session Management
Claude Code shares Chrome's cookies and login state:
- If you're logged into a site, Claude can access it
- No need to re-authenticate for each session
- Handles session timeouts gracefully

### Handling Interruptions
When Claude encounters a blocker:
1. It pauses and asks for help
2. You can provide credentials or handle it manually
3. Tell Claude to continue after resolving

## Debugging Web Applications

### Console Monitoring
```
"Watch the console for errors while I interact with the page"
"Filter console logs for warnings only"
"Check if any API calls are failing"
```

### Network Inspection
```
"Monitor network requests while loading the dashboard"
"Check the response time for API calls"
"Look for 404 errors in network traffic"
```

### DOM Inspection
```
"Check if the submit button is disabled"
"Find all elements with the class 'error'"
"Verify the form validation messages appear correctly"
```

## Data Entry Automation

### Bulk Operations
```
"I have a CSV with 50 contacts. For each one, go to the CRM, 
click Add Contact, and enter their information"
```

### Template Filling
```
"Use the data from template.json to fill out the application form"
"Copy the invoice details from the PDF and enter them into the system"
```

### Validation Testing
```
"Test the email field with various invalid formats"
"Try submitting the form with each required field empty"
"Check all input field character limits"
```

## Screenshot and Recording

### Screenshots
```
"Take a screenshot of the current page"
"Capture the full page including scrolled content"
"Screenshot just the header section"
```

### GIF Recording
```
"Record a GIF showing the complete signup process"
"Create a demo GIF of the new feature"
"Record the bug reproduction steps as a GIF"
```

## Working with Multiple Sites

### Data Aggregation
```
"Check prices for this product on Amazon, eBay, and Walmart"
"Gather social media metrics from Twitter, LinkedIn, and Facebook"
```

### Workflow Automation
```
"When a new issue is created in GitHub, create a corresponding 
ticket in Jira with the same details"
```

### Comparison Tasks
```
"Open our staging and production sites side by side and 
highlight the differences"
```

## Best Practices

### Performance
- Close unnecessary tabs to free memory
- Use specific selectors when possible
- Batch similar operations together
- Let Claude create new tabs for each task

### Reliability
- Add explicit waits for dynamic content
- Handle edge cases (popups, errors)
- Verify actions completed successfully
- Use retries for flaky operations

### Security
- Never automate sensitive operations without confirmation
- Be cautious with production environments
- Don't store credentials in automation scripts
- Review actions before execution

## Troubleshooting

### Extension Not Detected
```bash
# Check connection
claude --chrome

# Within session
/chrome
# Select "Reconnect extension"
```

### Page Not Responding
- Check for blocking modal dialogs
- Try creating a new tab
- Restart Chrome extension
- Clear browser cache/cookies

### Timing Issues
- Add explicit waits for elements
- Use "wait until" conditions
- Check for race conditions
- Increase timeout values

### Permission Errors
- Verify site permissions in extension
- Check Chrome security settings
- Handle cross-origin restrictions
- Review content security policies

## Integration Examples

### With Local Development
```
"Run 'npm start', wait for localhost:3000 to load, 
then test the login flow"
```

### With CI/CD
```
"After deployment completes, run smoke tests on the staging URL"
```

### With Other Tools
```
"Screenshot the design in Figma, then compare it with our 
implementation at localhost:3000"
```

## Chrome Extension Settings

### Managing Permissions
- Site-level permissions inherited from extension
- Manage in Chrome extension settings
- Run `/chrome` to view current permissions

### Default Behavior
- Enable by default: `/chrome` → "Enabled by default"
- Or use `claude --chrome` flag each time
- Set in environment for persistence