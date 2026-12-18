// Tolerant API types. The backend contract is fixed at the endpoint level,
// but list payloads may be a bare array or wrapped ({items}, {data},
// {results}); helpers below normalise both shapes.
export type Json = Record<string, unknown>;
export interface User { id?: string | number; email?: string; role?: string; full_name?: string; name?: string; [k: string]: unknown; }
export interface AuthResponse { access_token?: string; refresh_token?: string; token_type?: string; user?: User; mfa_required?: boolean; mfa_token?: string; challenge_id?: string; [k: string]: unknown; }
export interface ApiErrorShape { error?: { code?: string; message?: string }; detail?: string; message?: string; }

export function isRecord(v: unknown): v is Json { return typeof v === "object" && v !== null && !Array.isArray(v); }

export function extractList(data: unknown): Json[] {
  if (Array.isArray(data)) return data.filter(isRecord);
  if (isRecord(data)) {
    for (const key of ["items", "data", "results", "records", "rows"]) {
      const v = data[key];
      if (Array.isArray(v)) return v.filter(isRecord);
    }
    // Object of named lists: return first list found.
    for (const v of Object.values(data)) if (Array.isArray(v) && v.length && isRecord(v[0])) return v.filter(isRecord);
  }
  return [];
}

export function extractRecord(data: unknown): Json {
  if (isRecord(data)) {
    for (const key of ["data", "item", "result"]) if (isRecord(data[key])) return data[key] as Json;
    return data;
  }
  return {};
}

export function str(v: unknown, fallback = "-"): string {
  if (v === null || v === undefined || v === "") return fallback;
  if (typeof v === "boolean") return v ? "Yes" : "No";
  if (typeof v === "number") return Number.isInteger(v) ? String(v) : v.toFixed(2);
  if (typeof v === "string") return v;
  if (Array.isArray(v)) return v.map((x) => str(x, "")).filter(Boolean).join(", ") || fallback;
  if (isRecord(v)) return str(v.name ?? v.title ?? v.label ?? v.id, fallback);
  return fallback;
}

export function pick(row: Json, keys: string[], fallback = "-"): string {
  for (const k of keys) if (row[k] !== undefined && row[k] !== null && row[k] !== "") return str(row[k], fallback);
  return fallback;
}

export function num(v: unknown): number | null {
  if (typeof v === "number" && Number.isFinite(v)) return v;
  if (typeof v === "string" && v.trim() !== "" && Number.isFinite(Number(v))) return Number(v);
  return null;
}

export function fmtMoney(v: unknown): string {
  const n = num(v); if (n === null) return str(v);
  return new Intl.NumberFormat("en-GB", { style: "currency", currency: "GBP", maximumFractionDigits: n % 1 ? 2 : 0 }).format(n);
}
export function fmtDate(v: unknown): string {
  if (typeof v !== "string" || !v) return str(v);
  const d = new Date(v); if (Number.isNaN(d.getTime())) return v;
  return d.toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric" });
}
export function fmtDateTime(v: unknown): string {
  if (typeof v !== "string" || !v) return str(v);
  const d = new Date(v); if (Number.isNaN(d.getTime())) return v;
  return d.toLocaleString("en-GB", { day: "numeric", month: "short", year: "numeric", hour: "2-digit", minute: "2-digit" });
}
export function titleCase(s: string): string {
  return s.replace(/[_-]+/g, " ").replace(/\b\w/g, (c) => c.toUpperCase());
}
export const DEMO_PASSWORD = "ChangeMe123!";
export const DEMO_USERS = [
  "customer@example.test", "claims@example.test", "underwriter@example.test",
  "fraud@example.test", "compliance@example.test", "security@example.test",
  "admin@example.test", "governance@example.test", "service@example.test",
  "finance@example.test", "data@example.test", "executive@example.test",
];
