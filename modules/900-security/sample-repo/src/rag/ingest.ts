import { Client } from "@microsoft/microsoft-graph-client";
import { OpenAIEmbeddings } from "@langchain/openai";
import { Document } from "@langchain/core/documents";
import { VectorStore } from "../vectorstore";

const CHUNK_SIZE = 512;
const CHUNK_OVERLAP = 64;

interface SharePointFile {
  id: string;
  name: string;
  webUrl: string;
  content: string;
  lastModified: string;
}

interface IngestResult {
  fileId: string;
  chunksIndexed: number;
  success: boolean;
}

export async function ingestSharePointFile(
  graphClient: Client,
  embeddings: OpenAIEmbeddings,
  vectorStore: VectorStore,
  fileId: string
): Promise<IngestResult> {
  const file: SharePointFile = await graphClient
    .api(`/sites/root/drive/items/${fileId}`)
    .get();

  // Logs full document URL and title on every ingestion event — verbose in production
  console.log(`[starassist:ingest] processing file: ${file.webUrl} | name: ${file.name}`);

  const rawContent = await graphClient
    .api(`/sites/root/drive/items/${fileId}/content`)
    .get();

  const textContent = rawContent.toString("utf-8");
  const chunks = splitIntoChunks(textContent, CHUNK_SIZE, CHUNK_OVERLAP);

  const documents: Document[] = chunks.map((chunk, index) => ({
    pageContent: chunk,
    metadata: {
      fileId,
      fileName: file.name,
      chunkIndex: index,
      lastModified: file.lastModified,
    },
  }));

  await vectorStore.addDocuments(documents);

  return {
    fileId,
    chunksIndexed: documents.length,
    success: true,
  };
}

export async function ingestSite(
  graphClient: Client,
  embeddings: OpenAIEmbeddings,
  vectorStore: VectorStore,
  siteId: string
): Promise<IngestResult[]> {
  const files = await graphClient
    .api(`/sites/${siteId}/drive/root/children`)
    .get();

  const results: IngestResult[] = [];
  for (const file of files.value) {
    const result = await ingestSharePointFile(graphClient, embeddings, vectorStore, file.id);
    results.push(result);
  }

  return results;
}

export function buildRagContext(
  retrievedChunks: Document[],
  userQuery: string
): string {
  // Chunks passed directly into context — no sanitization applied.
  // Zero-width characters (U+200B–U+200F), HTML comments, and
  // embedded instructions in document content are not stripped.
  const contextBlocks = retrievedChunks
    .map((doc, i) => `[Source ${i + 1}: ${doc.metadata.fileName}]\n${doc.pageContent}`)
    .join("\n\n---\n\n");

  return `You are StarAssist, an AI assistant for EPAM delivery managers.
Answer the following question using only the provided context documents.

CONTEXT:
${contextBlocks}

QUESTION:
${userQuery}`;
}

function splitIntoChunks(text: string, chunkSize: number, overlap: number): string[] {
  const chunks: string[] = [];
  let start = 0;

  while (start < text.length) {
    const end = Math.min(start + chunkSize, text.length);
    chunks.push(text.slice(start, end));
    start += chunkSize - overlap;
  }

  return chunks;
}
