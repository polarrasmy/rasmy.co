---
name: premium-finish
description: Use on any of Pola's websites (RASMY, كنيستي, VELTRA, King Long Egypt, client sites) when building or polishing a page so it reaches the "premium, 2030" finish. Holds the finish rules learned from askstudio.ai (Dec 2026): grade, two-tone headlines, spacing, glass, motion, live demos, proof, founder, price comparison and the early-access waitlist pattern.
---

# Premium finish (lessons from askstudio.ai, 16 Dec 2026)

Each site's own DESIGN.md wins over this file (colours, fonts, corners). This file adds the finish level on top.
Full study: Drive › RASMY › Design Systems › "askstudio.ai lessons for RASMY, كنيستي, VELTRA and King Long".

## 1. Finish rules (apply everywhere)
1. **One grade on every picture.** Pick one look per site and grade every photo/frame to it (RASMY: each film's own grade; King Long: night studio, rim light, soft floor reflection; كنيستي: warm daylight; VELTRA: soft daylight). Mixed grades are the first thing that makes a site look cheap.
2. **Two-tone headlines.** Line 1 = promise in the main text colour; line 2 = payoff, same size, in the site's secondary colour (RASMY #8C8C8C, King Long #8C8C8C, كنيستي #645A50, VELTRA #4B5563). Light/regular weight at large sizes, line height ~1.05, tracking −0.02em.
3. **Sections as panels.** Big panels with a thin page edge around them (≈16px desktop, 8px mobile), 24–40px between panels, 64–80px padding inside, content ≈1200px. Corner radius = the site's own rule (RASMY 0, King Long 12, كنيستي 12 buttons / 20 sheets, VELTRA its own).
4. **Rhythm:** headline → text 24px, text → action 32px. Body max ≈45–60 characters a line. One primary action per screen.
5. **Alternate dark and light panels** only where the site's system allows (King Long stays black; RASMY stays black; كنيستي/VELTRA alternate their background and card colours).
6. **Glass (only King Long and VELTRA marketing, never RASMY or كنيستي):** fill rgba(255,255,255,.06–.10), `backdrop-filter: blur(34px) saturate(1.35)`, 1px inner line `inset 0 0 0 1px rgba(255,255,255,.25)`, never on top of a vehicle body or a face.

## 2. Motion
- Easing: `--ease-out: cubic-bezier(.2,.8,.2,1)`; spring with a small overshoot `--ease-spring: cubic-bezier(.3,1.16,.4,1)` (King Long, VELTRA only; never كنيستي or RASMY).
- Reveal: blur 8–10px → 0 with opacity, 0.6–0.8 s, once, tied to scroll (CSS `animation-timeline: view()` first; IntersectionObserver fallback). Content is never hidden if JS fails.
- Live demos instead of screenshots: text that types itself, a list that fills in, a number that counts up once.
- `prefers-reduced-motion: reduce` → no blur, no movement, content shown at once.

## 3. Selling patterns
- **Proof with the brief:** each work card shows the one-line brief that made it + credit (project · client · role). Only real clients and briefs Pola approved.
- **Founder block:** "Made by someone who's done the job." Only numbers Pola can prove; an optional 60–90 s voice note.
- **Price as comparison:** "what this costs without us" vs our package, every figure sourced in a footnote. Never invent numbers.
- **Chat-style forms:** one question per screen, ≈30 seconds, progress shown, consent line, big touch targets (≥48px).

## 4. Early access / waitlist (RASMY, كنيستي, VELTRA — never King Long)
- Existing clients/users sign in exactly as today (e.g. the church already on كنيستي). Sign-in stays visible in the header; the waitlist never blocks an existing account.
- New people: chat-style form → "you're in" pass they can share → "invite 3, move up".
- Store in a private, insert-only table (RLS: anon may insert, nobody may read publicly). No public counter. كنيستي: church names never shown, no usage numbers.
- Say in the form how the details are used. Nothing medical in VELTRA's form.

## 5. Do not copy from askstudio.ai
Navy/blue palette, pill buttons where the site has other corners, all-caps mono labels on RASMY, crude hook lines, any unproven number or customer.

## 6. Before any preview link goes to Pola
- Check 360px, 768px, 1440px (and RTL for Arabic pages). No horizontal scroll, tap targets ≥44–48px, text never on a busy part of a frame.
- Lighthouse performance and accessibility ≥90 on mobile; images in AVIF/WebP with sizes; fonts preloaded.
- Verify end to end (forms actually save a row; sign-in still works). Preview only; nothing goes live without Pola's word.
