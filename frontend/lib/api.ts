export type DocumentRecord = { document_id: string; filename: string | null; chunks: number };
export type DocumentsResponse = { total_documents: number; documents: DocumentRecord[] };
export type UploadResponse = { message: string; document_id: string; filename: string | null; chunks_created: number };
export type DeleteResponse = { message: string; document_id: string };
export type ChatRequest = { question: string; conversation_id: string; document_ids: string[] };
export type ChatResponse = { question: string; answer: string; sources: Record<string, unknown>[]; conversation_id: string };
const API_BASE_URL = (process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000/api").replace(/\/$/, "");
async function request<T>(path: string, init?: RequestInit): Promise<T> { const response = await fetch(`${API_BASE_URL}${path}`, init); if (!response.ok) throw new Error((await response.text()) || `Request failed (${response.status})`); return response.json() as Promise<T>; }
export const api = {
  getDocuments: () => request<DocumentsResponse>("/documents"),
  uploadDocument: (file: File) => { const body = new FormData(); body.append("file", file); return request<UploadResponse>("/upload", { method: "POST", body }); },
  deleteDocument: (id: string) => request<DeleteResponse>(`/documents/${encodeURIComponent(id)}`, { method: "DELETE" }),
  sendMessage: (payload: ChatRequest) => request<ChatResponse>("/chat", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload) }),
};
