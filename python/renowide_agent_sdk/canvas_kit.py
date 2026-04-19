"""
Canvas Kit — v0.5 block DSL shared with the Renowide backend.

These are the typed-dict equivalents of the TypeScript definitions in
``@renowide/agent-sdk/canvas-kit``. Use them when building the YAML
manifest from Python, or when unit-testing the shape of canvases your
agent emits at runtime (tiles, chat replies, etc.).
"""

from __future__ import annotations

from typing import Any, Dict, List, Literal, Optional, TypedDict, Union


class _BlockBase(TypedDict, total=False):
    when: str


class BlockHeader(_BlockBase):
    type: Literal["header"]
    text: str


class BlockSection(_BlockBase):
    type: Literal["section"]
    text: str


class BlockDivider(_BlockBase):
    type: Literal["divider"]


class BlockInfoCallout(_BlockBase, total=False):
    type: Literal["info_callout"]
    variant: Literal["info", "warn", "success"]
    text: str


class BlockImage(_BlockBase, total=False):
    type: Literal["image"]
    url: str
    alt: str
    caption: str


class BlockIntegrationButton(_BlockBase, total=False):
    type: Literal["integration_button"]
    provider: str
    scopes: List[str]
    required: bool
    label: str


class BlockApiKeyInput(_BlockBase, total=False):
    type: Literal["api_key_input"]
    id: str
    label: str
    placeholder: str
    help_url: str
    required: bool


class BlockOAuthButton(_BlockBase, total=False):
    type: Literal["oauth_button"]
    provider: str
    label: str
    scopes: List[str]


class BlockCheckbox(_BlockBase, total=False):
    type: Literal["checkbox"]
    id: str
    text: str
    required: bool
    default: bool


class BlockTextInput(_BlockBase, total=False):
    type: Literal["text_input"]
    id: str
    label: str
    placeholder: str
    required: bool
    pattern: str


class BlockCTA(_BlockBase, total=False):
    type: Literal["cta"]
    text: str
    action: str
    style: Literal["primary", "secondary"]


class BlockLinkButton(_BlockBase, total=False):
    type: Literal["link_button"]
    text: str
    url: str


class BlockQuickReply(_BlockBase, total=False):
    type: Literal["quick_reply"]
    prompts: List[str]


class BlockKPI(_BlockBase, total=False):
    type: Literal["kpi"]
    label: str
    value: str
    trend: str


class BlockTable(_BlockBase, total=False):
    type: Literal["table"]
    columns: List[str]
    rows: List[List[Union[str, int, float, bool, None]]]


CanvasBlock = Union[
    BlockHeader, BlockSection, BlockDivider, BlockInfoCallout, BlockImage,
    BlockIntegrationButton, BlockApiKeyInput, BlockOAuthButton, BlockCheckbox,
    BlockTextInput, BlockCTA, BlockLinkButton, BlockQuickReply, BlockKPI, BlockTable,
]


class TileSource(TypedDict, total=False):
    type: Literal["tool_call", "static"]
    tool: str
    data: Dict[str, Any]


class DashboardTile(TypedDict, total=False):
    id: str
    title: str
    size: Literal["small", "medium", "large"]
    source: TileSource
    render: List[CanvasBlock]


class ChatConfig(TypedDict, total=False):
    primary_color: str
    avatar: str
    greeting: str
    starter_prompts: List[str]
    canvas: List[CanvasBlock]


class PostHireConfig(TypedDict, total=False):
    welcome_message: str
    welcome_canvas: List[CanvasBlock]


# ─── Convenience constructors ────────────────────────────────────────────────


def header(text: str, when: Optional[str] = None) -> BlockHeader:
    out: BlockHeader = {"type": "header", "text": text}  # type: ignore[typeddict-item]
    if when:
        out["when"] = when
    return out


def section(text: str, when: Optional[str] = None) -> BlockSection:
    out: BlockSection = {"type": "section", "text": text}  # type: ignore[typeddict-item]
    if when:
        out["when"] = when
    return out


def cta(
    text: str,
    action: str,
    *,
    style: Literal["primary", "secondary"] = "primary",
    when: Optional[str] = None,
) -> BlockCTA:
    out: BlockCTA = {"type": "cta", "text": text, "action": action, "style": style}  # type: ignore[typeddict-item]
    if when:
        out["when"] = when
    return out


def integration_button(
    provider: str,
    *,
    required: bool = False,
    scopes: Optional[List[str]] = None,
    label: Optional[str] = None,
    when: Optional[str] = None,
) -> BlockIntegrationButton:
    out: BlockIntegrationButton = {  # type: ignore[typeddict-item]
        "type": "integration_button",
        "provider": provider,
        "required": required,
    }
    if scopes is not None:
        out["scopes"] = scopes
    if label is not None:
        out["label"] = label
    if when:
        out["when"] = when
    return out
