package demo;

import org.springframework.ai.mcp.annotation.McpArg;
import org.springframework.ai.mcp.annotation.McpPrompt;
import org.springframework.ai.mcp.annotation.McpResource;
import org.springframework.ai.mcp.annotation.McpTool;
import org.springframework.ai.mcp.annotation.McpToolParam;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.stereotype.Component;

// The same MCP server as ../server.py, written in Java with Spring AI.
// If you know @RestController, you already know this shape.

@SpringBootApplication
public class OrdersMcpServer {

    public static void main(String[] args) {
        SpringApplication.run(OrdersMcpServer.class, args);
    }
}

@Component
class OrderMcp {

    // TOOL: a method the AI can call. The AI decides when to call it (like a controller method).
    // The description is what the AI reads to decide.
    @McpTool(name = "order_status", description = "Get the current status of an order by its id.")
    public String orderStatus(@McpToolParam(description = "Order id, e.g. ORD-42") String orderId) {
        return "Order " + orderId + " is SHIPPED";
    }

    // RESOURCE: read-only data at a URI (like a Spring Resource, e.g. classpath:file.txt).
    @McpResource(uri = "orders://refund-policy", name = "refund_policy")
    public String refundPolicy() {
        return "Refunds are allowed within 30 days.";
    }

    // PROMPT: a saved message template the user picks.
    @McpPrompt(name = "complaint_reply", description = "Reply to a customer about a delayed order.")
    public String complaintReply(@McpArg(name = "order_id", required = true) String orderId) {
        return "Write a polite reply about delayed order " + orderId + ".";
    }
}
