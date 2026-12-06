# 01 — Product Requirements (PRD)

## 1. Purpose
Create an artwork-centred platform that encourages visitors to interpret art, reflect on emotions, discover hidden details, and participate in lightweight treasure-hunt activities.

## 2. Scope and non-goals
### In scope
- Three roles only: Admin, Artist, Visitor.
- Admin creates/edits/activates/deactivates exhibition catalogue entries.
- Artists create artworks and select one existing exhibition for each artwork.
- Artwork image and metadata management.
- Four artwork-centred visitor features.
- Artist dashboard with aggregate engagement insights.
- Anonymous visitor sessions for MVP.
- Responsive mobile-first web experience/PWA.

### Explicitly out of scope
- Organiser role or organiser dashboard.
- Organisation creation, organisation membership, tenant isolation, or organisation-level permissions.
- Exhibition schedules, venues, ticketing, event management, exhibition participants, exhibition-specific challenges, or exhibition analytics workflows.
- Native iOS/Android apps.
- Payments, social graph/following, messaging, and public artist marketplace.
- LLM/AI semantic scoring in the MVP.

## 3. Roles and permissions
| Capability | Admin | Artist | Visitor |
|---|---:|---:|---:|
| Manage exhibition catalogue | Yes | No | No |
| Create/manage own artwork | No, except support/admin policy if later approved | Yes | No |
| Select exhibition on artwork creation | No | Yes | No |
| Set intended meaning/emotions | No | Yes, own artwork | No |
| Mark hidden details | No | Yes, own artwork | No |
| Submit interpretation/emotion | No | No | Yes |
| Discover details/complete challenges | No | No | Yes |
| View artwork analytics | Platform-level only if explicitly implemented | Own artwork | No |

All authorization is enforced by backend services. Hiding a button in the frontend is not security.

## 4. Functional requirements
### Admin and exhibitions
- Admin can create, edit, list, activate, and deactivate exhibitions.
- Exhibition fields: name, description (optional), cover image (optional), status, created/updated timestamps.
- Artists can list active exhibitions.
- Each new artwork must reference one active exhibition in the MVP.
- Exhibition is a simple grouping label; it has no other behavior.

### Artist and artwork
- Artist can create, edit, publish/unpublish, and view their own artworks.
- Artwork fields include title, description, image, optional metadata, selected exhibition, publication status.
- Artist can save intended interpretation/meaning and intended emotion tags as private artist-only data.
- Artist can mark one or more hidden-detail regions on the artwork image and add a label, explanation, and optional hints.
- Artwork ownership must be checked on every mutation and private-data request.

### Visitor interpretation sharing
- Visitor can submit a short text interpretation for a published artwork.
- Visitor can browse permitted public interpretations.
- Artist intended meaning is private and must never be included in public artwork responses.
- Reveal behavior, edit/delete window, and moderation policy are MVP decisions to confirm before implementing those flows.

### Emotional fingerprint
- Visitor can submit one or more emotion tags for an artwork, optionally with a short explanation.
- Prevent accidental duplicate submissions from the same anonymous session according to a configurable policy.
- Artist can view aggregate emotion counts/percentages, not identify individual visitors.
- Artist's intended emotional response is stored privately and compared with aggregate responses.

### Hidden details
- Artist marks image regions using normalized coordinates (0..1), not device pixel coordinates.
- Visitor can tap a marked region and receive a hint or explanation according to the challenge flow.
- Never expose unrevealed answers or private detail explanations in public API payloads before the interaction permits it.

### Treasure hunt
- Challenges are authored by an Artist for their own artwork(s), subject to the product's eventual challenge model.
- Visitor can access challenge instructions, scan/enter QR-linked artwork codes, submit answers, and see progress/points.
- MVP challenge rules should be simple and artwork-centred. No exhibition management is involved.
- Exact scoring, attempt limits, and whether a challenge spans multiple artworks remain open decisions.

### Analytics
- Artist can view aggregate views, interpretations, emotion distribution, hidden-detail interactions, and challenge completion metrics for their own artworks.
- Analytics may be eventually consistent.
- Do not expose visitor identity or raw private visitor data in aggregate dashboards.

## 5. Non-functional requirements
- Mobile-first, accessible, responsive UX.
- Secure authentication and role/resource authorization.
- Private artist data separated from public artwork data.
- Reasonable API latency and pagination.
- Image upload validation, size limits, and safe object storage.
- Structured logs, health checks, metrics, backups, and restore procedure.
- Automated unit, integration, and end-to-end tests for critical flows.
- Data minimisation and retention policy to be defined before production.

## 6. MVP acceptance criteria
- Admin can create an exhibition.
- Artist can register/login, list active exhibitions, and create an artwork linked to one.
- Artist can manage own artwork and private intended meaning.
- Visitor can open a published artwork without creating an account.
- Visitor can submit an interpretation and emotion response.
- Visitor can discover an artist-defined hidden detail through the supported flow.
- Visitor can complete the initial treasure-hunt flow.
- Artist sees aggregate analytics for owned artworks.
- Unauthorized cross-artist access and access to private answers are blocked and tested.
