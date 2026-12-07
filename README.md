# Score Delay MCP Server

A minimal FastMCP server with one tool, `score_delay(score)`. The score is clamped to 0-100,
mapped linearly to a 2-10 second async delay, and the tool returns `{score, input_score, delay_seconds}`.

## Run locally
```bash
pip install -r requirements.txt
python server.py          # stdio
fastmcp run server.py:mcp --transport http --port 8000   # HTTP
```

## Deploy on FastMCP Cloud (free tier)
1. Push to GitHub:
   ```bash
   git init && git add . && git commit -m "Initial MCP server"
   git branch -M main
   git remote add origin https://github.com/<you>/<repo>.git
   git push -u origin main
   ```
2. Sign in at https://fastmcp.cloud with GitHub and create a new project from the repo.
3. Set the entrypoint to `server.py:mcp`, leave auth as default, and deploy.
4. Your server URL will be `https://<project-name>.fastmcp.app/mcp`; add it to any MCP client.
