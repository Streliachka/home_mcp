from datetime import datetime, timezone
from mcp.server.fastmcp import FastMCP
from zoneinfo import ZoneInfo


def register_health_tools(mcp: FastMCP) -> None:
    @mcp.tool()
    def server_status() -> dict:
        """Returns MCP server status and current UTC and CET time for connectivity check."""

        cet_tz = ZoneInfo("Europe/Berlin")
        now_utc = datetime.now(timezone.utc)
        now_cet = now_utc.astimezone(cet_tz)


        return {
            "status": "ok",
            "utc_time": now_utc.isoformat(),
            "cet_time": now_cet.isoformat(),
        }