# Discovery Questionnaire

Guión de entrevista estructurada para la Fase 1. El objetivo es recopilar la información mínima necesaria para iniciar el scraping y construir el perfil inicial del negocio.

## Table of Contents
- [Protocolo de entrevista](#protocolo-de-entrevista)
- [Preguntas por bloque](#preguntas-por-bloque)
- [Modo rápido (Bulk Input)](#modo-rápido)
- [Checklist de URLs](#checklist-de-urls)
- [Output esperado](#output-esperado)

---

## Protocolo de entrevista

**Reglas:**
1. Pregunta en bloques de 2-3 preguntas, no todas de golpe
2. Usa lenguaje conversacional, sin jerga técnica
3. Si el usuario proporciona una URL de Instagram desde el inicio, extrae lo que puedas de ahí antes de preguntar
4. Ofrece siempre el **modo rápido** si el usuario ya tiene toda la info preparada
5. No preguntes lo que puedes inferir del scraping posterior — céntrate en lo que SOLO el usuario puede darte (URLs, objetivos, preferencias)

**Tono:** Cercano, profesional, orientado a resultados. Estás ayudando a un compañero a preparar un caso de prospección, no interrogando a un cliente.

---

## Preguntas por bloque

### Bloque 1: Identificación del negocio

> Vamos a crear el perfil del negocio. Empecemos por lo básico:
>
> 1. **¿Cómo se llama el negocio?**
> 2. **¿Qué tipo de negocio es?** (peluquería, barbería, salón de belleza, spa, centro de estética, nail studio, unisex...)
> 3. **¿Dónde está ubicado?** (ciudad y barrio si lo sabes)

*Pobla: `identity.name`, `identity.type`, `location.city`, `location.neighborhood`*

### Bloque 2: Presencia digital (URLs)

> Ahora necesito las URLs de sus redes sociales y plataformas. Pásame todas las que tengas:
>
> 4. **Instagram** (imprescindible — es la fuente principal de datos)
> 5. **Facebook** (si tiene página de negocio)
> 6. **Google Maps / Google Business** (URL o simplemente el nombre exacto para buscarlo)
> 7. **TikTok** (si tiene)
> 8. **Web actual** (si existe)
> 9. **Plataforma de reservas** (Fresha, Booksy, Treatwell, Vagaro, otra...)

*Pobla: `social_media.*.url`, `contact.website_current`, `contact.booking_url`*

### Bloque 3: Contexto del negocio (opcional si las URLs dan suficiente info)

> Para completar el perfil, me ayuda saber:
>
> 10. **¿Cuántos estilistas/empleados tiene?**
> 11. **¿Cuántos años lleva operando?**
> 12. **¿Sabes si tienen logo propio?**

*Pobla: `identity.team_size`, `identity.years_in_operation`, `brand.logo_exists`*

### Bloque 4: Objetivos y contexto comercial

> Por último, para enfocar la propuesta:
>
> 13. **¿Qué buscas conseguir con esta web?** (captar clientes nuevos, reducir no-shows, profesionalizar imagen, vender online...)
> 14. **¿Cuál es su mayor dolor operativo?** (demasiadas llamadas, no-shows, gestión manual de citas, no aparecen en Google...)
> 15. **¿Hay algo especial que deba saber?** (competidor que admiran, un servicio estrella, algo que les diferencia...)

*Pobla: `goals.primary_goal`, `goals.pain_points`, `identity.subtype`*

---

## Modo rápido

Si el usuario ya tiene toda la información, ofrecer este formato para input masivo:

> Si ya tienes los datos preparados, puedes pasármelo todo de golpe en este formato (rellena solo lo que sepas):
>
> ```
> Nombre:
> Tipo: (peluquería / barbería / salón / spa / estética / nail / unisex)
> Ciudad y barrio:
> Instagram:
> Facebook:
> Google Maps:
> TikTok:
> Web actual:
> Plataforma de reservas:
> Nº empleados:
> Años operando:
> Objetivo principal:
> Mayor dolor operativo:
> Algo especial:
> ```

---

## Checklist de URLs

Antes de pasar a Fase 2 (Scraping), verificar:

- [ ] **Instagram** — Obligatorio. Sin esto no se puede hacer "Build First"
- [ ] **Google Business** — Muy importante para reviews, horarios, dirección
- [ ] **Facebook** — Opcional pero valioso para reviews y about
- [ ] **TikTok** — Opcional, útil para detectar tono y contenido de vídeo
- [ ] **Booking platform** — Muy valioso si existe (servicios y precios exactos)
- [ ] **Web actual** — Si existe, analizar para detectar gaps

**Mínimo viable para proceder**: Instagram URL + ciudad

---

## Output esperado

Al completar la Fase 1, el perfil debe tener poblados al menos:

```json
{
  "meta": { "profile_id": "generado", "created_at": "ahora", "phase_completed": 1 },
  "identity": { "name": "X", "type": "X" },
  "contact": { "booking_url": "si proporcionada" },
  "location": { "city": "X", "neighborhood": "si conocido" },
  "social_media": {
    "instagram": { "url": "OBLIGATORIO" },
    "facebook": { "url": "si proporcionada" },
    "google_business": { "url": "si proporcionada" },
    "tiktok": { "url": "si proporcionada" }
  },
  "goals": { "primary_goal": "X", "pain_points": ["si mencionados"] }
}
```

**Gate de salida**: El usuario confirma que las URLs son correctas y la info básica es precisa → proceder a Fase 2.
