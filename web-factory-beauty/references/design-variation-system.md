# Design Variation System

Motor de unicidad visual. Garantiza que cada web generada sea visualmente distinta a las anteriores mediante un sistema de tokens de diseño combinatorios derivados de la identidad de marca del negocio.

## Table of Contents
- [Filosofía](#filosofía)
- [Categorías de tokens](#categorías-de-tokens)
- [Derivación desde brand identity](#derivación-desde-brand-identity)
- [Paletas por segmento](#paletas-por-segmento)
- [Tendencias de diseño 2026](#tendencias-de-diseño-2026)
- [Matriz de compatibilidad](#matriz-de-compatibilidad)
- [Collision detection](#collision-detection)
- [Algoritmo de selección](#algoritmo-de-selección)

---

## Filosofía

El problema: si usas la misma plantilla para 50 salones, todos se ven iguales. Eso destruye la percepción de servicio premium y devalúa la marca de cada cliente.

La solución: un sistema de **10 categorías de tokens de diseño** con múltiples opciones cada una, que combinados generan **+5 millones de combinaciones únicas**. Los tokens se seleccionan automáticamente basándose en la identidad de marca del negocio (visual_style, tone_of_voice, segment) con un componente aleatorio controlado para garantizar unicidad.

Cada token define un aspecto visual concreto y mapeable a código (CSS/componentes). No son conceptos abstractos — son instrucciones ejecutables.

---

## Categorías de tokens

### 1. Layout Archetype (8 opciones)

Define la estructura general de la página y el flujo de lectura.

| Token | Descripción | Ideal para |
|---|---|---|
| `editorial-scroll` | Secciones full-width narrativas, storytelling vertical, grandes tipografías | Salones premium/lujosos |
| `card-mosaic` | Grid de cards con info compacta, Bento Grid 2.0 style | Salones con muchos servicios |
| `split-hero` | Pantalla dividida (imagen + texto), asimetría controlada | Barberías, estética moderna |
| `full-bleed-gallery` | Imágenes a sangre completa como protagonistas | Coloristas, portafolios visuales |
| `minimal-centered` | Contenido centrado, maximalismo tipográfico, mucho whitespace | Spas, centros wellness |
| `asymmetric-grid` | Layouts asimétricos con tensión visual, overlap de elementos | Salones edgy/creativos |
| `parallax-sections` | Secciones con profundidad y movimiento al scroll | Salones modernos con identidad fuerte |
| `stacked-panels` | Paneles apilados con transiciones claras, modular | Unisex, multi-servicio |

### 2. Hero Pattern (6 opciones)

Primera impresión visual del sitio.

| Token | Descripción | Requisitos |
|---|---|---|
| `video-background` | Vídeo en loop como fondo del hero | Necesita archivo de vídeo (o placeholder) |
| `image-carousel` | Slider de imágenes con transiciones suaves | Mín. 3 imágenes de calidad |
| `split-image-text` | Mitad imagen, mitad texto con CTA potente | Funciona siempre |
| `gradient-overlay` | Imagen con gradiente superpuesto + texto | Funciona siempre |
| `text-only-bold` | Solo tipografía, sin imagen, maximalismo tipográfico | Para marcas con tipografía fuerte |
| `interactive-before-after` | Slider de antes/después interactivo | Para coloristas, tratamientos |

### 3. Navigation Style (5 opciones)

| Token | Descripción |
|---|---|
| `sticky-minimal` | Barra fija superior, logo + links + CTA, se compacta al scroll |
| `hamburger-fullscreen` | Menú hamburguesa que abre overlay fullscreen |
| `sidebar-fixed` | Navegación lateral fija (solo desktop, hamburger en mobile) |
| `top-bar-transparent` | Barra transparente sobre el hero, se vuelve sólida al scroll |
| `bottom-nav-mobile-first` | Nav inferior en mobile (estilo app), top bar en desktop |

### 4. Gallery Treatment (6 opciones)

Cómo se presenta el portafolio de trabajos.

| Token | Descripción |
|---|---|
| `masonry-grid` | Grid tipo Pinterest, alturas variables, aprovecha espacio |
| `horizontal-scroll` | Scroll horizontal con snap, inmersivo en mobile |
| `lightbox-tiles` | Grid uniforme con lightbox al click |
| `before-after-slider` | Comparación antes/después con slider interactivo |
| `instagram-feed-embed` | Feed de Instagram embebido directamente |
| `curated-carousel` | Carrusel editorial con captions descriptivos |

### 5. Color Derivation Method (4 opciones)

Cómo se genera la paleta de colores del sitio.

| Token | Descripción |
|---|---|
| `brand-direct` | Usar los colores exactos detectados del negocio |
| `brand-analogous` | Shift de hue ±15° sobre los colores de marca, armonía suave |
| `brand-complementary` | Color de marca + su complementario + neutros |
| `mood-board-derived` | Extraer paleta del estilo visual del feed de Instagram |

### 6. Typography Pairing (10 opciones)

Combinaciones curadas para el sector belleza. Formato: Display (headings) + Body (texto).

| Token | Display | Body | Carácter |
|---|---|---|---|
| `playfair-source` | Playfair Display | Source Sans Pro | Elegante clásico |
| `cormorant-montserrat` | Cormorant Garamond | Montserrat | Lujo sofisticado |
| `dm-serif-inter` | DM Serif Display | Inter | Moderno editorial |
| `fraunces-outfit` | Fraunces | Outfit | Orgánico contemporáneo |
| `clash-display-satoshi` | Clash Display | Satoshi | Edgy geométrico |
| `instrument-serif-geist` | Instrument Serif | Geist Sans | Minimalista premium |
| `bebas-work-sans` | Bebas Neue | Work Sans | Industrial/barbería |
| `abril-lato` | Abril Fatface | Lato | Glamuroso accesible |
| `space-grotesk-cabinet` | Space Grotesk | Cabinet Grotesk | Tech-forward |
| `lora-nunito` | Lora | Nunito Sans | Cercano profesional |

### 7. Texture/Effect (8 opciones, seleccionar 0-2)

Efectos visuales que añaden profundidad y personalidad.

| Token | Descripción |
|---|---|
| `grain-overlay` | Textura de grano sutil sobre fondos (film-like) |
| `glassmorphism-cards` | Cards con efecto cristal (blur + transparencia) |
| `soft-shadows` | Sombras suaves y difusas, profundidad sutil |
| `line-art-borders` | Bordes y separadores con ilustración lineal |
| `gradient-blobs` | Formas orgánicas con gradientes suaves como fondo |
| `noise-texture` | Ruido digital sutil como textura de fondo |
| `paper-texture` | Textura de papel/artesanal, sensación táctil |
| `none` | Sin efectos — limpio y directo |

### 8. Section Transition Style (5 opciones)

Cómo se separan las secciones de la página.

| Token | Descripción |
|---|---|
| `sharp-cuts` | Cambio abrupto de color/fondo entre secciones |
| `diagonal-dividers` | Líneas diagonales como separadores |
| `wave-dividers` | Curvas SVG onduladas entre secciones |
| `overlap-sections` | Secciones que se superponen ligeramente |
| `fade-spacing` | Amplio espaciado con fade suave (whitespace) |

### 9. Animation Personality (4 opciones)

Nivel y estilo de animación del sitio. SIEMPRE respetar `prefers-reduced-motion`.

| Token | Descripción | INP impact |
|---|---|---|
| `none-static` | Sin animaciones, todo estático | Nulo |
| `subtle-fade` | Fade-in suave al entrar en viewport | Bajo |
| `scroll-reveal` | Elementos aparecen al scroll con stagger | Medio |
| `playful-bounce` | Animaciones con personalidad, micro-interactions | Medio-Alto |

### 10. Social Proof Layout (4 opciones)

Cómo se presentan testimonios y validación social.

| Token | Descripción |
|---|---|
| `testimonial-carousel` | Carrusel de testimonios con foto de perfil (avatar, no rostro de cliente) |
| `review-grid` | Grid de cards con reviews y estrellas |
| `google-rating-badge` | Badge prominente con rating de Google + reviews selectas |
| `instagram-wall` | Muro de posts de Instagram como prueba social |

---

## Derivación desde brand identity

Los tokens NO se eligen al azar. Se derivan del perfil de marca del negocio:

### Mapa de derivación

| `brand.visual_style` | Layout preferido | Hero preferido | Typography | Animation |
|---|---|---|---|---|
| `moderno` | split-hero, stacked-panels | split-image-text | dm-serif-inter, clash-display-satoshi | subtle-fade |
| `clasico` | editorial-scroll | image-carousel | playfair-source, cormorant-montserrat | none-static |
| `edgy` | asymmetric-grid | text-only-bold | clash-display-satoshi, space-grotesk-cabinet | playful-bounce |
| `minimalista` | minimal-centered | gradient-overlay | instrument-serif-geist, dm-serif-inter | subtle-fade |
| `glamuroso` | editorial-scroll, full-bleed-gallery | video-background | cormorant-montserrat, abril-lato | scroll-reveal |
| `natural` | minimal-centered, stacked-panels | split-image-text | fraunces-outfit, lora-nunito | subtle-fade |
| `industrial` | split-hero, asymmetric-grid | text-only-bold | bebas-work-sans, space-grotesk-cabinet | none-static |
| `vintage` | editorial-scroll | image-carousel | playfair-source, abril-lato | none-static |
| `boho` | full-bleed-gallery | image-carousel | fraunces-outfit, lora-nunito | scroll-reveal |

| `brand.tone_of_voice` | Texture preferida | Social proof | Transitions |
|---|---|---|---|
| `profesional` | soft-shadows, none | google-rating-badge | sharp-cuts |
| `cercano` | soft-shadows | testimonial-carousel | fade-spacing |
| `divertido` | gradient-blobs | instagram-wall | wave-dividers |
| `lujoso` | glassmorphism-cards, grain-overlay | testimonial-carousel | overlap-sections |
| `casual` | none | instagram-wall | fade-spacing |
| `tecnico` | none | google-rating-badge | sharp-cuts |
| `inspiracional` | gradient-blobs, grain-overlay | review-grid | wave-dividers |

---

## Paletas por segmento

Según la investigación del sector, cada segmento tiene paletas recomendadas:

### Femenino
- Rosas suaves (#F5C6D0, #E8A0B4)
- Oros champagne (#C9A87C, #D4B896)
- Verdes suaves (#A8C5A8, #B5D5B5)
- Fondos: blancos cálidos (#FEFCF6), beige (#F5F0EB)
- Texto: marrón oscuro (#3D2B1F) sobre fondos claros

### Masculino
- Negro (#1A1A1A, #0D0D0D)
- Gris (#4A4A4A, #6B6B6B)
- Rojo profundo (#8B2500, #A03020)
- Oro (#C8A951, #B8963E)
- Fondos: oscuros (#1A1A1A, #2C2C2C)
- Texto: blanco (#FAFAFA) sobre fondos oscuros

### Unisex
- Tonos neutros (#E8E0D8, #C4B8AC)
- Madera (#8B6F47, #A0845C)
- Colores vibrantes selectos (1-2 como acento)
- Fondos: blancos neutros (#FAFAF8) o grises claros (#F0EFED)
- Texto: gris oscuro (#333333)

**IMPORTANTE**: Siempre verificar contraste WCAG mínimo 4.5:1 después de derivar la paleta.

---

## Tendencias de diseño 2026

Incorporar estas tendencias según el perfil del negocio:

### Maximalismo Táctil
- Elementos UI "inflables" y "squishies" con respuesta háptica visual
- Profundidad 3D con texturas
- Ideal para: salones edgy, jóvenes (18-25), segmento femenino creativo
- Token mapping: `playful-bounce` + `gradient-blobs` o `glassmorphism-cards`

### Bento Grids 2.0
- Cards modulares rectangulares con esquinas redondeadas
- Perfecto para mostrar múltiples categorías de servicios
- Ideal para: salones con +15 servicios, unisex, multi-categoría
- Token mapping: `card-mosaic` layout

### Scrollytelling
- Elementos que se transforman al scroll (color, posición, escala)
- Convertir el scroll en narrativa activa
- Ideal para: mostrar procedimientos paso a paso (coloración, extensiones)
- Token mapping: `editorial-scroll` + `scroll-reveal`

### Variable Typography
- Fuentes variables que cambian de peso/ancho dinámicamente
- Reduce HTTP requests (un archivo sirve todo el rango tipográfico)
- Token mapping: Especificar fuentes variables cuando estén disponibles

### Naturaleza Destilada
- Paleta Cloud Dancer (Pantone 11-4201)
- Estética limpia, orgánica, esencialista
- Ideal para: spas, centros wellness, líneas naturales/eco
- Token mapping: `minimal-centered` + `fade-spacing` + `fraunces-outfit`

---

## Matriz de compatibilidad

Algunas combinaciones de tokens entran en conflicto visual. Evitar:

| Token A | Token B (incompatible) | Razón |
|---|---|---|
| `parallax-sections` | `playful-bounce` | Demasiado movimiento simultáneo, INP alto |
| `minimal-centered` | `gradient-blobs` + `grain-overlay` | Contradice la limpieza minimalista |
| `text-only-bold` hero | `none-static` animation | Hero de solo texto necesita algo de animación para no parecer roto |
| `editorial-scroll` | `bottom-nav-mobile-first` | Nav inferior compite con el scroll narrativo |
| `video-background` hero | `playful-bounce` | Rendimiento comprometido (vídeo + animaciones JS) |
| `horizontal-scroll` gallery | `masonry-grid` gallery | Son mutuamente exclusivos (mismo espacio) |
| `glassmorphism-cards` | `paper-texture` | Estilos visuales opuestos (digital vs artesanal) |
| `bebas-work-sans` typo | `gradient-blobs` texture | Tipografía industrial + blobs orgánicos = disonancia |

---

## Collision detection

### Registro de combinaciones

Almacenar en `.registry/generated-hashes.json` (relativo a la raíz de la skill):

```json
{
  "version": "1.0",
  "entries": [
    {
      "hash": "a1b2c3d4e5",
      "business_name": "Studio Hair Madrid",
      "date": "2026-03-20",
      "tokens": {
        "layout": "split-hero",
        "hero": "split-image-text",
        "nav": "sticky-minimal",
        "gallery": "masonry-grid",
        "color": "brand-direct",
        "typography": "dm-serif-inter",
        "textures": ["soft-shadows"],
        "transitions": "fade-spacing",
        "animation": "subtle-fade",
        "social_proof": "google-rating-badge"
      }
    }
  ]
}
```

### Hash function

```python
import hashlib
import json

def compute_combination_hash(tokens: dict) -> str:
    """Genera hash de la combinación de tokens (excluye color_derivation porque varía con la marca)."""
    hashable = {k: v for k, v in tokens.items() if k not in ['color_derivation', 'combination_hash']}
    canonical = json.dumps(hashable, sort_keys=True)
    return hashlib.sha256(canonical.encode()).hexdigest()[:10]
```

Si el hash ya existe en el registro, **re-roll** los tokens que no están derivados de la marca (layout, hero, nav, gallery, textures, transitions, animation, social_proof). Los tokens derivados de brand (color, typography) se mantienen.

---

## Algoritmo de selección

```python
def select_design_tokens(profile, registry):
    # 1. Derivar tokens principales de brand identity
    style = profile.brand.visual_style
    tone = profile.brand.tone_of_voice
    segment = profile.brand.segment_palette

    # 2. Seleccionar tokens preferidos según mapas de derivación
    layout_candidates = DERIVATION_MAP[style]['layout']  # Lista de 2-3 opciones
    hero_candidates = DERIVATION_MAP[style]['hero']
    typo_candidates = DERIVATION_MAP[style]['typography']
    # ... etc para cada categoría

    # 3. Seleccionar con peso aleatorio (seed = profile_id para reproducibilidad)
    rng = Random(seed=hash(profile.meta.profile_id))
    tokens = {
        'layout': rng.choice(layout_candidates),
        'hero': rng.choice(hero_candidates),
        'nav': rng.choice(NAV_OPTIONS),  # Menos dependiente del estilo
        'gallery': rng.choice(GALLERY_OPTIONS),
        'color_derivation': select_color_method(profile),
        'typography': rng.choice(typo_candidates),
        'textures': select_textures(tone, rng),
        'transitions': DERIVATION_MAP[tone]['transitions'],
        'animation': DERIVATION_MAP[style]['animation'],
        'social_proof': DERIVATION_MAP[tone]['social_proof'],
    }

    # 4. Validar compatibilidad
    tokens = resolve_incompatibilities(tokens)

    # 5. Collision check
    token_hash = compute_combination_hash(tokens)
    while token_hash in registry:
        tokens = re_roll_non_brand_tokens(tokens, rng)
        token_hash = compute_combination_hash(tokens)

    tokens['combination_hash'] = token_hash
    return tokens
```
