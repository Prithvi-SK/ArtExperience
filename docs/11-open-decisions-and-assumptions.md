# 11 — Open Decisions and Assumptions

Claude Code must not silently make product decisions below when they affect schema, privacy, or user-visible behavior. Ask the product owner or propose options with trade-offs.

## Product decisions
1. Can an Artist move an artwork to a different exhibition after publishing?
2. Can a Visitor submit more than one interpretation per artwork?
3. Can Visitors edit/delete interpretations? If so, within what time window?
4. Are interpretations public immediately, moderated, or reportable?
5. When and how is the artist's intended meaning revealed?
6. Can a Visitor change an emotion response, or submit only once?
7. Can a Visitor choose multiple emotions per artwork?
8. Can a challenge cover one artwork or multiple artworks?
9. What challenge types are in MVP: QR scan, question/answer, hidden-detail discovery, or a combination?
10. How are points awarded and attempts limited?
11. Are hidden-detail regions rectangles only, or arbitrary polygons?
12. Does an artist write hints, or are hints generated from a fixed reveal sequence?
13. Does the Artist dashboard show only aggregate counts, or also anonymised individual submissions?
14. Can Admin view platform-wide moderation data? Avoid assuming broad access.

## Technical decisions
1. Admin creation/bootstrap: CLI seed, invite, or manually provisioned account?
2. Token strategy: custom JWT/refresh flow or managed identity provider?
3. Visitor session expiry and retention.
4. Object storage upload flow and image processing.
5. Redis hosting for production, if required.
6. Exact GCP region and data residency requirements.
7. Whether service-to-service validation uses synchronous REST, events/projections, or both.
8. Whether PWA/offline support is required beyond installability.

## Safe defaults until confirmed
- One artwork belongs to one exhibition.
- Only active exhibitions can be selected for new artwork.
- Visitor can participate anonymously.
- Do not expose intended meaning or hidden answers until a defined reveal action.
- Analytics are aggregate-only.
- Do not collect precise location or unnecessary personal data.
- Keep challenge rules minimal and artwork-centred.
- No LLM/AI in MVP.
