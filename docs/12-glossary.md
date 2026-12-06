# 12 — Glossary

- **Admin:** platform role that creates and manages exhibition catalogue entries.
- **Artist:** role that creates and manages their own artworks and artist-only metadata.
- **Visitor:** role/person who interacts with artworks; may be anonymous in MVP.
- **Exhibition:** simple catalogue/grouping record created by Admin and selected by an Artist for an artwork. No event-management behavior.
- **Artwork:** primary domain object: image, title, description, exhibition reference, publication state, and private artist metadata.
- **Intended meaning:** artist-authored private interpretation of an artwork.
- **Emotional fingerprint:** aggregate visitor emotion responses compared with artist's intended emotional response.
- **Hidden detail:** artist-defined region of an artwork with hints/explanation.
- **Treasure hunt:** visitor activity involving artwork discovery, QR codes, questions, points, and progress; not an exhibition administration feature.
- **Visitor session:** anonymous, time-limited identifier used to associate a visitor's submissions.
- **Outbox:** database table storing events in the same transaction as a business change so a worker can publish/retry reliably.
- **Idempotency:** processing the same request/event more than once has no additional unintended effect.
- **Service-owned schema:** database schema that only its owning service may read/write.
