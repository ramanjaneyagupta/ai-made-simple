# MCP for Java Developers

**JDBC** gave Java one standard way to talk to *any* database.
**MCP (Model Context Protocol)** gives AI one standard way to talk to *any* tool.

Build an MCP server once, and AI apps like Claude, Cursor or VS Code can all use it.
This folder has the **same small server in Python and in Java**, so you can compare them line by line.

LinkedIn article: [MCP for Java Developers: A Spring Boot Mental Map](https://www.linkedin.com/pulse/mcp-java-developers-spring-boot-mental-map-pasumarthi-xkblc/)

## The mental map

| MCP | Spring Boot idea you already know | Who decides to use it |
|-----|-----------------------------------|-----------------------|
| MCP server | Your Spring Boot app | — |
| **Tool** | A controller method, but the **AI** calls it | The **AI** |
| **Resource** | A Spring `Resource`: read-only content at a URI (like `classpath:refund-policy.txt`) | The **app** |
| **Prompt** | A saved template with blanks to fill in | The **user** |
| Tool description | Javadoc, but the **AI** reads it | — |
| Listing tools | Swagger UI: "here's what I can do" | — |
| Host (Claude Desktop, IDE) | The browser | — |
| MCP client | A `RestTemplate` inside the host: makes the calls for it | — |

## 1. Tool: a method the AI can call

**What you write today (Spring Boot REST):**
```java
@GetMapping("/orders/{orderId}/status")
public String orderStatus(@PathVariable String orderId) {
    return "Order " + orderId + " is SHIPPED";
}
```

**The same thing as an MCP tool:**

Python ([server.py](server.py)):
```python
@mcp.tool
def order_status(order_id: str) -> str:
    """Get the current status of an order by its id."""
    return "Order " + order_id + " is SHIPPED"
```

Java ([OrdersMcpServer.java](java/src/main/java/demo/OrdersMcpServer.java)):
```java
@McpTool(name = "order_status", description = "Get the current status of an order by its id.")
public String orderStatus(@McpToolParam(description = "Order id, e.g. ORD-42") String orderId) {
    return "Order " + orderId + " is SHIPPED";
}
```

**The big difference:** with REST, *you* write the code that calls the endpoint.
With MCP, **the AI decides** when to call it, and the description is the only documentation it gets.

## 2. Resource: read-only content at a URI

**What you write today (a Spring `Resource`):**
```java
@Value("classpath:refund-policy.txt")
private Resource refundPolicy;   // read-only content, found by its URI
```

**As an MCP resource:**

Python:
```python
@mcp.resource("orders://refund-policy")
def refund_policy() -> str:
    return "Refunds are allowed within 30 days."
```

Java:
```java
@McpResource(uri = "orders://refund-policy", name = "refund_policy")
public String refundPolicy() {
    return "Refunds are allowed within 30 days.";
}
```

The app reads it and hands it to the AI as background information. Nothing is changed or done.

## 3. Prompt: a saved template the user picks

**What you write today:** a message template with a blank to fill in, like
`"Dear customer, your order {orderId} is delayed..."`.

**As an MCP prompt:**

Python:
```python
@mcp.prompt
def complaint_reply(order_id: str) -> str:
    return "Write a polite reply about delayed order " + order_id + "."
```

Java:
```java
@McpPrompt(name = "complaint_reply", description = "Reply to a customer about a delayed order.")
public String complaintReply(@McpArg(name = "order_id", required = true) String orderId) {
    return "Write a polite reply about delayed order " + orderId + ".";
}
```

In Claude Desktop the user picks it from a menu, fills in the order id, and it becomes the message.

## Run it

**Python** (Python 3.10+):
```bash
pip install -r requirements.txt
python try_it.py
```

**Java** (Java 17+ and Maven; on a Mac: `brew install openjdk@21 maven`):
```bash
cd java && mvn package && cd ..
python try_it.py java
```

`try_it.py` acts like an AI app: it asks the server what it offers, then uses each piece.
**Both servers print exactly the same thing**, because the client only speaks MCP and doesn't care
which language is behind it (just as JDBC code doesn't care which database it talks to):

```
Tools:
  order_status - Get the current status of an order by its id.
Resources:
  orders://refund-policy
Prompts:
  complaint_reply

Call order_status('ORD-42')   -> Order ORD-42 is SHIPPED
Read orders://refund-policy   -> Refunds are allowed within 30 days.
Get prompt complaint_reply    -> Write a polite reply about delayed order ORD-42.
```

**Use it from Claude Desktop:** `fastmcp install claude-desktop server.py`, restart Claude Desktop,
and ask *"Where is order ORD-42?"*

## Beyond the big three

Tools, resources and prompts are what a server offers most of the time. MCP has a few more pieces
for later:

| MCP piece | What it does | Java picture |
|-----------|-------------|--------------|
| Resource template | A resource with a variable, like `orders://{id}` | `@PathVariable` |
| Elicitation | The server asks the user a question mid-task | An "Are you sure?" dialog |
| Sampling | The server asks the host's AI to write something | A callback to the caller |
| Roots | The host tells the server which folders it may use | A sandbox base directory |
| Progress / logging | Status updates sent back to the host | SSE events / SLF4J |

---
Tested with fastmcp 4.2.11 (Python 3.12) and Spring AI 2.1.1 + Spring Boot 4.2.1 (Java 21).
