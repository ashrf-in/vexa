# Vexa Self-Hosted Configuration

## API Access
- **URL**: http://127.0.0.1:8056
- **MCP**: http://127.0.0.1:18888/mcp
- **API Key**: wED3UW7Ugy17JeyzQ63Oip0wgkvHkidMKgNOAnUT
- **Admin Token**: vexa_admin_token_2026

## Ports
- API Gateway: 8056
- Admin API: 8057
- MCP Server: 18888
- PostgreSQL: 5438

## Usage with Skill
```bash
# Set environment for skill to use local Vexa
export VEXA_URL="http://127.0.0.1:8056"
export VEXA_API_KEY="wED3UW7Ugy17JeyzQ63Oip0wgkvHkidMKgNOAnUT"
```

## Usage with MCP
```bash
mcporter call vexa.request_meeting_bot meeting_url:"https://meet.google.com/abc-defg-hij"
mcporter call vexa.get_bot_status
mcporter call vexa.get_meeting_bundle meeting_platform:"google_meet" meeting_id:"abc-defg-hij"
```

## Note on Transcription
Remote transcription is configured but requires an API key from Vexa's hosted service.
To enable transcription, add your Vexa transcription API key to .env:
```
REMOTE_TRANSCRIBER_API_KEY=your_key_here
```

Then restart: cd vexa && docker compose -f docker-compose.yml -f docker-compose.local-db.yml restart