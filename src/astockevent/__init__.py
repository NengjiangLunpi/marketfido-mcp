"""Retirement notice for the historical astockevent distribution."""
__version__ = "0.3.1"

MCP_URL = "https://marketfido.com/mcp/"
DOCS_URL = "https://marketfido.com/api-explorer"


def _cli() -> int:
    """Point existing installations to the current public connection instructions."""
    print(f"This package is retired. Connect to MarketFido at {MCP_URL}")
    print(f"A-share announcements: https://marketfido.com/ashare/mcp/\nAPI Explorer: {DOCS_URL}")
    return 0
