import type { ApiErrorShape, AuthResponse, User } from "./types";

// Token storage tradeoff: tokens live in localStorage so the static frontend
// can call the API from any origin without a BFF. This is convenient for a
// local enterprise deployment but is exposed to XSS, so the app ships a
// strict CSP-friendly bundle (no inline third-party scripts), short-lived
// access tokens, and refresh rotation. For internet-facing production,
// move to httpOnly, Secure, SameSite cookies behind a same-site proxy.
const ACCESS_KEY = "insureai_access_token";
const REFRESH_KEY = "insureai_refresh_token";
const USER_KEY = "insureai_user";

export function apiBase(): string {
  const raw = (process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000").replace(/\/$/, "");
  return raw.endsWith("/api/v1") ? raw : `${raw}/api/v1`;
}
export function getAccessToken(): string | null {
  if (typeof window === "undefined") return null;
  return window.localStorage.getItem(ACCESS_KEY);
}
export function getStoredUser(): User | null {
  if (typeof window === "undefined") return null;
  try { const raw = window.localStorage.getItem(USER_KEY); return raw ? (JSON.parse(raw) as User) : null; } catch { return null; }
}
export function storeSession(auth: AuthResponse): void {
  if (typeof window === "undefined") return;
  if (auth.access_token) window.localStorage.setItem(ACCESS_KEY, auth.access_token);
  if (auth.refresh_token) window.localStorage.setItem(REFRESH_KEY, auth.refresh_token);
  if (auth.user) window.localStorage.setItem(USER_KEY, JSON.stringify(auth.user));
}
export function clearSession(): void {
  if (typeof window === "undefined") return;
  window.localStorage.removeItem(ACCESS_KEY);
  window.localStorage.removeItem(REFRESH_KEY);
  window.localStorage.removeItem(USER_KEY);
}

export class ApiError extends Error {
  status: number; code: string;
  constructor(message: string, status: number, code = "error") { super(message); this.status = status; this.code = code; }
}

async function parseError(res: Response): Promise<ApiError> {
  let message = `Request failed (${res.status})`; let code = "error";
  try {
    const body = (await res.json()) as ApiErrorShape;
    if (body.error?.message) { message = body.error.message; code = body.error.code || code; }
    else if (body.detail) message = typeof body.detail === "string" ? body.detail : message;
    else if (body.message) message = body.message;
  } catch { /* keep default */ }
  if (res.status === 403) message = message === `Request failed (403)` ? "You do not have permission to view this." : message;
  return new ApiError(message, res.status, code);
}

let refreshing: Promise<boolean> | null = null;
async function tryRefresh(): Promise<boolean> {
  if (typeof window === "undefined") return false;
  const refresh = window.localStorage.getItem(REFRESH_KEY);
  if (!refresh) return false;
  if (!refreshing) {
    refreshing = (async () => {
      try {
        const res = await fetch(`${apiBase()}/auth/refresh`, {
          method: "POST", headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ refresh_token: refresh }),
        });
        if (!res.ok) return false;
        storeSession((await res.json()) as AuthResponse);
        return true;
      } catch { return false; } finally { refreshing = null; }
    })();
  }
  return refreshing;
}

export interface ApiOptions { method?: string; body?: unknown; formData?: FormData; auth?: boolean; signal?: AbortSignal; }

export async function apiFetch<T = unknown>(path: string, opts: ApiOptions = {}, retried = false): Promise<T> {
  const headers: Record<string, string> = {};
  if (!opts.formData) headers["Content-Type"] = "application/json";
  const token = getAccessToken();
  if (opts.auth !== false && token) headers["Authorization"] = `Bearer ${token}`;
  let res: Response;
  try {
    res = await fetch(`${apiBase()}${path.startsWith("/") ? path : `/${path}`}`, {
      method: opts.method || (opts.body || opts.formData ? "POST" : "GET"),
      headers,
      body: opts.formData ? opts.formData : opts.body !== undefined ? JSON.stringify(opts.body) : undefined,
      signal: opts.signal,
    });
  } catch (e) {
    if (e instanceof DOMException && e.name === "AbortError") throw e;
    throw new ApiError("API unavailable. The InsureAI service could not be reached. Check that the backend is running, then retry.", 0, "network");
  }
  if (res.status === 401 && !retried && opts.auth !== false && (await tryRefresh())) {
    return apiFetch<T>(path, opts, true);
  }
  if (!res.ok) throw await parseError(res);
  if (res.status === 204) return undefined as T;
  const text = await res.text();
  if (!text) return undefined as T;
  try { return JSON.parse(text) as T; } catch { return text as T; }
}

export async function login(email: string, password: string): Promise<AuthResponse> {
  const auth = await apiFetch<AuthResponse>("/auth/login", { method: "POST", body: { email, password }, auth: false });
  if (!auth.mfa_required) storeSession(auth);
  return auth;
}
export async function verifyMfa(code: string, challenge?: string): Promise<AuthResponse> {
  const auth = await apiFetch<AuthResponse>("/auth/mfa/verify", { method: "POST", body: { code, challenge_id: challenge, mfa_token: challenge }, auth: false });
  storeSession(auth);
  return auth;
}
export function logout(): void { clearSession(); }
