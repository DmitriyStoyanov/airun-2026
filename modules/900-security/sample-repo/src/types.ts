export interface JiraTicket {
  id: string;
  key: string;
  fields: {
    summary: string;
    description: any;
    status: { name: string };
    assignee: { accountId: string; displayName: string } | null;
    priority: { name: string } | null;
    comment: { comments: JiraComment[] };
    watches: { watchCount: number; watchers: any[] };
    changelog: any;
    [key: string]: any;
  };
}

export interface JiraComment {
  id: string;
  author: { accountId: string; displayName: string };
  body: any;
  created: string;
  updated: string;
}

export interface WriteResult {
  issueKey: string;
  url: string;
  success: boolean;
}
