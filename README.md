# HTML Email Portfolio — Sabil Ahmad Hidayat

Three self-initiated HTML email templates built to demonstrate production-ready
email development: table-based layouts, inline CSS, Outlook (MSO) fallbacks,
responsive stacking, dark-mode handling, and plain-text parts.

> **Transparency note:** These are portfolio projects I built myself in December 2026
> for my own live products (ArenaKu, LaundryKu) and a sample newsletter. They are not
> client campaigns. My production background is in web front-ends (HTML, CSS,
> JavaScript, React, Laravel) — including two live applications linked below — and
> these templates apply the email-specific techniques on top of that foundation.

## Templates

| # | Template | Type | Key techniques |
|---|----------|------|----------------|
| 1 | [Booking confirmation](emails/01-transactional-booking.html) | Transactional | Data table, booking-code block, bulletproof VML button, hidden preheader |
| 2 | [Laundry promo](emails/02-promo-laundry.html) | Promotional | Two-column hybrid layout that stacks on mobile, price cards, tracking CTA |
| 3 | [Tech Digest newsletter](emails/03-newsletter-techdigest.html) | Newsletter | Featured article, article list, preference/unsubscribe footer |

Each template ships with a plain-text version (`.txt`) for multipart sending.

## Techniques used in every template

- 600 px table-based layout (`role="presentation"`), no flexbox/grid (Outlook-safe)
- All critical CSS inlined; `<style>` block only for media queries and dark mode
- MSO conditional ghost table fixing width in classic Outlook (Word engine)
- Bulletproof buttons: VML `roundrect` for Outlook, styled anchor for other clients
- Hidden preheader text, `lang` attribute, semantic headings
- Dark-mode support: `color-scheme` meta, `prefers-color-scheme` overrides, Outlook.com `data-ogsc`/`data-ogsb` hooks
- Web-safe font stacks (Arial/Helvetica), hex colors, padding on table cells
- HTML size ~8 KB per template — well under Gmail's ~102 KB clipping limit

## Testing

- Rendered and screenshot-tested at desktop (800 px) and mobile (390 px) widths — see `screenshots/`
- Verified: two-column promo stacks to one column on mobile; buttons and data tables stay aligned
- Before any production send, run the final check in a real inbox test (Litmus / Email on Acid / Mailtrap) for Outlook Windows and Gmail apps, then load into the ESP

## Live production work

- **ArenaKu** — futsal field booking system (Laravel + React, live): https://arenaku-ivory.vercel.app
- **LaundryKu** — laundry order tracking (Laravel + React, live): https://laundryku-five.vercel.app
- GitHub: https://github.com/meinhere · Portfolio: https://sabilahmad.vercel.app

## About

Final-year IT student at Universitas Trunojoyo Madura, Indonesia. Front-end
development with HTML, CSS, JavaScript, React, and Laravel. Comfortable working
remotely and asynchronously with Git/GitHub workflows. Available for freelance
HTML email work — happy to start with a paid trial template.
