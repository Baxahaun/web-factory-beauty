# Tech Stack Specification

Arquitectura técnica por tier. Cada tier escala en complejidad pero mantiene los requisitos innegociables de A11y, Mobile First, SEO, GEO, Hardening y High Performance.

## Table of Contents
- [Requisitos innegociables (todos los tiers)](#requisitos-innegociables)
- [Tier 1: Astro Static](#tier-1-astro-static)
- [Tier 2: Astro + React Islands](#tier-2-astro--react-islands)
- [Tier 3: Next.js Full-Stack](#tier-3-nextjs-full-stack)
- [SEO/GEO por tier](#seogeo-por-tier)
- [Performance targets](#performance-targets)
- [Hardening](#hardening)
- [A11y](#a11y)
- [Deployment (Vercel)](#deployment)

---

## Requisitos innegociables

Estas specs se aplican a TODOS los tiers. El prompt one-shot debe incluirlas siempre.

### Accesibilidad (A11y) — WCAG 2.1 AA
- Semántica HTML nativa (no div-onclick hacks)
- ARIA labels en todos los elementos interactivos
- Contraste mínimo 4.5:1 (texto normal), 3:1 (texto grande)
- Navegación completa por teclado con indicadores de foco visibles
- Skip navigation link
- Alt text descriptivo en todas las imágenes
- Labels asociados a todos los campos de formulario
- Mensajes de error explícitos y accionables
- Respetar `prefers-reduced-motion` del OS
- Estructura de headings jerárquica (H1 → H2 → H3, sin saltos)
- Accessibility tree limpio — esto es la "interfaz nativa" para agentes IA (78.33% success rate vs 28.33% en sitios inaccesibles)

### Mobile First
- Diseño mobile-first obligatorio (CSS desde 320px hacia arriba)
- Botones thumb-friendly: mínimo 44×44px (48px preferido)
- Tipografía mínima: 16px base
- Navegación con una mano
- Carga < 2 segundos en 3G
- Touch targets con 8px de separación mínima
- No hover-only interactions (todo accesible por touch)

### SEO Core
- `<title>` único por página (max 60 chars)
- `<meta name="description">` único por página (max 155 chars)
- Open Graph tags completos (og:title, og:description, og:image, og:url)
- Twitter Card tags
- Canonical URLs
- Heading hierarchy (un solo H1 por página)
- Alt text en todas las imágenes
- Sitemap XML auto-generado
- robots.txt configurado
- URLs semánticas (slug legible, sin IDs)
- Lazy loading de imágenes (con `loading="lazy"`)
- Next-gen image formats (WebP/AVIF con fallback)

### GEO (Generative Engine Optimization)
- **JSON-LD Schema**: LocalBusiness + Review + Service
- **llms.txt**: Archivo markdown en `/llms.txt` con mapa curado del contenido del sitio
- **llms-full.txt**: Knowledge base completa en markdown en `/llms-full.txt`
- **Contenido atómico**: 40-60 palabras de respuesta directa tras cada H2 (optimizado para RAG)
- **Entity linking**: Schema conectado a entidades Wikidata cuando aplique
- **"Near me" optimization**: Mencionar barrio + ciudad en titles, H1, meta descriptions
- **Content negotiation**: Servir markdown headless a bots IA cuando sea posible

### Hardening
- **CSP headers**: Content-Security-Policy restrictiva
- **HSTS**: Strict-Transport-Security (max-age=31536000; includeSubDomains)
- **X-Content-Type-Options**: nosniff
- **X-Frame-Options**: DENY (o SAMEORIGIN si embeds necesarios)
- **Referrer-Policy**: strict-origin-when-cross-origin
- **Permissions-Policy**: Restringir camera, microphone, geolocation
- **TLS 1.3** mínimo
- **Sanitización de inputs**: Todos los formularios (XSS prevention)
- **Rate limiting**: En API routes y formularios
- **Dependency audit**: `npm audit` limpio

### High Performance
- **LCP** < 2.5s
- **INP** < 200ms
- **CLS** < 0.1
- **TTFB** < 800ms
- Lazy loading de imágenes below-the-fold
- Code splitting automático
- Edge caching (Vercel CDN)
- Font subsetting (solo caracteres necesarios)
- Preload de fuentes críticas
- Prefetch de rutas probables
- Image optimization pipeline (srcset + sizes + formats)

---

## Tier 1: Astro Static

### Stack

| Componente | Herramienta | Justificación |
|---|---|---|
| Framework | **Astro 4+** (static output) | Zero JS por defecto, máximo rendimiento |
| Styling | **Tailwind CSS 4** | Utility-first, mobile-first, purge automático |
| Images | **Astro Image** (`<Image>`) | Optimización automática WebP/AVIF + srcset |
| Icons | **astro-icon** | SVG inlined, zero JS |
| Fonts | Google Fonts (self-hosted) | Preload, font-display: swap |
| Maps | Google Maps embed (iframe) | Sin JS adicional |
| Forms | Formulario HTML estándar + Resend | Server-side via Astro API route |
| Deploy | **Vercel** (static adapter) | CDN global, cache inmutable |
| Legal | Páginas Astro estáticas | Aviso Legal, Privacidad, Cookies auto-insertados |

### Estructura de archivos

```
src/
├── layouts/
│   └── BaseLayout.astro          # HTML base, meta tags, fonts, CSP
├── components/
│   ├── Header.astro              # Nav responsive
│   ├── Footer.astro              # Contacto, legal links, horarios
│   ├── Hero.astro                # Sección hero (variable por design token)
│   ├── ServiceCard.astro         # Card de servicio
│   ├── TestimonialCard.astro     # Card de review
│   ├── Gallery.astro             # Galería de imágenes
│   ├── ContactForm.astro         # Formulario de contacto
│   ├── Map.astro                 # Google Maps embed
│   ├── CookieBanner.astro        # Banner de cookies
│   └── DemoDisclaimer.astro      # Modal disclaimer (solo demos)
├── pages/
│   ├── index.astro               # Home
│   ├── servicios.astro           # Catálogo de servicios
│   ├── sobre-nosotros.astro      # Historia + equipo
│   ├── galeria.astro             # Portfolio de trabajos
│   ├── contacto.astro            # Mapa + formulario + horarios
│   ├── aviso-legal.astro         # Auto-generado
│   ├── politica-privacidad.astro # Auto-generado
│   ├── politica-cookies.astro    # Auto-generado
│   ├── llms.txt.ts               # Endpoint que sirve llms.txt
│   └── llms-full.txt.ts          # Endpoint que sirve llms-full.txt
├── content/
│   └── business.json             # Datos del BusinessProfile
├── styles/
│   └── global.css                # Tailwind base + custom properties
└── public/
    ├── favicon.svg
    ├── robots.txt
    └── images/                   # Imágenes optimizadas del negocio
```

### Sin backend
- `output: 'static'` en astro.config
- Formulario de contacto: Astro API route que envía via Resend y redirige a /gracias
- Todo el contenido viene de `business.json` (generado desde el BusinessProfile)

---

## Tier 2: Astro + React Islands

### Stack adicional sobre Tier 1

| Componente | Herramienta | Justificación |
|---|---|---|
| Interactividad | **React 19** (islands) | Solo donde se necesita JS interactivo |
| Bot web | **Vercel AI SDK** + `useChat()` | Streaming nativo, bundle ligero (67.5KB) |
| LLM | **Claude API** (Sonnet) | Cost-effective, excelente en español |
| CRM | **Supabase** | PostgreSQL + auth + storage + realtime |
| Email | **Resend** | Transactional emails (confirmaciones, leads) |
| Instagram | **Instagram Basic Display API** o embed | Sync de galería |
| Reviews | **Google Places API** | Widget de reviews en tiempo real |

### Archivos adicionales sobre Tier 1

```
src/
├── components/
│   ├── ChatBot.tsx               # React island — bot conversacional
│   ├── LeadForm.tsx              # React island — formulario inteligente de leads
│   ├── InstagramFeed.tsx         # React island — galería sincronizada
│   └── ReviewWidget.tsx          # React island — reviews de Google
├── pages/
│   └── api/
│       ├── chat.ts               # API route para el bot (Vercel AI SDK)
│       ├── lead.ts               # API route para guardar leads en Supabase
│       └── reviews.ts            # API route proxy para Google Places
└── lib/
    ├── supabase.ts               # Cliente Supabase
    ├── knowledge-base.ts         # Knowledge base del bot (servicios, FAQs, etc.)
    └── resend.ts                 # Cliente Resend
```

### Bot web (Knowledge Base)

El bot de Tier 2 es un **Knowledge Base Bot limitado**:
- Responde SOLO sobre información del negocio (servicios, precios, horarios, ubicación)
- NO gestiona reservas (redirige al sistema de booking existente)
- Knowledge base: JSON estructurado con datos del BusinessProfile
- Temperatura baja (0.3) para respuestas consistentes
- System prompt que define límites estrictos
- Fallback: "Para reservar, puedes hacerlo aquí: [booking_url]"

---

## Tier 3: Next.js Full-Stack

### Stack completo

| Componente | Herramienta | Justificación |
|---|---|---|
| Framework | **Next.js 14+** (App Router) | SSR/ISR, API routes, middleware |
| Language | **TypeScript** | Type safety end-to-end |
| Styling | **Tailwind CSS 4** | Consistente con Tier 1-2 |
| AI Agent | **Vercel AI SDK** + Claude API | Streaming, tool use, multi-turn |
| Orchestration | **n8n** | Workflows de automatización complejos |
| Database | **Supabase** | PostgreSQL + Vector Store (pgvector) para RAG |
| WhatsApp | **WhatsApp Business API** | Canal principal (98% tasa apertura) |
| Calendar | **Google Calendar API** | Sincronización bidireccional |
| Email | **Resend** | Transactional + marketing automation |
| Analytics | **Vercel Analytics** + custom | Web Analytics + dashboard de negocio |
| Cron | **Vercel Cron Jobs** | Recordatorios, reactivación, reportes |

### Estructura de archivos

```
app/
├── layout.tsx                    # Root layout (fonts, meta, analytics)
├── page.tsx                      # Home
├── servicios/
│   ├── page.tsx                  # Catálogo
│   └── [slug]/page.tsx           # Página individual de servicio (SEO)
├── sobre-nosotros/page.tsx
├── galeria/page.tsx
├── contacto/page.tsx
├── reservar/page.tsx             # Booking flow
├── aviso-legal/page.tsx
├── politica-privacidad/page.tsx
├── politica-cookies/page.tsx
├── api/
│   ├── chat/route.ts             # Agente IA (web chat)
│   ├── whatsapp/
│   │   ├── webhook/route.ts      # Webhook de WhatsApp Business API
│   │   └── send/route.ts         # Envío de mensajes WhatsApp
│   ├── booking/
│   │   ├── create/route.ts       # Crear reserva
│   │   ├── cancel/route.ts       # Cancelar
│   │   └── reschedule/route.ts   # Reprogramar
│   ├── calendar/
│   │   ├── sync/route.ts         # Sincronización con Google Calendar
│   │   └── availability/route.ts # Consulta disponibilidad
│   ├── reviews/route.ts          # Proxy Google Places
│   ├── lead/route.ts             # Gestión de leads
│   └── cron/
│       ├── reminders/route.ts    # Recordatorios 24h
│       ├── followup/route.ts     # Seguimiento post-servicio
│       └── reactivation/route.ts # Reactivación clientes inactivos
├── dashboard/                    # Dashboard del propietario
│   ├── layout.tsx                # Layout con auth
│   ├── page.tsx                  # Overview (reservas, no-shows, revenue)
│   ├── reservas/page.tsx
│   ├── clientes/page.tsx
│   └── analytics/page.tsx
├── llms.txt/route.ts
└── llms-full.txt/route.ts

components/
├── ui/                           # Componentes base (button, input, card, etc.)
├── booking/
│   ├── ServiceSelector.tsx
│   ├── StylistPicker.tsx
│   ├── CalendarView.tsx
│   ├── TimeSlots.tsx
│   └── BookingConfirmation.tsx
├── chat/
│   ├── ChatWidget.tsx
│   └── ChatMessage.tsx
├── dashboard/
│   ├── StatsCard.tsx
│   ├── BookingTable.tsx
│   └── Charts.tsx
└── ...                           # Shared components (Header, Footer, etc.)

lib/
├── ai/
│   ├── agent.ts                  # Configuración del agente IA
│   ├── tools.ts                  # Tools del agente (booking, calendar, info)
│   ├── knowledge.ts              # RAG knowledge base
│   └── prompts.ts                # System prompts
├── db/
│   ├── supabase.ts
│   ├── schema.sql                # Schema de la base de datos
│   └── queries.ts
├── calendar/
│   └── google-calendar.ts
├── whatsapp/
│   ├── client.ts
│   └── templates.ts              # Templates de mensajes
├── email/
│   └── resend.ts
└── utils/
    ├── seo.ts                    # Helpers para meta tags y schema
    └── analytics.ts
```

### Agente IA (Tier 3)

El agente de Tier 3 es **multicanal y autónomo**:

**Canales**: Web chat + WhatsApp + Instagram DM
**Capacidades**:
- Consultas de servicios, precios, disponibilidad
- Reserva end-to-end (selección de servicio → estilista → fecha/hora → confirmación)
- Reprogramación y cancelación
- Upselling contextual (basado en historial del cliente)
- FAQs complejas con NLP contextual
- Recordatorios automáticos (24h antes)
- Seguimiento post-servicio
- Solicitud de reviews

**Arquitectura del agente**:
- Model: Claude Sonnet (cost-effective, excelente en español)
- Tools: booking_create, booking_cancel, booking_reschedule, check_availability, get_services, get_client_history
- RAG: Vector store en Supabase (pgvector) con toda la información del negocio
- Memory: Historial de conversación por cliente
- Temperatura: 0.4 (equilibrio entre naturalidad y consistencia)

---

## SEO/GEO por tier

| Elemento | Tier 1 | Tier 2 | Tier 3 |
|---|:---:|:---:|:---:|
| Meta tags (title, description) | X | X | X |
| Open Graph + Twitter Cards | X | X | X |
| Canonical URLs | X | X | X |
| Sitemap XML | X | X | X |
| robots.txt | X | X | X |
| JSON-LD LocalBusiness | X | X | X |
| JSON-LD Review (aggregateRating) | X | X | X |
| llms.txt + llms-full.txt | X | X | X |
| Contenido atómico (40-60 words) | X | X | X |
| Páginas individuales por servicio | | X | X |
| JSON-LD Service | | X | X |
| JSON-LD FAQ | | X | X |
| Blog / contenido SEO | | | X |
| JSON-LD Article | | | X |
| Structured data para reservas | | | X |

---

## Performance targets

| Métrica | Target | Medición |
|---|---|---|
| LCP | < 2.5s | Lighthouse / PageSpeed Insights |
| INP | < 200ms | Chrome UX Report |
| CLS | < 0.1 | Lighthouse |
| TTFB | < 800ms | Server timing |
| Total bundle JS | < 100KB (T1), < 150KB (T2), < 250KB (T3) | Build output |
| Lighthouse Performance | > 90 | Lighthouse CI |
| Lighthouse Accessibility | > 95 | Lighthouse CI |
| Lighthouse SEO | > 95 | Lighthouse CI |
| Lighthouse Best Practices | > 95 | Lighthouse CI |

---

## Deployment

Todas las webs se despliegan en **Vercel**:

- **Tier 1**: Static adapter → CDN global → cache inmutable
- **Tier 2**: Hybrid (static + serverless) → Edge Functions para bot
- **Tier 3**: Full Next.js → Edge + Serverless Functions → Cron Jobs

**Configuración estándar de Vercel**:
```json
{
  "headers": [
    {
      "source": "/(.*)",
      "headers": [
        { "key": "X-Content-Type-Options", "value": "nosniff" },
        { "key": "X-Frame-Options", "value": "DENY" },
        { "key": "Referrer-Policy", "value": "strict-origin-when-cross-origin" },
        { "key": "Permissions-Policy", "value": "camera=(), microphone=(), geolocation=(self)" },
        { "key": "Strict-Transport-Security", "value": "max-age=31536000; includeSubDomains" }
      ]
    }
  ]
}
```

**Para demos**: Añadir Vercel Password Protection + headers noindex.
