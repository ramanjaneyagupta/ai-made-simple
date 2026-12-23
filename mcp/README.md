# MCP in plain words

**JDBC** gave us one standard way to talk to *any* database.
**MCP** gives AI one standard way to talk to *any* tool.
Build an MCP server once, and AI apps like Claude, Cursor or VS Code can all use it.

## The three things a server can offer

| MCP | What it is | Spring Boot picture | Who decides to use it |
|-----|-----------|---------------------|-----------------------|
| **Tool** | An action | `@PostMapping` | The AI |
| **Resource** | Read-only data at a URI | `@GetMapping` | The app |
| **Prompt** | A saved message template | A saved template | The user |

The function's docstring works like Javadoc, except the **AI** reads it to decide when to call the tool.

## Run it

```bash
pip install -r requirements.txt

fastmcp list server.py                              # what can this server do? (like Swagger)
fastmcp call server.py order_status order_id=ORD-42 # call the tool yourself
python try_it.py                                    # talk to it the way an AI app does
fastmcp dev inspector server.py                     # see it in the browser (needs Node.js)
```

## What `python try_it.py` prints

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

## Use it from Claude Desktop

```bash
fastmcp install claude-desktop server.py
```

Restart Claude Desktop and ask: *"Where is order ORD-42?"*
Claude finds `order_status`, reads its docstring and calls it.

Tested with fastmcp 4.2.11 and Python 3.12.
