# Design System AI Automation

**Parent skill:** [AI-Augmented Production](../skills/2-ai-augmented-production.md)
**Entry level:** System

## Description

Using AI to auto-update tokens, components, and documentation in design systems. This sub-skill covers building pipelines that keep design system artifacts in sync with AI-assisted changes — reducing manual maintenance and ensuring consistency at scale. Primarily owned by AI DesignOps specialists.

As of 2026-05, two Figma capabilities expand the scope of this work: (1) AI agents reading the Figma MCP server can apply tokens automatically across generated output, and (2) auto-generated design system rule files — scanned from the codebase — capture token definitions, component libraries, style hierarchies, and naming conventions in a single structured file agents follow. The designer's role is to keep these inputs accurate (Code Connect mappings current, token definitions canonical, component naming aligned between Figma and code) so the automation does not amplify drift.

**See also:** Design System Foundations — applies the same design system maintenance and consistency problem to AI-driven automation pipelines, replacing manual token and component updates with automated synchronization.
