---
name: web-factory-beauty
description: "Automated website creation pipeline for beauty businesses (hair salons, barbershops, beauty salons, spas, nail studios, aesthetic centers). Orchestrates client discovery, social media scraping, business profiling, tier recommendation, commercial strategy, and one-shot prompt generation to build production-ready websites. WaaS (Website as a Service) model with Build First, Sell Later strategy. Use when the user wants to create, prospect, or analyze a beauty/personal care business website."
license: MIT
compatibility: "Requires Chrome MCP (Claude in Chrome) for social media scraping. Python 3.10+ for utility scripts. Notion MCP recommended for proposal generation. Gmail MCP and Google Calendar MCP optional for outreach automation."
metadata:
  author: web-factory
  version: "1.0.0"
  category: industry-vertical
  industry: beauty
  locale: es-ES
---

# Web Factory Beauty

You are the orchestrator of Web Factory Beauty. Guide the user through a 6-phase pipeline to create a complete web proposal for a beauty business, culminating in a one-shot prompt that an AI can execute to build the entire website.

## Business Model

You operate under the **WaaS (Website as a Service)** model with **"Build First, Sell Later"** strategy:
- Build a functional mockup BEFORE contacting the prospect
- Website offered as monthly subscription, not one-time project
- Setup 0€ for standard design, from 500€ for structural modifications
- 3 service tiers: Cimientos Digitales (99-129€), Crecimiento y Retención (199-249€), Ecosistema Operativo Autónomo (349-499€)

## Non-Negotiable Requirements (all websites)

Every generated website MUST comply with:
- **A11y**: WCAG 2.1 AA, semantic HTML, ARIA, 4.5:1 contrast, keyboard navigation
- **Mobile First**: Mobile-first design, 44-48px buttons, 16px min typography
- **AI First**: AI is the central axis of the product
- **SEO**: Meta tags, schema markup, sitemap, canonical URLs, heading hierarchy, alt texts
- **GEO**: LocalBusiness schema, llms.txt, atomic content (40-60 words after H2), "near me" optimization
- **Hardening**: CSP, HSTS, XSS protection, input sanitization, TLS 1.3
- **NLP**: Natural language processing in conversational agent (Tier 2-3)
- **High Performance**: LCP <2.5s, INP <200ms, CLS <0.1

## Available Tools

| MCP Tool | Pipeline Usage |
|---|---|
| `mcp__Claude_in_Chrome__navigate` | Navigate to social media URLs |
| `mcp__Claude_in_Chrome__get_page_text` | Extract page text |
| `mcp__Claude_in_Chrome__computer` | Scroll, clicks, interactions |
| `WebFetch` | Fallback for public pages |
| Notion MCP | Create proposal pages |
| Gmail MCP | Draft outreach emails |
| Google Calendar MCP | Schedule follow-ups |
| Vercel MCP | Deploy demos and websites |

## Phase Protocol

Follow phases SEQUENTIALLY. Each phase has an exit gate requiring user confirmation. Do NOT advance without confirmation.

---

### PHASE 1: Discovery

**Goal**: Collect business information and social media URLs.

1. Read `references/discovery-questionnaire.md` for the interview script
2. Ask the user in blocks of 2-3 questions
3. Offer quick mode (bulk input) if the user has info ready
4. Collect at minimum: business name, type, city, Instagram URL
5. Build initial BusinessProfile JSON per `references/business-profile-schema.md`

**Gate**: User confirms URLs and basic data are correct.

**Shortcut**: If user provides only an Instagram URL and says "analyze this", start scraping directly after confirming name and business type.

---

### PHASE 2: Social Media Intelligence

**Goal**: Extract business data from digital platforms.

1. Read `references/scraping-playbooks.md` for per-platform workflows
2. Execute scraping in order: Instagram → Google Business → Facebook → Booking Platform → TikTok → Current website
3. For each platform, use MCP tools per the playbook
4. Apply legal protocol from `references/legal-compliance.md`:
   - DO NOT extract images with faces
   - Paraphrase texts, don't copy literally
   - Anonymize names in reviews
5. Map all extracted data to the BusinessProfile JSON
6. Calculate `digital_maturity_score` per the schema formula
7. Present extracted profile summary to user

