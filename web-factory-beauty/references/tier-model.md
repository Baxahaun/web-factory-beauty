# Tier Model

Definición de los 3 tiers de servicio del modelo WaaS y la matriz de decisión para recomendar el tier adecuado según el perfil del negocio.

## Table of Contents
- [Filosofía del modelo](#filosofía-del-modelo)
- [Tier 1: Cimientos Digitales](#tier-1-cimientos-digitales)
- [Tier 2: Crecimiento y Retención](#tier-2-crecimiento-y-retención)
- [Tier 3: Ecosistema Operativo Autónomo](#tier-3-ecosistema-operativo-autónomo)
- [Comparativa rápida](#comparativa-rápida)
- [Matriz de decisión](#matriz-de-decisión)
- [Reglas de override](#reglas-de-override)

---

## Filosofía del modelo

El modelo WaaS transforma el Capex (inversión inicial de 4.000-10.000€ de una agencia tradicional) en Opex (gasto operativo predecible mensual). Cada tier escala en funcionalidad y automatización, manteniendo siempre:

**Requisitos innegociables en TODOS los tiers:**
- A11y: WCAG 2.1 AA, semántica HTML, ARIA, contraste 4.5:1, navegación por teclado
- Mobile First: diseño mobile-first, botones thumb-friendly (44-48px), tipografía mín. 16px
- SEO: meta tags, Open Graph, heading hierarchy, alt texts, sitemap, canonical URLs
- GEO: LocalBusiness schema JSON-LD, Google Business Profile integration, "near me" optimization
- Hardening: CSP headers, HSTS, XSS protection, sanitización inputs, TLS 1.3
- High Performance: LCP <2.5s, INP <200ms, CLS <0.1, lazy loading, image optimization
- Legal: Aviso Legal, Política de Privacidad, Política de Cookies (LSSI-CE + RGPD) auto-insertados
- GEO avanzado: llms.txt + llms-full.txt para Generative Engine Optimization, contenido atómico (40-60 palabras tras H2)

**Setup fee**: 0€ si el cliente acepta el diseño estándar propuesto. Desde 500€ si solicita modificaciones estructurales. Esta política blinda contra el scope creep y educa al cliente a confiar en el criterio experto.

---

## Tier 1: Cimientos Digitales (WaaS Esencial)

**Mensualidad: 99€ - 129€ | Setup: 0€ (estándar) / desde 500€ (modificaciones)**

### Entregables
- Web estandarizada de 5-7 páginas:
  - Home (hero + servicios destacados + testimonios + CTA)
  - Servicios (catálogo completo con precios y duraciones)
  - Sobre nosotros (historia + equipo)
  - Galería (fotos de trabajos e instalaciones — sin rostros de clientes)
  - Contacto (mapa, teléfono, formulario, horarios)
  - Aviso Legal + Privacidad + Cookies (auto-generados)
- Hosting de alto rendimiento (Vercel Edge Network)
- Dominio propio (.es / .com)
- Certificado SSL (Let's Encrypt, auto-renovable)
- Actualizaciones técnicas continuas
- Soporte técnico básico
- Botones de redirección a su software de gestión actual (Fresha, Booksy, etc.)
- Google Business Profile vinculado
- Schema markup LocalBusiness + Review
- Sitemap XML auto-generado
- llms.txt para GEO

### Stack técnico
- **Astro** (static output) — máximo rendimiento, zero JS por defecto
- **Tailwind CSS** — utility-first, mobile-first
- **Vercel** — deploy, CDN, edge caching
- Sin backend — todo estático

### Qué NO incluye
- Sistema de reservas propio (redirige al existente)
- CRM o gestión de leads
- Bot conversacional
- Sincronización con RRSS
- Agente IA

### Cliente ideal
Salones emergentes, estilistas independientes, negocios que operan con agendas en papel o solo WhatsApp. Quieren profesionalizar su imagen digital sin inversión inicial. Típicamente: `digital_maturity.score` 0-3.

---

## Tier 2: Crecimiento y Retención

**Mensualidad: 199€ - 249€ | Setup: 0€ (estándar) / desde 500€ (alteraciones de lógica)**

### Entregables
Todo lo de Tier 1, más:
- **Formularios avanzados de cualificación de leads** integrados con CRM básico
  - Formulario de contacto inteligente (tipo de servicio, preferencia de estilista, disponibilidad)
  - Los leads llegan estructurados, no como emails sueltos
- **Sincronización automática de galerías desde Instagram**
  - Feed de Instagram embebido o sincronizado periódicamente
  - Actualización visual sin intervención del salón
- **Bot conversacional web (Knowledge Base Bot)**
  - Responde FAQs: precios, servicios, horarios, ubicación, disponibilidad
  - Limitado a información pre-entrenada del negocio
  - Widget embebido en la web
  - NO gestiona reservas (solo informa y redirige)
- **Dashboard básico de leads**
  - Registro de consultas recibidas
  - Estado de leads (nuevo, contactado, convertido)
- **Review widget** — muestra reviews de Google en la web
- **Local SEO avanzado** — páginas de servicio individuales optimizadas

### Stack técnico
- **Astro + React Islands** — contenido estático + islas de interactividad para formularios y bot
- **Tailwind CSS**
- **Resend** — envío de formularios y notificaciones
- **Supabase** — CRM básico y almacenamiento de leads
- **Vercel** — deploy + edge functions para el bot
- **Bot**: Vercel AI SDK + Claude API (Knowledge Base limitada a datos del negocio)

### Qué NO incluye
- Agente IA multicanal (WhatsApp/Instagram)
- Sincronización bidireccional con calendarios
- Recordatorios automáticos de citas
- Gestión autónoma de reservas
- Reprogramación automática

### Cliente ideal
Negocios consolidados con base de clientes estable pero gestión caótica. Necesitan estructurar la captación de leads y responder consultas fuera de horas pico sin depender del teléfono. Típicamente: `digital_maturity.score` 4-6.

---

## Tier 3: Ecosistema Operativo Autónomo (IA Total)

**Mensualidad: 349€ - 499€ | Setup: 300€ - 500€ (mapeo de servicios, duraciones, conexión calendarios)**

El setup en este tier se justifica por el trabajo técnico de mapeo inicial:
- Configuración de todos los servicios con duraciones exactas
- Conexión con calendarios individuales de cada estilista
- Entrenamiento del agente IA con el conocimiento específico del negocio
- Tests de flujos conversacionales

### Entregables
Todo lo de Tier 2, más:
- **Agente IA Multicanal**
  - WhatsApp Business API — canal principal (98% tasa de apertura)
  - Instagram DM — respuesta automática a consultas
  - Web chat — integrado en la web
  - El agente maneja:
    - Consultas de servicios, precios, disponibilidad
    - Reserva completa de citas (end-to-end)
    - Reprogramación y cancelación
    - Upselling basado en historial del cliente
    - FAQs complejas con NLP contextual
- **Sincronización bidireccional con calendarios**
  - Google Calendar / calendarios de la plataforma de booking
  - Cada estilista tiene su calendario sincronizado
  - Disponibilidad en tiempo real
- **Recordatorios automáticos 24h antes de la cita**
  - WhatsApp + SMS fallback
  - Botones interactivos: Confirmar / Cambiar / Cancelar
  - Reduce no-shows del 15% al ~2%
- **Reprogramación autónoma**
  - Si el cliente cancela, el agente ofrece alternativas inmediatamente
  - Gestiona lista de espera para huecos liberados
- **Secuencias de fidelización post-servicio**
  - Mensaje de seguimiento 24-48h después del servicio
  - Solicitud de review en Google
  - Recordatorio de próximo tratamiento basado en frecuencia histórica
  - Campañas de reactivación para clientes inactivos
- **Analytics dashboard**
  - Reservas por canal (web, WhatsApp, Instagram)
  - Tasa de no-shows vs periodo anterior
  - Horarios pico de demanda
  - Servicios más solicitados
  - Conversión de leads

### Stack técnico
- **Next.js 14+** (App Router) — SSR/ISR, API routes para webhooks
- **TypeScript** — type safety end-to-end
- **Tailwind CSS** — mobile-first
- **n8n** — orquestación del agente IA, workflows de automatización
- **Claude API** (Sonnet) — modelo principal del agente conversacional
- **WhatsApp Business API** — canal de comunicación primario
- **Google Calendar API** — sincronización de calendarios
- **Supabase** — base de datos, vector store para RAG, auth
- **Vercel** — deploy, edge functions, cron jobs

### Qué NO incluye (upsells futuros)
- E-commerce (venta de productos, bonos, tarjetas regalo)
- AR virtual try-ons (prueba virtual de colores/cortes)
- Multi-location management
- Efectos WebGPU avanzados
- App nativa

### Cliente ideal
Salones de gran capacidad con alto flujo de público (4+ estilistas), donde los no-shows cuestan dinero cuantificable y la saturación de WhatsApp/teléfono impide crecer. Típicamente: `digital_maturity.score` 5-10 (amplio rango porque el dolor operativo puede existir independientemente de la madurez digital).

---

## Comparativa rápida

| Característica | Tier 1 | Tier 2 | Tier 3 |
|---|:---:|:---:|:---:|
| Web profesional (5-7 páginas) | X | X | X |
| Hosting + Dominio + SSL | X | X | X |
| SEO/GEO + Schema markup | X | X | X |
| A11y WCAG 2.1 AA | X | X | X |
| Mobile First + High Performance | X | X | X |
| Legal (Aviso, Privacidad, Cookies) | X | X | X |
| GEO (llms.txt) | X | X | X |
| Hardening (CSP, HSTS, XSS) | X | X | X |
| Formularios inteligentes + CRM | | X | X |
| Instagram sync | | X | X |
| Bot web (FAQs) | | X | X |
| Review widget | | X | X |
| Agente IA multicanal (WhatsApp/IG) | | | X |
| Reserva end-to-end por IA | | | X |
| Sincronización calendarios | | | X |
| Recordatorios automáticos | | | X |
| Reprogramación autónoma | | | X |
| Fidelización post-servicio | | | X |
| Analytics dashboard | | | X |
| **Mensualidad** | **99-129€** | **199-249€** | **349-499€** |
| **Setup** | **0€** | **0€** | **300-500€** |

---

## Matriz de decisión

### Algoritmo de recomendación

```python
def recommend_tier(profile):
    score = profile.digital_maturity.score

    # Señales fuertes para Tier 3
    tier3_signals = [
        profile.identity.team_size >= 4,
        "no-shows" in profile.goals.pain_points,
        "saturación" in profile.goals.pain_points or "demasiadas llamadas" in profile.goals.pain_points,
        profile.services.categories and len(flatten_services(profile.services)) > 15,
        profile.reviews.total_count > 100,
        profile.goals.wants_online_booking and not profile.digital_maturity.has_booking_system,
    ]

    # Señales fuertes para Tier 2
    tier2_signals = [
        profile.digital_maturity.has_booking_system,  # Ya tiene booking, necesita web que complemente
        profile.social_media.instagram.followers > 2000,
        profile.content.posting_frequency >= "2/semana",
        any(p in profile.goals.pain_points for p in ["leads", "gestión", "organización"]),
        profile.identity.team_size >= 2,
    ]

    # Decisión
    tier3_count = sum(tier3_signals)
    tier2_count = sum(tier2_signals)

    if tier3_count >= 3:
        return Tier(3, confidence=tier3_count/len(tier3_signals))
    elif tier2_count >= 2 or score >= 4:
        return Tier(2, confidence=tier2_count/len(tier2_signals))
    else:
        return Tier(1, confidence=1 - score/10)
```

### Pesos de la matriz

| Factor | Peso | Tier 1 indicado | Tier 2 indicado | Tier 3 indicado |
|---|:---:|---|---|---|
| `digital_maturity.score` | 25% | 0-3 | 4-6 | 7-10 |
| `identity.team_size` | 15% | 1 | 2-3 | 4+ |
| `services.price_tier` | 10% | economico | medio | premium/lujo |
| `goals.pain_points` (tipo) | 20% | "no tengo web" | "caos admin" | "no-shows, saturación" |
| `social_media` engagement | 10% | Sin RRSS activas | RRSS activas sin sistema | RRSS activas + alto volumen |
| `goals.primary_goal` | 15% | "existir online" | "captar más clientes" | "automatizar operaciones" |
| `reviews.total_count` | 5% | <20 | 20-100 | >100 |

---

## Reglas de override

El usuario (operador de la agencia) puede SIEMPRE cambiar la recomendación. Casos válidos:

1. **Upgrade forzado**: El negocio tiene score bajo pero presupuesto alto y dolor claro → subir tier
2. **Downgrade estratégico**: Empezar con Tier 1 para demostrar valor, con plan de upgrade a 6 meses
3. **Tier 3 sin booking**: El negocio no tiene sistema de reservas → Tier 3 incluye la implementación completa, lo cual justifica el setup fee
4. **Multi-location**: Si tiene múltiples sedes, considerar Tier 3 como mínimo

Cuando el usuario hace override, marcar `recommended_tier.user_override: true` en el perfil y documentar la razón en `recommended_tier.justification`.
