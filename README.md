# MarketFido

Find out what a company disclosed and open the official filing behind it. MarketFido offers two public, read-only MCP endpoints over Streamable HTTP.

| Market | What you can read | Endpoint |
|---|---|---|
| US | Acquisition timelines, company earnings, leadership changes and unregistered equity financing from SEC filings. Follow a disclosure back to its source passage. | `https://marketfido.com/mcp/` |
| China A-shares | Search announcements, then read the converted text, tables and source PDF. Check coverage and continue reading long documents in chunks. | `https://marketfido.com/ashare/mcp/` |

## Connect

Add either URL to an MCP client that supports remote Streamable HTTP. These public queries require no account or API key.

```json
{
  "mcpServers": {
    "marketfido": {"url": "https://marketfido.com/mcp/"},
    "marketfido-ashare-text": {"url": "https://marketfido.com/ashare/mcp/"}
  }
}
```

Try asking “What leadership changes did NVIDIA disclose between November 12 and November 24, 2026? Show the SEC passage.” The US endpoint offers 12 tools. For A-shares, use `list_coverage`, `list_company_filings` and `get_filing_parsed` to locate an announcement and read it. Each endpoint reports the scope or availability of its results.

Explore the same data in your browser or try the REST endpoints. [Website](https://marketfido.com/) · [API Explorer](https://marketfido.com/api-explorer) · [US OpenAPI](https://marketfido.com/openapi.json) · [A-share OpenAPI](https://marketfido.com/ashare/openapi.json)

Questions or feedback? [Contact MarketFido](mailto:contact@marketfido.com).
