import sys
from loguru import logger
from mcp.server.fastmcp import FastMCP

from home_mcp.config import settings
from home_mcp.tools.health import register_health_tools

logger.remove()
logger.add(sys.stderr, level=settings.log_level)

mcp = FastMCP(
    name=settings.server_name,
    host=settings.host,
    port=settings.port,
)

# Register tool modules
register_health_tools(mcp)


def run() -> None:
    logger.info(f"Starting {settings.server_name} on {settings.host}:{settings.port}")
    
    # Run via Streamable HTTP (standard for network/container MCP)
    mcp.run(transport="streamable-http")


if __name__ == "__main__":
    run()


def main():
    """Main entry point for the server."""
    return run()
