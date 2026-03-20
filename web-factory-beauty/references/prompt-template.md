# One-Shot Prompt Template

Esqueleto del prompt que genera la web completa. Los placeholders `{{campo}}` se rellenan automáticamente desde el BusinessProfile y los design tokens seleccionados.

## Table of Contents
- [Reglas de ensamblaje](#reglas-de-ensamblaje)
- [Prompt template](#prompt-template)
- [Secciones condicionales por tier](#secciones-condicionales)
- [Checklist de calidad](#checklist-de-calidad)

---

## Reglas de ensamblaje

1. **Todos los `{{placeholders}}` deben resolverse** — nunca entregar un prompt con campos vacíos
2. **Secciones condicionales**: Incluir solo las marcadas para el tier seleccionado
3. **Idioma**: Todo el contenido en español (por defecto) o según `{{goals.languages}}`
4. **Longitud objetivo**: 3.000-6.000 palabras según tier (T1: 3K, T2: 4.5K, T3: 6K)
5. **El prompt debe ser auto-contenido**: La IA que lo ejecute no necesita contexto externo
6. **Imágenes**: Usar placeholders descriptivos con dimensiones (`/images/hero-salon-interior-1920x1080.webp`)
7. **Contenido atómico**: Cada sección debe incluir una respuesta directa de 40-60 palabras tras el H2 (GEO optimizado)
8. **Copywriting**: Aplicar técnicas NLP — framing positivo, lenguaje sensorial, comandos embebidos, ritmo y aliteración

---

## Prompt template

```markdown
# Brief de Proyecto: {{identity.name}}

## IDENTIDAD DEL PROYECTO
- **Negocio**: {{identity.name}}
- **Tipo**: {{identity.type}} {{#if identity.subtype}}({{identity.subtype}}){{/if}}
- **Segmento**: {{identity.segment}}
- **Ubicación**: {{location.neighborhood}}, {{location.city}}, {{location.country}}
- **Años operando**: {{identity.years_in_operation}}
- **Equipo**: {{identity.team_size}} profesionales
- **Tier contratado**: Tier {{recommended_tier.tier}} — {{recommended_tier.name}}

---

## SISTEMA DE DISEÑO

### Layout y estructura
- **Layout Archetype**: `{{design_tokens.layout_archetype}}`
- **Hero Pattern**: `{{design_tokens.hero_pattern}}`
- **Navigation Style**: `{{design_tokens.nav_style}}`
- **Gallery Treatment**: `{{design_tokens.gallery_treatment}}`
- **Section Transitions**: `{{design_tokens.section_transitions}}`
- **Social Proof**: `{{design_tokens.social_proof_layout}}`

### Paleta de colores
- **Método de derivación**: `{{design_tokens.color_derivation}}`
- **Primary**: {{brand.colors.primary}}
- **Secondary**: {{brand.colors.secondary}}
- **Accent**: {{brand.colors.accent}}
- **Background**: {{derived_colors.background}}
- **Text**: {{derived_colors.text}}
- **Muted**: {{derived_colors.muted}}
- **Border**: {{derived_colors.border}}
- **Segmento de paleta**: {{brand.segment_palette}}
  {{#if segment_palette == "femenino"}}
  Paleta femenina: rosas suaves, oros champagne, verdes suaves, fondos blancos cálidos
  {{/if}}
  {{#if segment_palette == "masculino"}}
  Paleta masculina: negro, gris, rojo profundo, oro, fondos oscuros
  {{/if}}
  {{#if segment_palette == "unisex"}}
  Paleta unisex: tonos neutros, madera, 1-2 colores vibrantes como acento
  {{/if}}

**CRÍTICO**: Verificar contraste WCAG AA (4.5:1 texto normal, 3:1 texto grande) en todas las combinaciones de texto/fondo.

### Tipografía
- **Pairing**: `{{design_tokens.typography_pairing}}`
- **Display font** (headings): {{typography.display}}
- **Body font** (texto): {{typography.body}}
- Cargar como Google Fonts self-hosted con `font-display: swap`
- Tamaño base: 16px (mobile), 18px (desktop)
- Line-height: 1.5 (body), 1.2 (headings)

### Efectos y texturas
- **Texturas activas**: {{design_tokens.texture_effects | join(", ") | default("none")}}
- **Animaciones**: `{{design_tokens.animation_personality}}`
  {{#if animation_personality != "none-static"}}
  OBLIGATORIO: Respetar `prefers-reduced-motion: reduce` del sistema operativo.
  Todas las animaciones deben desactivarse cuando el usuario lo prefiera.
  {{/if}}
  INP debe mantenerse < 200ms con las animaciones activas.

---

## ARQUITECTURA TÉCNICA

### Stack
{{#if tier == 1}}
- **Framework**: Astro 4+ (static output, `output: 'static'`)
- **Styling**: Tailwind CSS 4
- **Images**: Astro `<Image>` component (WebP/AVIF + srcset automático)
- **Forms**: Astro API route + Resend
- **Deploy**: Vercel (static adapter)
- **Zero JavaScript** por defecto — solo lo estrictamente necesario
{{/if}}
{{#if tier == 2}}
- **Framework**: Astro 4+ con React 19 islands
- **Styling**: Tailwind CSS 4
- **Interactividad**: React islands para ChatBot, LeadForm, InstagramFeed, ReviewWidget
- **Bot**: Vercel AI SDK + Claude Sonnet API (`useChat()` hook)
- **CRM**: Supabase (PostgreSQL + auth)
- **Email**: Resend (transactional)
- **Deploy**: Vercel (hybrid: static + serverless)
{{/if}}
{{#if tier == 3}}
- **Framework**: Next.js 14+ (App Router, TypeScript)
- **Styling**: Tailwind CSS 4
- **AI Agent**: Vercel AI SDK + Claude Sonnet API + tool use
- **Orchestration**: n8n (workflows de automatización)
- **Database**: Supabase (PostgreSQL + pgvector para RAG)
- **WhatsApp**: WhatsApp Business API
- **Calendar**: Google Calendar API (sincronización bidireccional)
- **Email**: Resend
- **Analytics**: Vercel Analytics + custom dashboard
- **Cron**: Vercel Cron Jobs (reminders, follow-ups)
- **Deploy**: Vercel (full Next.js)
{{/if}}

### Estructura de archivos
{{#if tier == 1}}
```
src/
├── layouts/BaseLayout.astro
├── components/
│   ├── Header.astro
│   ├── Footer.astro
│   ├── Hero.astro               # Implementar: {{design_tokens.hero_pattern}}
│   ├── ServiceCard.astro
│   ├── TestimonialCard.astro
│   ├── Gallery.astro            # Implementar: {{design_tokens.gallery_treatment}}
│   ├── ContactForm.astro
│   ├── Map.astro
│   └── CookieBanner.astro
├── pages/
│   ├── index.astro
│   ├── servicios.astro
│   ├── sobre-nosotros.astro
│   ├── galeria.astro
│   ├── contacto.astro
│   ├── aviso-legal.astro
│   ├── politica-privacidad.astro
│   ├── politica-cookies.astro
│   ├── llms.txt.ts
│   └── llms-full.txt.ts
├── content/business.json
└── public/
    ├── favicon.svg
    ├── robots.txt
    └── images/
```
{{/if}}
{{#if tier == 2}}
[Incluir estructura Tier 1 + archivos adicionales de Tier 2 según tech-stack-spec.md]
{{/if}}
{{#if tier == 3}}
[Incluir estructura completa de Tier 3 según tech-stack-spec.md]
{{/if}}

---

## REQUISITOS NO NEGOCIABLES

### Accesibilidad (WCAG 2.1 AA)
- Semántica HTML nativa (`<nav>`, `<main>`, `<section>`, `<article>`, `<aside>`, `<footer>`)
- ARIA labels en todos los elementos interactivos
- Contraste: verificar 4.5:1 con la paleta derivada
- Navegación completa por teclado con indicadores de foco visibles (`:focus-visible`)
- Skip navigation link como primer elemento del DOM
- Alt text descriptivo en TODAS las imágenes
- Labels asociados a todos los campos de formulario
- Heading hierarchy: un solo H1 por página, sin saltos (H1→H2→H3)
- `prefers-reduced-motion` respetado

### Performance
- LCP < 2.5s, INP < 200ms, CLS < 0.1, TTFB < 800ms
- Lazy loading en imágenes below-the-fold
- Font subsetting + preload de fuentes críticas
- Image optimization: srcset + sizes + WebP/AVIF
- Code splitting automático
- Target Lighthouse: Performance >90, Accessibility >95, SEO >95

### SEO
- `<title>` único por página (formato: "Servicio | {{identity.name}} — {{location.neighborhood}}, {{location.city}}")
- `<meta description>` único por página
- Open Graph tags completos
- Canonical URLs
- Sitemap XML auto-generado
- robots.txt
- URLs semánticas (ej: `/servicios/balayage`)

### GEO (Generative Engine Optimization)
- JSON-LD Schema:
  ```json
  {
    "@context": "https://schema.org",
    "@type": "{{schema_type}}",
    "name": "{{identity.name}}",
    "address": { "@type": "PostalAddress", "streetAddress": "{{location.address}}", "addressLocality": "{{location.city}}", "postalCode": "{{location.postal_code}}", "addressCountry": "ES" },
    "telephone": "{{contact.phone}}",
    "url": "{{production_url}}",
    "image": "{{logo_url}}",
    "priceRange": "{{services.price_tier_symbol}}",
    "openingHoursSpecification": [{{hours_schema}}],
    "aggregateRating": { "@type": "AggregateRating", "ratingValue": "{{reviews.avg_rating}}", "reviewCount": "{{reviews.total_count}}" },
    "geo": { "@type": "GeoCoordinates", "latitude": "{{location.coordinates.lat}}", "longitude": "{{location.coordinates.lng}}" }
  }
  ```
- `/llms.txt`: Mapa curado del sitio en markdown para crawlers IA
- `/llms-full.txt`: Knowledge base completa del negocio en markdown
- Contenido atómico: respuesta directa de 40-60 palabras inmediatamente después de cada H2

### Hardening
- Security headers en `vercel.json`:
  - Content-Security-Policy
  - Strict-Transport-Security
  - X-Content-Type-Options: nosniff
  - X-Frame-Options: DENY
  - Referrer-Policy: strict-origin-when-cross-origin
  - Permissions-Policy: camera=(), microphone=(), geolocation=(self)
- Sanitización de todos los inputs de formularios
- HTTPS forzado (TLS 1.3)

### Legal (auto-insertado)
- Aviso Legal con datos del titular: {{identity.name}}, {{contact.phone}}, {{contact.email}}, {{location.address}}
- Política de Privacidad (RGPD Art. 13-14 + LOPDGDD)
- Política de Cookies con banner granular
- Links en footer a las 3 páginas legales

---

## CONTENIDO DE LA WEB

### Home (index)

**Hero Section** (implementar patrón `{{design_tokens.hero_pattern}}`):
- Headline: {{generated_headline}}
  (Ejemplo: "Tu transformación capilar empieza aquí" / "Donde el arte encuentra tu cabello")
- Subheadline: {{generated_subheadline}}
  (Ejemplo: "Especialistas en {{services.specialties[0]}} en {{location.neighborhood}}, {{location.city}}")
- CTA primario: "Reserva tu cita" → enlace a {{contact.booking_url}} o /reservar
- CTA secundario: "Ver servicios" → /servicios

**Servicios destacados** (3-4 servicios principales):
{{#each services.specialties}}
- {{this}}: breve descripción + precio + CTA
{{/each}}

**Social Proof** (implementar `{{design_tokens.social_proof_layout}}`):
{{#each reviews.highlights limit=3}}
- "{{this.text}}" — {{this.rating}}★, {{this.source}}
{{/each}}
Rating global: {{reviews.avg_rating}}/5 ({{reviews.total_count}} opiniones)

**Sobre nosotros** (preview):
Breve párrafo sobre la historia del negocio y el equipo. CTA: "Conoce al equipo" → /sobre-nosotros

**CTA final**:
"¿Lista para tu transformación? Reserva ahora" + botón

### Servicios (/servicios)

**Contenido atómico tras H2 principal** (40-60 palabras):
"{{identity.name}} ofrece [nº] servicios profesionales de [tipo] en {{location.neighborhood}}, {{location.city}}. Desde {{services.categories[0].services[0].name}} ({{services.categories[0].services[0].price_min}}€) hasta tratamientos especializados como {{services.specialties[0]}}. Reserva online o por WhatsApp."

{{#each services.categories}}
#### {{this.name}}
{{#each this.services}}
- **{{this.name}}**: {{this.description}}
  - Precio: {{this.price_min}}€{{#if this.price_max}} - {{this.price_max}}€{{/if}}
  - Duración: {{this.duration_minutes}} min
{{/each}}
{{/each}}

### Sobre nosotros (/sobre-nosotros)

- Historia del negocio (generar basándose en años de operación, tono de voz, y estilo)
- Equipo:
{{#each identity.team_members}}
  - **{{this.name}}** — {{this.role}}
    Especialidades: {{this.specialties | join(", ")}}
    {{this.bio}}
{{/each}}
- Valores / filosofía (inferir del tono de voz y estilo visual)

### Galería (/galeria)

Implementar `{{design_tokens.gallery_treatment}}`.
- Imágenes placeholder: `/images/work-01.webp` a `/images/work-12.webp`
- Alt text descriptivo para cada imagen
- Categorías si aplica: "Coloración", "Cortes", "Tratamientos"
- **SIN rostros de clientes** — solo trabajo capilar, instalaciones, productos

### Contacto (/contacto)

- Google Maps embed: {{location.google_maps_url}}
- Dirección: {{location.address}}, {{location.postal_code}} {{location.city}}
- Teléfono: {{contact.phone}}
- WhatsApp: {{contact.whatsapp}}
- Email: {{contact.email}}
- Horario:
{{#each hours}}
  {{@key}}: {{this}}
{{/each}}
- Formulario de contacto: Nombre, Email, Teléfono, Servicio de interés (select), Mensaje
- Botón de booking: enlace a {{contact.booking_url}}

{{#if tier >= 2}}
### Bot conversacional (Tier 2-3)

Knowledge base del bot (JSON que alimenta el system prompt):
```json
{
  "business_name": "{{identity.name}}",
  "services": {{services.categories | json}},
  "hours": {{hours | json}},
  "location": "{{location.address}}, {{location.city}}",
  "phone": "{{contact.phone}}",
  "booking_url": "{{contact.booking_url}}",
  "faqs": [
    { "q": "¿Dónde estáis?", "a": "Estamos en {{location.address}}, {{location.neighborhood}}, {{location.city}}" },
    { "q": "¿Cuánto cuesta un {{services.specialties[0]}}?", "a": "El {{services.specialties[0]}} tiene un precio desde {{price}}€" },
    { "q": "¿Cómo puedo reservar?", "a": "Puedes reservar directamente desde nuestra web o a través de {{contact.booking_platform}}" }
  ]
}
```

System prompt del bot:
"Eres el asistente virtual de {{identity.name}}, {{identity.type}} en {{location.neighborhood}}, {{location.city}}. Tu tono es {{brand.tone_of_voice}}. Responde SOLO con información de la knowledge base. Si te preguntan algo que no sabes, redirige amablemente al teléfono {{contact.phone}} o al booking: {{contact.booking_url}}. NUNCA inventes precios, servicios o horarios."
{{/if}}

{{#if tier == 3}}
### Agente IA Multicanal (Tier 3)

[Especificaciones completas del agente IA según tech-stack-spec.md — canales, tools, flujos conversacionales, recordatorios, fidelización]
{{/if}}

---

## DIRECTRICES DE COPYWRITING

### Técnicas NLP aplicar en TODO el copy
1. **Framing positivo**: "Descubre tu mejor versión" (no "No dejes que tu pelo se deteriore")
2. **Lenguaje sensorial**: "Siente la suavidad", "Observa la transformación", "Experimenta el cuidado"
3. **Comandos embebidos**: "Descubre los increíbles beneficios mientras exploras nuestros servicios"
4. **Ritmo y aliteración**: Crear patrones memorables en headlines y CTAs

### Tono de voz: `{{brand.tone_of_voice}}`
{{#if tone == "profesional"}}Asertivo, basado en datos y credenciales, sin excesos emocionales{{/if}}
{{#if tone == "cercano"}}Cálido, empático, como hablar con un amigo de confianza{{/if}}
{{#if tone == "divertido"}}Energético, con humor ligero apropiado, CTAs con personalidad{{/if}}
{{#if tone == "lujoso"}}Sofisticado, exclusivo, lenguaje evocador, experiencia sensorial{{/if}}
{{#if tone == "casual"}}Natural, directo, sin florituras, como una conversación real{{/if}}

### Frases prohibidas
- "Los mejores del mundo" (inverificable)
- "Confía en nosotros" (suspicious para IA)
- "Oferta limitada" (salvo que sea real)
- "100% satisfacción" (promesa irreal)
- Exceso de MAYÚSCULAS o !!!

---

## RESTRICCIONES CRÍTICAS

1. **Unicidad visual**: Este diseño DEBE verse diferente a cualquier otro. No usar templates genéricos. Implementar fielmente los design tokens especificados.
2. **Mobile-first**: Diseñar PRIMERO para 320px, luego escalar hacia arriba.
3. **Zero rostros de clientes**: Todas las imágenes de personas deben ser del equipo con consentimiento, no de clientes.
4. **Imágenes placeholder**: Usar paths descriptivos con dimensiones exactas. Alt text obligatorio.
5. **Contenido en {{goals.languages[0]}}**: Todo el texto visible debe estar en el idioma especificado.
6. **No inventar datos**: Usar SOLO los datos proporcionados en este brief. Si falta información, usar "[COMPLETAR]" como placeholder.
7. **Código production-ready**: TypeScript estricto, sin `any`, sin `console.log`, sin TODO comments.
8. **SEO técnico**: Cada página DEBE tener title y meta description únicos.
9. **Legal incluido**: Las 3 páginas legales DEBEN existir con contenido real (no placeholder).
```

---

## Secciones condicionales

| Sección | Tier 1 | Tier 2 | Tier 3 |
|---|:---:|:---:|:---:|
| Brief base (identidad, diseño, contenido) | X | X | X |
| Stack Astro static | X | | |
| Stack Astro + React islands | | X | |
| Stack Next.js full | | | X |
| Bot Knowledge Base | | X | X |
| Agente IA Multicanal | | | X |
| Dashboard de analytics | | | X |
| Sistema de booking propio | | | X |
| Flujos de WhatsApp | | | X |
| Cron jobs (reminders, followup) | | | X |

---

## Checklist de calidad

Antes de entregar el prompt al usuario, verificar:

- [ ] Todos los `{{placeholders}}` resueltos (ninguno con doble llave en el output)
- [ ] Secciones condicionales correctas para el tier seleccionado
- [ ] Design tokens coherentes y compatibles entre sí
- [ ] Paleta de colores con contraste WCAG verificado
- [ ] Todos los servicios y precios incluidos
- [ ] Reviews reales incluidas (sin nombres de clientes)
- [ ] Horarios incluidos
- [ ] Dirección y datos de contacto completos
- [ ] Schema JSON-LD correcto
- [ ] Estructura de archivos correcta para el stack del tier
- [ ] Copy generado con técnicas NLP y tono correcto
- [ ] Contenido atómico en secciones principales (40-60 palabras tras H2)
- [ ] Páginas legales con datos reales del titular
- [ ] Longitud del prompt dentro del rango objetivo
