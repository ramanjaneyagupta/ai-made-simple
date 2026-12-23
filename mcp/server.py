# A complete MCP server in one file.
# The comments show the closest Spring Boot idea for each line.

from fastmcp import FastMCP

mcp = FastMCP("orders")                  # ~ @SpringBootApplication


@mcp.tool                                # ~ @PostMapping: an action the AI can call
def order_status(order_id: str) -> str:
    """Get the current status of an order by its id."""
    return "Order " + order_id + " is SHIPPED"


@mcp.resource("orders://refund-policy")  # ~ @GetMapping: read-only data at a URI
def refund_policy() -> str:
    return "Refunds are allowed within 30 days."


@mcp.prompt                              # ~ a saved template the user picks
def complaint_reply(order_id: str) -> str:
    return "Write a polite reply about delayed order " + order_id + "."


if __name__ == "__main__":
    mcp.run()                            # ~ SpringApplication.run()
