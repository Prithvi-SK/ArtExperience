# Art Interpretation Platform

A mobile-first web platform that lets artists share artworks and their intended meaning while visitors interpret, emotionally respond to, and discover details within artworks.

## User roles
- **Admin:** creates and manages simple exhibition catalogue entries.
- **Artist:** manages their own artworks, chooses an exhibition when adding an artwork, records intended meaning/emotions, marks hidden details, and views aggregated insights.
- **Visitor:** explores artworks and uses the four visitor-facing features. Visitor participation can be anonymous in the MVP.

## Core features
1. **Interpretation sharing:** visitors submit short interpretations, read other interpretations, and optionally reveal the artist's intended meaning when permitted.
2. **Treasure hunt:** visitors complete artwork-centred discovery challenges, scan QR codes, answer questions, and earn points/progress. This is visitor functionality, not exhibition administration.
3. **Emotional fingerprint:** visitors choose emotion tags and optionally add a note; aggregate audience responses can be compared with the artist's intended emotional response.
4. **Hidden-detail discovery:** artists mark regions on an artwork image; visitors tap regions, receive hints/feedback, and discover explanations.

## Architecture summary
- One React + TypeScript + Vite frontend, mobile-first, with visitor, artist dashboard, and admin route groups.
- Six independently deployable FastAPI services: Identity, Artwork, Interpretation, Emotion, Discovery, Analytics.
- One PostgreSQL instance with six service-owned schemas.
- Redis + RQ for selected background work; PostgreSQL remains the source of truth.
- Cloudflare Pages for frontend and Google Cloud Run/Cloud SQL/Cloud Storage as the proposed cost-conscious hosting direction. Validate live pricing before deployment.

## Documents
Read `CLAUDE.md` first, then all documents under `docs/`.
