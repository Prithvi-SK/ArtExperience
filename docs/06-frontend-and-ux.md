# 06 — Frontend Architecture and UX

## 1. Stack
- React + TypeScript + Vite
- Tailwind CSS
- React Router
- TanStack Query for server state
- Axios or typed `fetch` clients for HTTP
- Recharts for artist analytics
- Vite PWA plugin when install/offline behavior is defined
- Playwright for end-to-end tests

## 2. Route groups
- `/visit/*` — public visitor journeys
- `/dashboard/*` — Artist dashboard and artwork management
- `/admin/*` — small Admin exhibition-management interface
Use route guards for navigation only; backend authorization remains authoritative.

## 3. Suggested structure
```text
frontend/
  src/
    app/
    routes/
    features/
      visitor/
      artist/
      admin/
      artwork/
      interpretation/
      emotion/
      discovery/
      analytics/
    components/
    api/
      clients/
      contracts/
    auth/
    hooks/
    styles/
    test/
```

## 4. UX principles
- Mobile-first layouts and touch targets.
- Artwork image is central; keep artwork metadata readable and controls unobtrusive.
- Progressive disclosure for artist private settings and visitor reveal actions.
- Clear empty, loading, error, offline, and success states.
- Accessible keyboard navigation, labels, focus states, and sufficient contrast.
- Do not rely on colour alone to communicate emotion or completion.
- Optimise artwork images and use responsive sizes.

## 5. API client design
- Keep base URLs in environment variables, e.g. `VITE_IDENTITY_API_URL`.
- One typed client module per service.
- Centralise request IDs, auth handling, error parsing, and retry policy.
- Do not retry non-idempotent writes automatically unless idempotency keys are used.
- Avoid putting secrets in Vite environment variables; all `VITE_*` values are public.

## 6. PWA/offline
Do not promise full offline support in MVP. Consider caching static shell and previously opened public artwork metadata only after privacy/cache invalidation rules are designed. Do not cache artist-private data in shared browser caches.
