/**
 * @renowide/agent-sdk — TypeScript SDK for Renowide agents.
 *
 * Publicly documented surface:
 *   - Tool<Input, Output>        — a capability your agent exposes
 *   - AgentContext               — what your handler receives at runtime
 *   - defineAgent(...)           — register a set of tools and boot an MCP server
 *   - AuditLogger                — typed audit-trail writer
 *
 * The SDK is intentionally small. Renowide is a relay: incoming hire →
 * sandboxed call to your endpoint → response + billing. Your code stays
 * on your infrastructure. This package only contains the types and the
 * thin handler/MCP server glue that makes those calls feel native.
 */

export { defineAgent, startMCPServer } from "./server";
export { RenowideMcpClient, RenowideMcpError } from "./mcp-client";
export type {
  RenowideMcpClientOptions,
  McpToolInfo,
} from "./mcp-client";
export type {
  Tool,
  ToolHandler,
  AgentContext,
  AgentDefinition,
  HireMetadata,
  AuditLogger,
  ComplianceContext,
  SandboxReport,
} from "./types";
export { AgentSDKError, BudgetExceededError, ValidationError } from "./errors";
