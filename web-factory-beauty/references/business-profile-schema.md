# Business Profile Schema

Modelo de datos canónico del negocio. Todas las fases leen y escriben sobre este JSON.
El perfil se construye incrementalmente: Fase 1 (Discovery) rellena `identity`, `contact`, `social_media.urls`; Fase 2 (Scraping) completa el resto.

## Table of Contents
- [Schema JSON](#schema-json)
- [Field Completion Tracking](#field-completion-tracking)
- [Digital Maturity Score](#digital-maturity-score)
- [Example Profile](#example-profile)

---

## Schema JSON

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "BeautyBusinessProfile",
  "version": "1.0.0",
  "type": "object",
  "required": ["meta", "identity", "contact", "location"],
  "properties": {

    "meta": {
      "type": "object",
      "properties": {
        "profile_id": { "type": "string", "description": "UUID generado al crear el perfil" },
        "created_at": { "type": "string", "format": "date-time" },
        "updated_at": { "type": "string", "format": "date-time" },
        "phase_completed": { "type": "integer", "minimum": 0, "maximum": 6 },
        "generated_sites": {
          "type": "array",
          "items": { "type": "string" },
          "description": "Hashes de combinaciones de design tokens usados previamente"
        }
      }
    },

    "identity": {
      "type": "object",
      "required": ["name", "type"],
      "properties": {
        "name": { "type": "string", "description": "Nombre comercial del negocio" },
        "legal_name": { "type": "string", "description": "Razón social (si difiere)" },
        "type": {
          "type": "string",
          "enum": ["peluqueria", "barberia", "salon_belleza", "spa", "nail_studio", "centro_estetica", "unisex", "otro"]
        },
        "subtype": { "type": "string", "description": "Especialización (ej: colorista, trenzas africanas, barbería clásica)" },
        "segment": {
          "type": "string",
          "enum": ["femenino", "masculino", "unisex"],
          "description": "Segmento de público objetivo principal"
        },
        "years_in_operation": { "type": "integer", "minimum": 0 },
        "owner": {
          "type": "object",
          "properties": {
            "name": { "type": "string" },
            "role": { "type": "string" }
          }
        },
        "team_size": { "type": "integer", "description": "Número de estilistas/empleados" },
        "team_members": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "name": { "type": "string" },
              "role": { "type": "string" },
              "specialties": { "type": "array", "items": { "type": "string" } },
              "bio": { "type": "string" }
            }
          }
        }
      }
    },

    "contact": {
      "type": "object",
      "properties": {
        "phone": { "type": "string" },
        "whatsapp": { "type": "string" },
        "email": { "type": "string", "format": "email" },
        "website_current": { "type": "string", "format": "uri", "description": "Web actual si existe" },
        "booking_url": { "type": "string", "format": "uri", "description": "URL de plataforma de reservas (Fresha, Booksy, Treatwell...)" },
        "booking_platform": {
          "type": "string",
          "enum": ["fresha", "booksy", "treatwell", "vagaro", "salonlife", "wilapp", "flowww", "otro", "ninguno"]
        }
      }
    },

    "location": {
      "type": "object",
      "required": ["city", "country"],
      "properties": {
        "address": { "type": "string" },
        "city": { "type": "string" },
        "neighborhood": { "type": "string", "description": "Barrio (clave para SEO local)" },
        "province": { "type": "string" },
        "postal_code": { "type": "string" },
        "country": { "type": "string", "default": "España" },
        "coordinates": {
          "type": "object",
          "properties": {
            "lat": { "type": "number" },
            "lng": { "type": "number" }
          }
        },
        "google_maps_url": { "type": "string", "format": "uri" },
        "multiple_locations": {
          "type": "array",
          "items": { "$ref": "#/properties/location" },
          "description": "Si tiene más de una sede"
        }
      }
    },

    "social_media": {
      "type": "object",
      "properties": {
        "instagram": {
          "type": "object",
          "properties": {
            "url": { "type": "string", "format": "uri" },
            "handle": { "type": "string" },
            "followers": { "type": "integer" },
            "following": { "type": "integer" },
            "posts_count": { "type": "integer" },
            "bio": { "type": "string" },
            "bio_link": { "type": "string", "format": "uri" },
            "avg_likes": { "type": "number" },
            "avg_comments": { "type": "number" },
            "engagement_rate": { "type": "number", "description": "Porcentaje de engagement" },
            "is_business_account": { "type": "boolean" },
            "category": { "type": "string" }
          }
        },
        "facebook": {
          "type": "object",
          "properties": {
            "url": { "type": "string", "format": "uri" },
            "page_name": { "type": "string" },
            "rating": { "type": "number", "minimum": 0, "maximum": 5 },
            "review_count": { "type": "integer" },
            "category": { "type": "string" },
            "likes": { "type": "integer" },
            "about": { "type": "string" }
          }
        },
        "google_business": {
          "type": "object",
          "properties": {
            "url": { "type": "string", "format": "uri" },
            "place_id": { "type": "string" },
            "rating": { "type": "number", "minimum": 0, "maximum": 5 },
            "review_count": { "type": "integer" },
            "category": { "type": "string" },
            "attributes": {
              "type": "array",
              "items": { "type": "string" },
              "description": "WiFi, accesibilidad, parking, etc."
            }
          }
        },
        "tiktok": {
          "type": "object",
          "properties": {
            "url": { "type": "string", "format": "uri" },
            "handle": { "type": "string" },
            "followers": { "type": "integer" },
            "likes_total": { "type": "integer" }
          }
        },
        "other": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "platform": { "type": "string" },
              "url": { "type": "string", "format": "uri" }
            }
          }
        }
      }
    },

    "services": {
      "type": "object",
      "properties": {
        "categories": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "name": { "type": "string", "description": "Ej: Coloración, Corte, Tratamientos, Extensiones" },
              "services": {
                "type": "array",
                "items": {
                  "type": "object",
                  "properties": {
                    "name": { "type": "string" },
                    "description": { "type": "string" },
                    "price_min": { "type": "number" },
                    "price_max": { "type": "number" },
                    "duration_minutes": { "type": "integer" },
                    "is_specialty": { "type": "boolean" }
                  }
                }
              }
            }
          }
        },
        "specialties": {
          "type": "array",
          "items": { "type": "string" },
          "description": "Servicios estrella o diferenciadores"
        },
        "price_tier": {
          "type": "string",
          "enum": ["economico", "medio", "premium", "lujo"],
          "description": "Posicionamiento de precios general"
        },
        "source": {
          "type": "string",
          "enum": ["booking_platform", "instagram_bio", "instagram_posts", "facebook", "google_business", "website", "manual"],
          "description": "De dónde se extrajo la info de servicios"
        }
      }
    },

    "brand": {
      "type": "object",
      "properties": {
        "colors": {
          "type": "object",
          "properties": {
            "primary": { "type": "string", "description": "Hex color" },
            "secondary": { "type": "string" },
            "accent": { "type": "string" },
            "detected_from": {
              "type": "string",
              "enum": ["logo", "instagram_feed", "website", "manual"],
              "description": "Fuente de detección de colores"
            }
          }
        },
        "logo_exists": { "type": "boolean" },
        "logo_url": { "type": "string", "format": "uri" },
        "visual_style": {
          "type": "string",
          "enum": ["moderno", "clasico", "edgy", "minimalista", "glamuroso", "natural", "industrial", "vintage", "boho"],
          "description": "Estilo visual dominante detectado en su contenido"
        },
        "tone_of_voice": {
          "type": "string",
          "enum": ["profesional", "cercano", "divertido", "lujoso", "casual", "tecnico", "inspiracional"],
          "description": "Tono de comunicación detectado en posts y bio"
        },
        "aesthetic_keywords": {
          "type": "array",
          "items": { "type": "string" },
          "description": "Palabras clave que definen su estética (ej: organic, bold, clean, warm)"
        },
        "segment_palette": {
          "type": "string",
          "enum": ["femenino", "masculino", "unisex"],
          "description": "Paleta por segmento: femenino (rosas, oros champagne, verdes suaves), masculino (negro, gris, rojo profundo, oro), unisex (neutros, madera, vibrantes selectos)"
        }
      }
    },

    "content": {
      "type": "object",
      "properties": {
        "posts_analyzed": { "type": "integer", "description": "Número de posts analizados" },
        "posting_frequency": {
          "type": "string",
          "description": "Ej: 3/semana, 1/día, irregular"
        },
        "top_hashtags": {
          "type": "array",
          "items": { "type": "string" },
          "maxItems": 20
        },
        "content_themes": {
          "type": "array",
          "items": { "type": "string" },
          "description": "Temas recurrentes: transformaciones, equipo, productos, tips, humor, behind-the-scenes"
        },
        "sample_captions": {
          "type": "array",
          "items": { "type": "string" },
          "maxItems": 5,
          "description": "Captions representativos para analizar tono"
        },
        "content_quality": {
          "type": "string",
          "enum": ["amateur", "semi_profesional", "profesional"],
          "description": "Calidad visual del contenido publicado"
        },
        "primary_content_type": {
          "type": "string",
          "enum": ["fotos_trabajo", "reels_transformacion", "educativo", "lifestyle", "mixto"]
        }
      }
    },

    "reviews": {
      "type": "object",
      "properties": {
        "avg_rating": { "type": "number", "minimum": 0, "maximum": 5 },
        "total_count": { "type": "integer" },
        "sources": {
          "type": "array",
          "items": {
            "type": "string",
            "enum": ["google", "facebook", "yelp", "treatwell", "booksy", "fresha"]
          }
        },
        "highlights": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "text": { "type": "string" },
              "source": { "type": "string" },
              "rating": { "type": "number" },
              "date": { "type": "string" }
            }
          },
          "maxItems": 10,
          "description": "Reviews positivas destacables para usar como testimonios"
        },
        "common_praise": {
          "type": "array",
          "items": { "type": "string" },
          "description": "Temas recurrentes en elogios (ej: trato, profesionalidad, ambiente)"
        },
        "common_complaints": {
          "type": "array",
          "items": { "type": "string" },
          "description": "Quejas recurrentes (ej: esperas, precio, dificultad para reservar)"
        },
        "pain_points_detected": {
          "type": "array",
          "items": { "type": "string" },
          "description": "Puntos de dolor operativos detectados en reviews negativas"
        }
      }
    },

    "hours": {
      "type": "object",
      "properties": {
        "mon": { "type": "string" },
        "tue": { "type": "string" },
        "wed": { "type": "string" },
        "thu": { "type": "string" },
        "fri": { "type": "string" },
        "sat": { "type": "string" },
        "sun": { "type": "string" },
        "notes": { "type": "string", "description": "Notas especiales (ej: 'con cita previa', 'cerrado agosto')" }
      }
    },

    "competitors": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "name": { "type": "string" },
          "url": { "type": "string", "format": "uri" },
          "instagram": { "type": "string" },
          "google_rating": { "type": "number" },
          "strengths": { "type": "array", "items": { "type": "string" } },
          "weaknesses": { "type": "array", "items": { "type": "string" } }
        }
      },
      "maxItems": 5
    },

    "digital_maturity": {
      "type": "object",
      "properties": {
        "score": {
          "type": "integer",
          "minimum": 0,
          "maximum": 10,
          "description": "Puntuación calculada de madurez digital"
        },
        "has_website": { "type": "boolean" },
        "website_quality": {
          "type": "string",
          "enum": ["inexistente", "basica_gratis", "plantilla_generica", "profesional", "premium"]
        },
        "has_booking_system": { "type": "boolean" },
        "social_active": { "type": "boolean", "description": "Publica al menos 2x/semana en alguna plataforma" },
        "seo_presence": { "type": "boolean", "description": "Aparece en Google Maps / Local Pack" },
        "has_google_business": { "type": "boolean" },
        "manages_reviews": { "type": "boolean", "description": "Responde activamente a reviews" },
        "uses_whatsapp_business": { "type": "boolean" },
        "assessment": { "type": "string", "description": "Resumen textual de la madurez digital" },
        "breakdown": {
          "type": "object",
          "description": "Desglose del cálculo del score",
          "properties": {
            "website": { "type": "integer", "description": "+2 si tiene web" },
            "booking": { "type": "integer", "description": "+2 si tiene booking activo" },
            "social_platforms": { "type": "integer", "description": "+1 por plataforma activa (max 3)" },
            "posting_frequency": { "type": "integer", "description": "+1 si publica >2x/semana" },
            "rating": { "type": "integer", "description": "+1 si rating >4.0" },
            "review_volume": { "type": "integer", "description": "+1 si >50 reviews" }
          }
        }
      }
    },

    "goals": {
      "type": "object",
      "properties": {
        "primary_goal": {
          "type": "string",
          "description": "Objetivo principal del cliente para la web"
        },
        "secondary_goals": {
          "type": "array",
          "items": { "type": "string" }
        },
        "target_personas": {
          "type": "array",
          "items": {
            "type": "string",
            "enum": ["veteranos_inmutables", "adictos_moda", "jovenes_18_25", "profesionales", "sin_tiempo"]
          },
          "description": "Personas objetivo según modelo de 5 arquetipos"
        },
        "languages": {
          "type": "array",
          "items": { "type": "string" },
          "default": ["es"],
          "description": "Idiomas del sitio web"
        },
        "wants_online_booking": { "type": "boolean" },
        "wants_ecommerce": { "type": "boolean", "description": "Venta de productos online (bonos, tarjetas regalo, cosmética)" },
        "pain_points": {
          "type": "array",
          "items": { "type": "string" },
          "description": "Dolores operativos expresados por el cliente"
        }
      }
    },

    "recommended_tier": {
      "type": "object",
      "properties": {
        "tier": { "type": "integer", "enum": [1, 2, 3] },
        "name": { "type": "string", "enum": ["Cimientos Digitales", "Crecimiento y Retención", "Ecosistema Operativo Autónomo"] },
        "confidence": { "type": "number", "minimum": 0, "maximum": 1 },
        "justification": { "type": "string" },
        "monthly_price_range": { "type": "string" },
        "setup_fee": { "type": "string" },
        "user_override": { "type": "boolean", "description": "True si el usuario cambió la recomendación" }
      }
    },

    "design_tokens": {
      "type": "object",
      "description": "Tokens de diseño seleccionados para la web (Fase 6)",
      "properties": {
        "layout_archetype": { "type": "string" },
        "hero_pattern": { "type": "string" },
        "nav_style": { "type": "string" },
        "gallery_treatment": { "type": "string" },
        "color_derivation": { "type": "string" },
        "typography_pairing": { "type": "string" },
        "texture_effects": { "type": "array", "items": { "type": "string" } },
        "section_transitions": { "type": "string" },
        "animation_personality": { "type": "string" },
        "social_proof_layout": { "type": "string" },
        "combination_hash": { "type": "string", "description": "Hash para collision detection" }
      }
    }
  }
}
```

---

## Field Completion Tracking

| Campo | Fase 1 (Discovery) | Fase 2 (Scraping) | Requerido |
|-------|:---:|:---:|:---:|
| `meta` | profile_id, created_at | updated_at, phase_completed | Si |
| `identity.name` | X | Valida | Si |
| `identity.type` | X | | Si |
| `identity.segment` | X o inferido | Confirmado | Si |
| `identity.team_members` | | X (si disponible) | No |
| `contact.phone` | Si conocido | X (de Google/FB) | Si |
| `contact.email` | Si conocido | X | No |
| `contact.booking_url` | X (si proporcionado) | X | No |
| `location` | X (ciudad mínimo) | X (dirección completa de Google) | Si (ciudad) |
| `social_media.*.url` | X (proporcionado por usuario) | | Si (al menos 1) |
| `social_media.*.datos` | | X (scraped) | No |
| `services` | | X (de booking/IG/Google) | Si |
| `brand` | | X (inferido del contenido) | Si (visual_style, tone) |
| `content` | | X | No |
| `reviews` | | X (de Google/FB) | No |
| `hours` | | X (de Google) | Si |
| `digital_maturity` | | X (calculado) | Si |
| `goals` | X | | Si (primary_goal) |
| `recommended_tier` | | | Fase 3 |
| `design_tokens` | | | Fase 6 |

---

## Digital Maturity Score

Cálculo del score (0-10):

```
score = 0
+ 2 si has_website == true
+ 2 si has_booking_system == true
+ 1 por cada plataforma social activa (Instagram, Facebook, TikTok) — max 3
+ 1 si posting_frequency >= 2/semana en cualquier plataforma
+ 1 si avg_rating > 4.0 (en cualquier plataforma con reviews)
+ 1 si total_review_count > 50 (sumando todas las plataformas)
```

**Interpretación:**
- **0-3 (Bajo)**: Presencia digital mínima o inexistente → Tier 1 probable
- **4-6 (Medio)**: Tiene redes activas pero sin sistema de conversión → Tier 2 probable
- **7-10 (Alto)**: Ecosistema digital activo, necesita automatización → Tier 3 probable

---

## Example Profile

```json
{
  "meta": {
    "profile_id": "bf-2026-0001",
    "created_at": "2026-03-20T10:00:00Z",
    "updated_at": "2026-03-20T11:30:00Z",
    "phase_completed": 3,
    "generated_sites": []
  },
  "identity": {
    "name": "Studio Hair Madrid",
    "type": "peluqueria",
    "subtype": "colorista especializado",
    "segment": "femenino",
    "years_in_operation": 8,
    "owner": { "name": "María López", "role": "Directora y estilista principal" },
    "team_size": 4,
    "team_members": [
      { "name": "María López", "role": "Directora", "specialties": ["balayage", "color correction"], "bio": "" },
      { "name": "Ana García", "role": "Estilista senior", "specialties": ["corte", "keratina"], "bio": "" }
    ]
  },
  "contact": {
    "phone": "+34 612 345 678",
    "whatsapp": "+34 612 345 678",
    "email": "info@studiohairmadrid.es",
    "website_current": null,
    "booking_url": "https://www.fresha.com/es/studio-hair-madrid",
    "booking_platform": "fresha"
  },
  "location": {
    "address": "Calle de Fuencarral, 42",
    "city": "Madrid",
    "neighborhood": "Malasaña",
    "province": "Madrid",
    "postal_code": "28004",
    "country": "España",
    "coordinates": { "lat": 40.4255, "lng": -3.7025 },
    "google_maps_url": "https://maps.google.com/?cid=123456789"
  },
  "social_media": {
    "instagram": {
      "url": "https://instagram.com/studiohairmadrid",
      "handle": "@studiohairmadrid",
      "followers": 8500,
      "posts_count": 620,
      "bio": "Especialistas en color | Balayage & Mechas | Cita previa | Malasaña, Madrid",
      "bio_link": "https://linktr.ee/studiohairmadrid",
      "avg_likes": 180,
      "avg_comments": 12,
      "engagement_rate": 2.26,
      "is_business_account": true,
      "category": "Salón de belleza"
    },
    "google_business": {
      "rating": 4.6,
      "review_count": 127,
      "category": "Peluquería"
    }
  },
  "services": {
    "categories": [
      {
        "name": "Coloración",
        "services": [
          { "name": "Balayage", "price_min": 65, "price_max": 120, "duration_minutes": 180, "is_specialty": true },
          { "name": "Tinte raíz", "price_min": 35, "price_max": 45, "duration_minutes": 60, "is_specialty": false },
          { "name": "Mechas", "price_min": 55, "price_max": 90, "duration_minutes": 120, "is_specialty": false }
        ]
      },
      {
        "name": "Corte",
        "services": [
          { "name": "Corte señora", "price_min": 25, "price_max": 35, "duration_minutes": 45, "is_specialty": false }
        ]
      }
    ],
    "specialties": ["balayage", "color correction", "rubios nórdicos"],
    "price_tier": "medio",
    "source": "booking_platform"
  },
  "brand": {
    "colors": { "primary": "#C9A87C", "secondary": "#2C2C2C", "accent": "#E8D5B7", "detected_from": "instagram_feed" },
    "logo_exists": true,
    "visual_style": "moderno",
    "tone_of_voice": "cercano",
    "aesthetic_keywords": ["warm", "luminoso", "natural", "profesional"],
    "segment_palette": "femenino"
  },
  "content": {
    "posts_analyzed": 20,
    "posting_frequency": "4/semana",
    "top_hashtags": ["#balayage", "#peluqueriamadrid", "#coloristamadrid", "#malasaña"],
    "content_themes": ["transformaciones", "antes/después", "equipo", "productos"],
    "content_quality": "semi_profesional",
    "primary_content_type": "fotos_trabajo"
  },
  "reviews": {
    "avg_rating": 4.6,
    "total_count": 127,
    "sources": ["google"],
    "highlights": [
      { "text": "María es una artista del color. Mi mejor balayage en años.", "source": "google", "rating": 5, "date": "2026-02" },
      { "text": "Ambiente increíble, trato muy cercano. Volveré seguro.", "source": "google", "rating": 5, "date": "2026-01" }
    ],
    "common_praise": ["calidad del color", "trato cercano", "ambiente acogedor"],
    "common_complaints": ["a veces difícil reservar", "precio elevado para algunos servicios"],
    "pain_points_detected": ["dificultad para reservar por teléfono", "tiempos de espera"]
  },
  "hours": {
    "mon": "Cerrado",
    "tue": "10:00-20:00",
    "wed": "10:00-20:00",
    "thu": "10:00-20:00",
    "fri": "10:00-20:00",
    "sat": "09:00-15:00",
    "sun": "Cerrado"
  },
  "digital_maturity": {
    "score": 6,
    "has_website": false,
    "website_quality": "inexistente",
    "has_booking_system": true,
    "social_active": true,
    "seo_presence": true,
    "has_google_business": true,
    "manages_reviews": false,
    "uses_whatsapp_business": true,
    "assessment": "Presencia social sólida con booking activo pero sin web propia. Pierde conversiones nocturnas y tráfico SEO. Candidato ideal para Tier 2.",
    "breakdown": {
      "website": 0,
      "booking": 2,
      "social_platforms": 1,
      "posting_frequency": 1,
      "rating": 1,
      "review_volume": 1
    }
  },
  "goals": {
    "primary_goal": "Tener web profesional que capture reservas 24/7",
    "secondary_goals": ["Mejorar posicionamiento en Google", "Reducir llamadas telefónicas"],
    "target_personas": ["adictos_moda", "profesionales", "sin_tiempo"],
    "languages": ["es"],
    "wants_online_booking": true,
    "wants_ecommerce": false,
    "pain_points": ["Pierdo clientes por no tener web", "Paso horas respondiendo DMs con precios"]
  }
}
```
