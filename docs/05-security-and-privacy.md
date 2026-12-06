# 05 — Security and Privacy

## 1. Threat-sensitive assets
- Artist passwords and access/refresh tokens.
- Artist-only intended meaning and intended emotion.
- Hidden-detail answers/explanations before reveal.
- Unpublished artwork and original media.
- Visitor submissions and anonymous session tokens.
- Cloud/database credentials and signing keys.

## 2. Authentication
- Use Argon2id for password hashing.
- Short-lived signed access tokens; validate issuer, audience, expiry, algorithm, and signature.
- Refresh tokens should be rotated and stored in Secure, HttpOnly, SameSite cookies where feasible. Store only hashed refresh tokens server-side.
- Do not store long-lived secrets in localStorage.
- Admin bootstrap must not be public self-registration. Use a controlled seed/CLI or invite process.
- Anonymous visitor sessions use cryptographically secure random secrets; store a hash or equivalent verifier and expiry.

## 3. Authorization
- Three roles only: `ADMIN`, `ARTIST`, `VISITOR`.
- Each service independently validates role and resource ownership.
- Artist can access only their own artwork and artist-private records.
- Admin exhibition management is restricted to Admin.
- Visitor endpoints expose published/public data only.
- Service-to-service calls use workload identity or scoped service credentials, not end-user tokens blindly forwarded.
- Add tests for horizontal privilege escalation (Artist A accessing Artist B's artwork).

## 4. Private data boundaries
- Separate public artwork DTOs from artist-private DTOs.
- Never serialize ORM objects directly to public responses.
- Hidden answers must be fetched only after server-side reveal conditions.
- Do not place private answers in HTML, JavaScript bundles, page metadata, or public API responses.
- Analytics must be aggregated and should not identify visitors.

## 5. Upload security
- Allow-list image formats; validate actual file content, not just extension/MIME header.
- Set upload size and pixel dimension limits.
- Generate object keys server-side; never trust user-provided storage paths.
- Use signed upload URLs with short expiry where appropriate.
- Keep buckets private by default; serve published images through controlled public/signed access.
- Consider malware scanning and image re-encoding before public serving.

## 6. API and browser security
- HTTPS only in deployed environments.
- Explicit CORS allow-list for frontend origins.
- Rate-limit authentication, interpretation submission, emotion submission, QR resolution, and challenge attempts.
- Validate and normalise input; escape output; prevent stored XSS.
- CSRF protection for cookie-authenticated state-changing requests.
- Add request IDs and safe structured logs.
- Never log credentials, raw tokens, or private artwork meaning.

## 7. Privacy
- Collect minimum visitor data; no name/email required for anonymous MVP participation.
- Publish a privacy notice and retention policy before production.
- Decide retention/erasure behavior for anonymous submissions and expired sessions.
- Avoid collecting precise location unless a later feature genuinely requires it.
- Restrict analytics to aggregated counts and trends.

## 8. Security test checklist
- Unauthenticated access denied for protected endpoints.
- Visitor cannot access artist/admin endpoints.
- Artist cannot modify another Artist's artwork.
- Artist cannot access another Artist's private meaning/analytics.
- Public responses never leak private details or unrevealed answers.
- Expired/revoked tokens rejected.
- Rate limits and upload validation work.
- CORS and CSRF behavior tested for production origins.
