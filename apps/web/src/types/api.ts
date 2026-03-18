export interface HealthResponse {
  status: string;
  service: string;
}

export interface ChatRequest {
  message: string;
  session_id?: string;
}

export interface ChatResponse {
  response: string;
  provider: string;
  model: string;
}
