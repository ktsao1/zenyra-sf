# Live site vs. our redesign: content diff

Compared 2026-12-11. Live site source: `sale-agent-ai/caters.ai.business`, folder `web/zenyra-sf/` (static HTML on Vercel, last changed 2026-11-06 by ZJJ), and its fact sheet `Zenyra SF/business-info.md`. The rule: **their facts, our words**. Prices, services, hours and plan terms come from their repo. Voice, labels, layout and flow stay ours.

## Already the same
- Address 2560 Noriega St, SF 94122 · phone (415) 712-4366 · open daily 9 AM–9 PM · booking `https://zenyra-book.mase.cloud/`.
- All six Rhythm Growth Path plans: names, prices, credits and rules. Ours also adds "about $28 a visit" for Insider, which is arithmetic, not a new claim.
- Founder bio facts (beauty work in China, 8 years in restaurants, 6+ in wellness, community service).
- Both videos: our `assets/video/sunset-story.mp4` and `rhythm-equipment.mp4` are byte-identical to theirs.
- All certificate photos.

## Theirs only → brought in
| Content | Where it went |
|---|---|
| Full menu, 13 priced services + Facial, regular and member prices | New `services.html`. Home service rows now show real prices |
| Herbal Body Steam note: seasonal/personalized programs, 8-session series | `services.html` |
| Price disclaimer ("may change… not medical treatment") | `services.html` |
| Bilingual registration form (PNG) | `assets/forms/client-registration-form.png`, download block on `services.html` |
| Sixth certificate (`professional-recognition.webp`) | Home recognition list. Labelled from the certificate itself: 奖状, 加州東方醫學院 Institute of Oriental Medicine, 2023 (tuina training). They call it "Professional recognition / Community organization" |
| Corporate & group experiences (4 formats) | Home, a compact block before Visit, with Call as the action |
| Rhythm equipment video | Home membership section (it was only on their `rhythm.html`) |
| Studio intro video | Already on our gallery. Also added to About |
| `services.html` / `rhythm.html` URLs | `services.html` exists; `rhythm.html` redirects to `index.html#membership` |

## Ours only (kept)
Three ways to begin, the advisor flow, first-visit steps, storefront photo, WeChat (TBD), the language detection order and the brand system.

## Their extras we did not bring in (say if you want them)
- "Wellness by need" grid, "Your Zenyra rhythm" four steps, "More than a moment" story band: these overlap with our services and first-visit sections.
- Member-benefit list (Monthly Member Day, VIP Bring-a-Friend Day, member-only offers, local events, priority booking): ours names Member Day, bring-a-friend days and priority booking on Life Member, which is enough.
- Team placeholder and Google reviews placeholder: both are still TBD on both sites.
- Google Maps iframe embed: we link to directions instead.

## Conflicts and how they were resolved
| Topic | Theirs | Ours | Resolution |
|---|---|---|---|
| Booking label | "AI Booking" | "Book Now" / "Book online" | Ours (words) |
| Hero copy, section headings | Their own | Ours | Ours (words) |
| How services are grouped | By category (Smart wellness / Head & face / Herbal steam / Body care) | By need on the home (Legs & feet, Back & full body…) | Home keeps need-based rows with real prices. `services.html` uses their four categories, since the price menu is organized that way |
| Service names | e.g. "Smart Energy Pod 360" | "Energy 360 capsule" | `services.html` uses their names as the official menu. The home keeps "Energy 360 capsule" in captions; worth unifying later |
| Certificate 3 | "Community recognition · Civic leadership" | "Grand opening recognition · California State Controller" | Ours kept: it was read from the certificate itself |
| Languages | "English and Chinese" | "Mandarin, Cantonese, and English" | Ours kept (more specific). **Please confirm Cantonese with the client** |

## Needs Kevin / the client
1. **Two phone numbers?** The registration form lists "English Reservations 415-770-2888" and "中文预约 415-712-4366". Both sites only show (415) 712-4366. Should the English line be on the site?
2. **Home row mapping is partly a guess.** "Legs & feet" → Herbal Foot Steam $89/$39 and Smart Leg Therapy $109/$69. "Back & full body" → TCM Meridian Body Treatment $129/$84 and Full-Body Herbal Warming Care $159/$99. "Core & pelvic" → Smart Pelvic Floor Magnetic Therapy $89/$39. Smart Hip Therapy only appears on `services.html`.
3. Herbal Body Steam programs on the form: seasonal 399/299, personalized 8 sessions 4,980/2,580. The website only says "ask the team", so we left the numbers off too.
4. Facial: prices are on a separate skin-care menu that neither site has.
