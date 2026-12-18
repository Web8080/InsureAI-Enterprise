# InsureAI Enterprise Frontend

Public website, customer portal and staff operations for a single insurer.
AI recommends, humans decide. Fraud and risk language is probabilistic
("potential anomaly"), never a declaration of fraud.

## Stack

- Next.js 14 (App Router) and TypeScript
- Tailwind CSS 3, navy/slate/teal enterprise palette
- Fetch-based API client, no heavy dependencies beyond Next and React
- Lightweight custom SVG charts (bar, line, donut)

## Run locally

```bash
cd frontend
cp .env.example .env.local   # set NEXT_PUBLIC_API_URL if not localhost:8000
npm install
npm run dev                  # http://localhost:3000
```

Production:

```bash
npm run build
npm run start                # serves on port 3000
```

Docker (standalone output):

```bash
docker build --build-arg NEXT_PUBLIC_API_URL=http://localhost:8000 -t insureai-frontend .
docker run -p 3000:3000 insureai-frontend
```

## Configuration

| Variable | Default | Purpose |
| --- | --- | --- |
| `NEXT_PUBLIC_API_URL` | `http://localhost:8000` | API base URL. The client appends `/api/v1` unless already present. Inlined at build time. |

## Backend contract

FastAPI at `NEXT_PUBLIC_API_URL`, prefix `/api/v1`, health at `GET /health`.
Auth: `POST /auth/login`, `POST /auth/register`, `POST /auth/refresh`,
`GET /auth/me`, MFA challenge response `{mfa_required: true, ...}` verified
via `POST /auth/mfa/verify`. Bearer token in the `Authorization` header.
Errors use `{error: {code, message}}` and are surfaced as accessible alerts.

List payloads may be bare arrays or wrapped (`items`, `data`, `results`);
the client normalises both. Dashboard numbers always come from the API:
if the API is unreachable, signed-in pages show an explicit "API
unavailable" state instead of invented figures, and the public site
renders fully from static content.

### Token storage tradeoff

Access and refresh tokens are stored in `localStorage` so the static
frontend can call the API cross-origin without a backend-for-frontend.
This is exposed to XSS, mitigated by short-lived access tokens, refresh
rotation, and no third-party scripts. For internet-facing production,
move to httpOnly, Secure, SameSite cookies behind a same-site proxy.
The reasoning is documented in `lib/api.ts`.

## Demo credentials (synthetic)

Seeded users, password `ChangeMe123!` for all, shown on the sign-in pages:

`customer@example.test`, `claims@example.test`, `underwriter@example.test`,
`fraud@example.test`, `compliance@example.test`, `security@example.test`,
`admin@example.test`, `governance@example.test`, `service@example.test`,
`finance@example.test`, `data@example.test`, `executive@example.test`.

## Routes

- Public: `/`, `/about`, `/products`, `/insurance`, `/claims`,
  `/technology`, `/security`, `/ai`, `/contact`, `/privacy`, `/terms`,
  `/accessibility`
- Auth: `/login`, `/signup` (multi-step), `/staff/login`, `/mfa`,
  `/forgot-password`, `/reset-password`, `/access-denied`, `/account-locked`
- Customer portal (auth guard): `/portal`, `/portal/policies`,
  `/portal/policies/[id]`, `/portal/claims`, `/portal/claims/[id]`
  (six-stage tracker, timeline, documents, messages),
  `/portal/claims/new` (FNOL wizard), `/portal/payments`,
  `/portal/documents`, `/portal/messages`, `/portal/profile`,
  `/portal/security`, `/portal/notifications`, `/portal/support`
- Staff operations (auth guard, role-aware navigation): `/staff`,
  `/staff/claims`, `/staff/claims/[id]` (workspace with AI analysis,
  citations, confidence, human decision), `/staff/approvals`,
  `/staff/underwriting`, `/staff/fraud`, `/staff/customers`,
  `/staff/policies`, `/staff/documents`, `/staff/ai`,
  `/staff/ai/observability`, `/staff/governance`, `/staff/security`,
  `/staff/audit`, `/staff/data`, `/staff/analytics`, `/staff/finance`,
  `/staff/service`, `/staff/tasks`, `/staff/communications`,
  `/staff/reports`, `/staff/admin`

Every data page has loading, empty, error and permission-denied states.
Forms validate with accessible, labelled errors. Semantic HTML, skip
link, visible focus and contrast-checked colours throughout.

## Layout of this folder

- `app/` routes (App Router), `components/` shared UI (shell, tables,
  badges, timeline, evidence panel, confidence, approval controls, charts),
  `lib/` API client and tolerant types.
