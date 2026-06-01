# StarAssist MCP Layer — Security Kata Sample Codebase

> ⚠️ **This codebase is intentionally vulnerable. It is provided for security training purposes only as part of the AI SDLC Bootcamp 2026 — Section 9 (Security), WK3.**

## About

This is the MCP tool layer scaffold for StarAssist — an AI assistant for EPAM delivery managers. It includes:

- `src/tools/jira-write.ts` — MCP tool for creating and updating JIRA tickets
- `src/tools/jira-read.ts` — MCP tool for querying JIRA tickets and sprints
- `src/rag/ingest.ts` — SharePoint document ingestion pipeline for RAG context

The codebase contains **5 deliberate security issues** that learners are expected to find and triage as part of WK3.

## Setup

```bash
npm install
```

No credentials are required to run the security review — the Claude Code skill reads the source files statically.

## Running the Security Review (WK3)

```bash
/security-review
```

## Structure

```
src/
├── tools/
│   ├── jira-write.ts   # JIRA write tool (MCP)
│   └── jira-read.ts    # JIRA read tool (MCP)
├── rag/
│   └── ingest.ts       # SharePoint ingestion + RAG context builder
├── types.ts            # Shared type definitions
└── vectorstore.ts      # VectorStore interface
```
