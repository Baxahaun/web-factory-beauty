# Scraping Playbooks

Workflows detallados por plataforma para extraer datos del negocio usando las herramientas MCP disponibles. Cada playbook mapea datos extraídos a campos del `BusinessProfile` schema.

## Table of Contents
- [Protocolo general](#protocolo-general)
- [Instagram Playbook](#instagram-playbook)
- [Facebook Playbook](#facebook-playbook)
- [Google Business Playbook](#google-business-playbook)
- [TikTok Playbook](#tiktok-playbook)
- [Booking Platform Playbook](#booking-platform-playbook)
- [Web actual Playbook](#web-actual-playbook)
- [Protocolo legal durante scraping](#protocolo-legal-durante-scraping)
- [Fallback Strategy](#fallback-strategy)
- [Data Quality Checklist](#data-quality-checklist)

---

## Protocolo general

**Herramientas principales:**
- `mcp__Claude_in_Chrome__navigate` — Navegar a URLs
- `mcp__Claude_in_Chrome__get_page_text` — Extraer texto de la página
- `mcp__Claude_in_Chrome__read_page` — Leer elementos estructurados
- `mcp__Claude_in_Chrome__computer` — Scroll, clicks, interacciones
- `mcp__Claude_in_Chrome__find` — Buscar texto específico en la página
- `WebFetch` — Fallback para páginas públicas sin JS

**Reglas:**
1. Scraping secuencial (una plataforma a la vez) — Chrome opera en una pestaña activa
2. Presentar SIEMPRE datos extraídos al usuario para validación antes de avanzar
3. Nunca almacenar imágenes con rostros identificables (ver [Protocolo legal](#protocolo-legal-durante-scraping))
4. Si una plataforma bloquea, documentar qué falta y pedir al usuario que lo proporcione manualmente
5. Orden recomendado: Instagram → Google Business → Facebook → Booking Platform → TikTok → Web actual

---

## Instagram Playbook

Instagram es la fuente primaria de datos. Sesión autenticada disponible en Chrome del usuario.

### Paso 1: Navegar al perfil
```
mcp__Claude_in_Chrome__navigate(url: "https://instagram.com/{handle}")
```

### Paso 2: Extraer datos del perfil
```
mcp__Claude_in_Chrome__get_page_text()
```

**Extraer y mapear:**

| Dato a extraer | Campo del schema |
|---|---|
| Nombre de la cuenta | `identity.name` (validar con lo proporcionado) |
| Bio completa | `social_media.instagram.bio` |
| Link en bio | `social_media.instagram.bio_link` |
| Número de seguidores | `social_media.instagram.followers` |
| Número de seguidos | `social_media.instagram.following` |
| Número de publicaciones | `social_media.instagram.posts_count` |
| Categoría del negocio | `social_media.instagram.category` |
| Es cuenta de empresa | `social_media.instagram.is_business_account` |
| Teléfono (si visible en bio) | `contact.phone` |
| Email (si visible en bio) | `contact.email` |
| Dirección (si visible) | `location.address` |
| Hashtags en bio | `content.top_hashtags` (inicio) |

### Paso 3: Analizar la bio para servicios y tono

Procesar el texto de la bio para inferir:
- **Servicios mencionados** → `services.specialties` (ej: "Especialistas en balayage" → balayage como specialty)
- **Tono de voz** → `brand.tone_of_voice` (formal, cercano, divertido, lujoso...)
- **Segmento** → `identity.segment` (indicadores: "caballeros"=masculino, "beauty salon"=femenino, ambos=unisex)
- **Link en bio** → seguir si es Linktree/similar para extraer más URLs (web, booking, etc.)

### Paso 4: Scroll para analizar posts recientes

```
mcp__Claude_in_Chrome__computer(action: "scroll", coordinate: [512, 400], direction: "down", amount: 3)
```

Repetir scroll 3-4 veces para cargar 15-20 posts. Tras cada scroll:
```
mcp__Claude_in_Chrome__get_page_text()
```

**Analizar de los posts visibles:**

| Dato a extraer | Campo del schema |
|---|---|
| Frecuencia de publicación (fechas visibles) | `content.posting_frequency` |
| Likes promedio (si visibles) | `social_media.instagram.avg_likes` |
| Comentarios promedio | `social_media.instagram.avg_comments` |
| Hashtags recurrentes | `content.top_hashtags` |
| Temas de contenido | `content.content_themes` |
| Tipo de contenido dominante | `content.primary_content_type` |
| Servicios mencionados en captions | `services.categories` (inferir) |
| Precios mencionados | `services.categories[].services[].price_min/max` |
| Calidad visual | `content.content_quality` |

### Paso 5: Leer 3-5 captions representativos

Hacer click en posts individuales para leer captions completos:
```
mcp__Claude_in_Chrome__computer(action: "click", coordinate: [x, y])  // click en un post
mcp__Claude_in_Chrome__get_page_text()  // leer caption completo
```

Guardar 3-5 captions representativos en `content.sample_captions` para análisis de tono.

### Paso 6: Inferir estilo visual

Del feed analizado, inferir:
- **Paleta de colores dominante** → `brand.colors` (tonos cálidos/fríos, saturación, luminosidad)
- **Estilo visual** → `brand.visual_style` (moderno, clásico, edgy, minimalista, glamuroso, natural, industrial, vintage, boho)
- **Keywords estéticas** → `brand.aesthetic_keywords`
- **Paleta por segmento** → `brand.segment_palette`

### Cálculo de engagement rate
```
engagement_rate = ((avg_likes + avg_comments) / followers) * 100
```
Guardar en `social_media.instagram.engagement_rate`

---

## Facebook Playbook

### Paso 1: Navegar a la página
```
mcp__Claude_in_Chrome__navigate(url: "{facebook_page_url}")
```

### Paso 2: Extraer datos de la página
```
mcp__Claude_in_Chrome__get_page_text()
```

**Extraer y mapear:**

| Dato | Campo |
|---|---|
| Nombre de la página | `social_media.facebook.page_name` |
| Categoría | `social_media.facebook.category` |
| Puntuación (estrellas) | `social_media.facebook.rating` |
| Número de opiniones | `social_media.facebook.review_count` |
| Likes de la página | `social_media.facebook.likes` |
| Sección "Información" | `social_media.facebook.about` |
| Teléfono | `contact.phone` (cruzar con Instagram) |
| Dirección | `location.address` (cruzar) |
| Horario | `hours` |
| Web | `contact.website_current` |

### Paso 3: Navegar a opiniones
```
mcp__Claude_in_Chrome__navigate(url: "{facebook_page_url}/reviews")
```
```
mcp__Claude_in_Chrome__get_page_text()
```

Extraer 5-10 reviews recientes → `reviews.highlights[]` con source "facebook"
Identificar patrones de elogio → `reviews.common_praise`
Identificar quejas → `reviews.common_complaints`

---

## Google Business Playbook

Fuente más fiable para dirección, horarios, reviews y rating.

### Paso 1: Navegar

Si hay URL directa de Google Maps:
```
mcp__Claude_in_Chrome__navigate(url: "{google_maps_url}")
```

Si no, buscar:
```
mcp__Claude_in_Chrome__navigate(url: "https://www.google.com/maps/search/{nombre_negocio}+{ciudad}")
```

### Paso 2: Extraer ficha del negocio
```
mcp__Claude_in_Chrome__get_page_text()
```

**Extraer y mapear:**

| Dato | Campo |
|---|---|
| Nombre del negocio | Validar `identity.name` |
| Dirección completa | `location.address`, `location.city`, `location.postal_code` |
| Teléfono | `contact.phone` (fuente más fiable) |
| Web | `contact.website_current` |
| Horarios | `hours` (fuente más fiable) |
| Categoría | `social_media.google_business.category` |
| Puntuación | `social_media.google_business.rating` → `reviews.avg_rating` |
| Nº de reseñas | `social_media.google_business.review_count` |
| Atributos | `social_media.google_business.attributes` (WiFi, accesibilidad...) |
| Servicios listados | `services.categories` (si Google los lista) |

### Paso 3: Leer reseñas

Click en el enlace de reseñas o scroll hacia abajo para ver reseñas.
```
mcp__Claude_in_Chrome__get_page_text()
```

Extraer 5-10 reseñas → `reviews.highlights[]` con source "google"
Añadir a `reviews.common_praise` y `reviews.common_complaints`
Buscar **pain points operativos** mencionados en reviews negativas → `reviews.pain_points_detected`
(ej: "imposible contactar por teléfono", "tardaron 30 min en atenderme", "no aparecen online")

### Paso 4: Extraer coordenadas (de la URL)

La URL de Google Maps contiene las coordenadas. Extraer:
```
/@{lat},{lng},{zoom}z
```
Mapear a `location.coordinates`

---

## TikTok Playbook

Datos complementarios — no bloquea el proceso si falla.

### Paso 1: Navegar
```
mcp__Claude_in_Chrome__navigate(url: "https://tiktok.com/@{handle}")
```

### Paso 2: Extraer perfil
```
mcp__Claude_in_Chrome__get_page_text()
```

**Mapear:**
- Seguidores → `social_media.tiktok.followers`
- Likes totales → `social_media.tiktok.likes_total`
- Bio → complementar `brand.tone_of_voice`
- Descripciones de vídeos recientes → complementar `content.content_themes`

---

## Booking Platform Playbook

**Fuente más valiosa para servicios y precios exactos.** Fresha, Booksy, Treatwell tienen páginas públicas.

### Paso 1: Navegar
```
mcp__Claude_in_Chrome__navigate(url: "{booking_url}")
```

### Paso 2: Extraer menú de servicios
```
mcp__Claude_in_Chrome__get_page_text()
```

**Extraer la estructura completa de servicios:**

| Dato | Campo |
|---|---|
| Categorías de servicio | `services.categories[].name` |
| Nombre de cada servicio | `services.categories[].services[].name` |
| Descripción | `services.categories[].services[].description` |
| Precio (o rango) | `services.categories[].services[].price_min`, `price_max` |
| Duración | `services.categories[].services[].duration_minutes` |
| Servicios destacados | `services.specialties` |
| Nivel de precios general | `services.price_tier` (inferir del rango) |

Marcar `services.source` = "booking_platform"

### Paso 3: Extraer equipo (si visible)

Muchas plataformas de booking listan el equipo:
- Nombres de estilistas → `identity.team_members[].name`
- Especialidades → `identity.team_members[].specialties`
- Fotos de perfil (solo anotar que existen, no descargar)

---

## Web actual Playbook

Si el negocio tiene web existente, analizarla para detectar gaps y oportunidades.

### Opción A: WebFetch (preferido para webs estáticas)
```
WebFetch(url: "{website_url}")
```

### Opción B: Chrome (si necesita JS)
```
mcp__Claude_in_Chrome__navigate(url: "{website_url}")
mcp__Claude_in_Chrome__get_page_text()
```

**Analizar:**

| Aspecto | Qué buscar | Campo |
|---|---|---|
| Estructura | Nº de páginas, secciones | `digital_maturity.website_quality` |
| Mobile | ¿Responsive? ¿Mobile-first? | Notas en `digital_maturity.assessment` |
| Velocidad | ¿Carga rápido? ¿Imágenes optimizadas? | Notas en assessment |
| SEO | Meta tags, titles, schema markup | `digital_maturity.seo_presence` |
| Contenido | ¿Servicios listados? ¿Precios visibles? | Comparar con datos scrapeados |
| Booking | ¿Tiene sistema de reservas integrado? | `digital_maturity.has_booking_system` |
| Legal | ¿Tiene aviso legal, privacidad, cookies? | Notas en assessment |
| Plataforma | ¿Wix, WordPress, Squarespace, custom? | Notas en assessment |

---

## Protocolo legal durante scraping

**OBLIGATORIO en toda extracción:**

1. **Imágenes con rostros**: NO extraer, NO almacenar, NO referenciar URLs de fotos donde aparezcan clientes del salón con rostros identificables
2. **Imágenes permitidas**: Instalaciones, productos, texturas capilares (sin rostros), logos, decoración
3. **Texto de reviews**: Se puede extraer como texto pero anonimizar nombres de clientes si aparecen
4. **Datos de contacto**: Solo los que el negocio publica voluntariamente en sus perfiles públicos
5. **Contenido con copyright**: Anotar URLs de referencia pero no copiar textos extensos — parafrasear el tono y estilo

**Objetivo**: El perfil contiene DATOS ESTRUCTURADOS, no copias literales del contenido del negocio.

---

## Fallback Strategy

| Situación | Acción |
|---|---|
| Instagram pide login | Usar sesión autenticada del Chrome del usuario (confirmado disponible) |
| Instagram muestra CAPTCHA | Esperar, reintentar una vez. Si persiste, pedir al usuario que navegue manualmente y pegue la bio + info |
| Facebook restringe acceso | Usar `WebFetch` como alternativa. Si falla, pedir datos al usuario |
| Google Maps no encuentra el negocio | Buscar por nombre + ciudad. Si no aparece, marcar `has_google_business: false` |
| Booking platform requiere app | Buscar versión web. Si no existe, pedir al usuario que comparta menú de servicios |
| Web actual no carga | Intentar con WebFetch. Si falla, marcar `website_quality: "inexistente"` |
| TikTok bloquea | Ignorar — datos de TikTok son complementarios, no críticos |

**Regla de oro**: Nunca bloquear el proceso por una plataforma fallida. Documentar qué falta, rellenar lo posible, y pedir al usuario que complete manualmente lo que no se pudo extraer.

---

## Data Quality Checklist

Antes de pasar a Fase 3, verificar que el perfil tiene:

### Campos obligatorios (mínimo viable)
- [ ] `identity.name` — confirmado
- [ ] `identity.type` — confirmado
- [ ] `identity.segment` — detectado o confirmado
- [ ] `location.city` — confirmado
- [ ] `contact.phone` — de al menos una fuente
- [ ] `social_media.instagram` — datos del perfil extraídos
- [ ] `services.categories` — al menos una categoría con servicios (de cualquier fuente)
- [ ] `brand.visual_style` — inferido del contenido
- [ ] `brand.tone_of_voice` — inferido del contenido
- [ ] `hours` — de Google Business o proporcionado manualmente
- [ ] `digital_maturity.score` — calculado

### Campos deseables
- [ ] `reviews.highlights` — al menos 3 reviews positivas
- [ ] `services.price_tier` — inferido de los precios
- [ ] `brand.colors` — al menos primary detectado
- [ ] `content.posting_frequency` — estimado
- [ ] `goals.primary_goal` — del usuario

### Resolución de conflictos

Si datos contradictorios entre plataformas:
- **Teléfono**: Priorizar Google Business > Facebook > Instagram
- **Dirección**: Priorizar Google Business > Facebook > Instagram
- **Horarios**: Priorizar Google Business > Web actual > Facebook
- **Nombre**: Priorizar lo proporcionado por el usuario > Google Business > Instagram
- **Servicios/Precios**: Priorizar Booking Platform > Web actual > Instagram posts

Marcar discrepancias encontradas para que el usuario las resuelva.
