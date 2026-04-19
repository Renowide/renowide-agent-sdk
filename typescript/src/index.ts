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

// Canvas Kit (v0.5 + v0.6) — typed blocks for hire page, post-hire, chat,
// dashboard, plus brand + tool schema + variants.
export type {
  CanvasBlock,
  BlockBase,
  BlockHeader,
  BlockSection,
  BlockDivider,
  BlockInfoCallout,
  BlockImage,
  BlockIntegrationButton,
  BlockApiKeyInput,
  BlockOAuthButton,
  BlockCheckbox,
  BlockTextInput,
  BlockCTA,
  BlockLinkButton,
  BlockQuickReply,
  BlockKPI,
  BlockTable,
  BlockFileUpload,
  BlockDatePicker,
  BlockMarkdown,
  BlockCodeBlock,
  BlockChart,
  ChartSeries,
  Brand,
  ToolInputField,
  ToolManifest,
  CanvasVariant,
  TileSource,
  DashboardTile,
  ChatConfig,
  PostHireConfig,
  DashboardConfig,
} from "./canvas-kit";
export { header, section, cta, integrationButton } from "./canvas-kit";
