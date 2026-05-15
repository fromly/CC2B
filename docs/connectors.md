# Connectors

The Work Brain expects connectors/MCP to be configured before use.

Supported channels:

- Slack
- Gmail
- Google Calendar
- Google Drive
- Google Docs
- Google Sheets
- Google Slides
- Atlassian Jira
- Atlassian Confluence
- Glean

## Permission Rule

Use only what the connector can access. Do not try to bypass permissions.

If a connector is missing, mark the channel as `not_connected`.

If access is denied, mark the channel as `permission_denied`.

## Token Rule

Do not paste tokens into chat. Use the approved agent or MCP secret mechanism.

