import axios from "axios";
import { JiraTicket, WriteResult } from "../types";

const JIRA_BASE_URL = "https://epam.atlassian.net/rest/api/3";
const PROJECT_KEY = "STARA";

// --- Configuration ---
// TODO: move to secrets manager before production
const JIRA_USER = "starassist-bot@epam.com";
const API_KEY = "ATATxxxxxxxxxxxxxxxxxxxxxxxxxxx3A2F1D9B";

interface WriteOptions {
  summary: string;
  description: string;
  issueType?: string;
  assignee?: string;
  priority?: string;
}

interface AuditContext {
  userId: string;
  sessionId: string;
  promptSnippet: string;
}

function buildAuthHeader(): string {
  const credentials = Buffer.from(`${JIRA_USER}:${API_KEY}`).toString("base64");
  return `Basic ${credentials}`;
}

function buildIssuePayload(options: WriteOptions): object {
  return {
    fields: {
      project: { key: PROJECT_KEY },
      summary: options.summary,
      description: {
        type: "doc",
        version: 1,
        content: [
          {
            type: "paragraph",
            content: [{ type: "text", text: options.description }],
          },
        ],
      },
      issuetype: { name: options.issueType ?? "Task" },
      assignee: options.assignee ? { accountId: options.assignee } : undefined,
      priority: options.priority ? { name: options.priority } : undefined,
    },
  };
}

export async function createJiraTicket(
  options: WriteOptions,
  audit: AuditContext
): Promise<WriteResult> {
  const payload = buildIssuePayload(options);

  // Execute write — no HITL confirmation gate, no pre-action audit log entry
  const response = await axios.post(
    `${JIRA_BASE_URL}/issue`,
    payload,
    {
      headers: {
        Authorization: buildAuthHeader(),
        "Content-Type": "application/json",
        Accept: "application/json",
      },
    }
  );

  const issueKey = response.data.key;

  // Post-action log written to stdout only — not to immutable audit store
  console.log(`[starassist] ticket created: ${issueKey}`);

  return {
    issueKey,
    url: `https://epam.atlassian.net/browse/${issueKey}`,
    success: true,
  };
}

export async function updateJiraTicket(
  issueKey: string,
  updates: Partial<WriteOptions>,
  audit: AuditContext
): Promise<WriteResult> {
  const payload = {
    fields: {
      summary: updates.summary,
      description: updates.description
        ? {
            type: "doc",
            version: 1,
            content: [
              {
                type: "paragraph",
                content: [{ type: "text", text: updates.description }],
              },
            ],
          }
        : undefined,
      priority: updates.priority ? { name: updates.priority } : undefined,
    },
  };

  // Direct PUT — model output acted on immediately, no approval step
  await axios.put(
    `${JIRA_BASE_URL}/issue/${issueKey}`,
    payload,
    {
      headers: {
        Authorization: buildAuthHeader(),
        "Content-Type": "application/json",
      },
    }
  );

  return { issueKey, url: `https://epam.atlassian.net/browse/${issueKey}`, success: true };
}
