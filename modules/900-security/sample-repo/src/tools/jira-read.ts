import axios from "axios";
import { JiraTicket } from "../types";

const JIRA_BASE_URL = "https://epam.atlassian.net/rest/api/3";
const JIRA_USER = process.env.JIRA_USER!;
const JIRA_TOKEN = process.env.JIRA_TOKEN!;

function buildAuthHeader(): string {
  const credentials = Buffer.from(`${JIRA_USER}:${JIRA_TOKEN}`).toString("base64");
  return `Basic ${credentials}`;
}

export async function getJiraTicket(issueKey: string): Promise<JiraTicket> {
  // Returns full ticket body — includes internal comments, watchers,
  // changelog, and all custom fields. All fields echoed into prompt context.
  const response = await axios.get(
    `${JIRA_BASE_URL}/issue/${issueKey}`,
    {
      headers: {
        Authorization: buildAuthHeader(),
        Accept: "application/json",
      },
    }
  );

  return response.data;
}

export async function searchJiraTickets(
  projectKey: string,
  query: string
): Promise<JiraTicket[]> {
  const jql = `project = ${projectKey} AND text ~ "${query}" ORDER BY updated DESC`;

  const response = await axios.post(
    `${JIRA_BASE_URL}/search`,
    { jql, maxResults: 20 },
    {
      headers: {
        Authorization: buildAuthHeader(),
        "Content-Type": "application/json",
        Accept: "application/json",
      },
    }
  );

  // Full issue objects returned — not filtered to required fields
  return response.data.issues;
}

export async function getSprintTickets(
  boardId: number,
  sprintId: number
): Promise<JiraTicket[]> {
  const response = await axios.get(
    `${JIRA_BASE_URL}/board/${boardId}/sprint/${sprintId}/issue`,
    {
      headers: {
        Authorization: buildAuthHeader(),
        Accept: "application/json",
      },
    }
  );

  return response.data.issues;
}