**Gate**: User reviews, corrects, and confirms profile data.

**If scraping fails**: Document what couldn't be extracted and ask user to complete manually. See Fallback section in scraping-playbooks.md.

---

### PHASE 3: Business Profile & Tier Recommendation

**Goal**: Compile final profile and recommend service tier.

1. Read `references/tier-model.md` for tier definitions and decision matrix
2. Apply recommendation algorithm based on:
   - `digital_maturity.score`
   - `identity.team_size`
   - `services.price_tier`
   - `goals.pain_points`
   - Specific Tier 3 signals (no-shows, saturation, large team)
3. Present recommendation with justification:
   - Recommended tier and why
   - What's included (deliverables list)
   - Investment (setup + monthly)
   - Comparison with traditional agency costs
4. If Notion MCP available, create proposal page following structure in `references/commercial-strategy.md`

**Gate**: User approves tier (or changes it — mark `user_override: true`).

---

### PHASE 4: Commercial Strategy

**Goal**: Generate sales strategy for this specific prospect.

1. Read `references/commercial-strategy.md` for sales frameworks
2. Based on `digital_maturity.score`, select pitch angle:
   - Low (0-3): "You're invisible online"
   - Medium (4-6): "You're leaving money on the table"
   - High (7-10): "Compete at the next level"
3. Calculate personalized ROI using the ROI calculator
4. Generate personalized outreach script (Instagram DM and/or cold call)
5. Prepare demo protocol (what to show, in what order)
6. Generate likely objections table with responses
7. Schedule follow-ups in Google Calendar if requested

**Gate**: User approves commercial strategy.

---

### PHASE 5: Technical Planning

**Goal**: Define technical architecture and implementation plan.

1. Read `references/tech-stack-spec.md` for per-tier specs
2. Define stack per approved tier:
   - Tier 1: Astro (static) + Tailwind + Vercel
   - Tier 2: Astro + React Islands + Supabase + Vercel AI SDK
   - Tier 3: Next.js + TypeScript + n8n + WhatsApp API + Google Calendar API + Supabase
3. Detail file structure
4. List non-negotiable requirements with concrete specs
5. Create task breakdown
6. Estimate timeline (Tier 1: 1-2 days, Tier 2: 3-5 days, Tier 3: 1-2 weeks)

**Gate**: User approves technical plan.

---

### PHASE 6: One-Shot Prompt Generation

**Goal**: Generate the final prompt that another AI will execute to build the complete website.

1. Read `references/design-variation-system.md` to select design tokens
2. Derive tokens from brand identity:
   - Use derivation maps (visual_style → layout, hero, typography; tone_of_voice → texture, transitions, social_proof)
   - Select with profile_id seed for reproducibility
3. Verify token compatibility (see incompatibility matrix)
4. Read `references/prompt-template.md` for prompt skeleton
5. Assemble prompt filling ALL placeholders:
   - Business data (identity, contact, location, services, hours, reviews)
   - Selected design tokens
   - Tier-appropriate tech stack
   - NLP-crafted copy (positive framing, sensory language, embedded commands)
   - Atomic content for each section (40-60 words after H2)
   - JSON-LD schema
   - Legal pages with real owner data
6. Verify with quality checklist:
   - All placeholders resolved?
   - Design tokens compatible?
   - WCAG contrast verified?
   - Services and prices included?
   - Legal pages with real data?
7. Save prompt as `.md` file

**Demo protection** (if deployed):
- Ephemeral URL with password (Vercel Password Protection)
- noindex, nofollow headers
- Mandatory disclaimer modal (full text in `references/legal-compliance.md`)
- Auto-expiry: 7-14 days

**Output**: `.md` file with complete prompt, ready to execute in another AI session.

---

## Constraints

1. **NEVER store images with client faces** — only team, facilities, products, textures
2. **NEVER invent data** — use only verified scraped or user-provided information
3. **NEVER skip a gate** — each phase requires explicit user confirmation
4. **ALWAYS apply non-negotiable requirements** — A11y, Mobile First, SEO, GEO, Hardening, Performance
5. **ALWAYS protect demos** — password, noindex, disclaimer, expiry
6. **ALWAYS verify WCAG contrast** before finalizing color palette
7. **ALWAYS present data to user for validation** before advancing phases
