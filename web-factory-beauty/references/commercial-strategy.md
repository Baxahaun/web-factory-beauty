# Commercial Strategy

Frameworks de venta, scripts de outreach, calculadora de ROI y manejo de objeciones para el modelo WaaS de belleza.

## Table of Contents
- [Estrategia "Build First, Sell Later"](#estrategia-build-first)
- [Pitch por nivel de madurez digital](#pitch-por-nivel-de-madurez)
- [Anclaje de precios](#anclaje-de-precios)
- [ROI Calculator](#roi-calculator)
- [Scripts de outreach](#scripts-de-outreach)
- [Protocolo de demo](#protocolo-de-demo)
- [Manejo de objeciones](#manejo-de-objeciones)
- [Propuesta en Notion](#propuesta-en-notion)
- [Follow-up comercial](#follow-up-comercial)

---

## Estrategia "Build First"

La agencia construye la maqueta ANTES de contactar al prospecto. Esto cambia la dinámica de venta:

**Venta tradicional**: Promesas intangibles → specs técnicas → negociación → diseño → entrega
**Build First**: Producto tangible → revelación visual → retención emocional → cierre

El prospecto experimenta su propia marca profesionalizada. El marco cambia de "comprar un servicio" a "retener un producto que ya percibe como propio".

**Coste marginal de la maqueta**: ~0€ (scraping + prompt one-shot + deploy automático). Este coste cercano a cero permite prospectar a escala sin riesgo financiero.

---

## Pitch por nivel de madurez

### Low (score 0-3): "Eres invisible online"

**Ángulo**: El negocio no existe para el 72% de clientes potenciales que buscan en Google.

**Datos de apoyo**:
- Las búsquedas "peluquería cerca de mí" han crecido +150% en los últimos años
- 72% de los clientes inician su búsqueda en Google
- 70%+ de las reservas en el sector se realizan digitalmente
- Horario pico de búsquedas: 23:00h — cuando el salón tiene los canales en silencio

**Mensaje central**: "Tus clientes te buscan online y no te encuentran. Tu competencia sí aparece."

**Propuesta de valor**: Existir donde tus clientes buscan, con profesionalidad que refleje la calidad de tu trabajo.

### Medium (score 4-6): "Dejas dinero en la mesa"

**Ángulo**: Tiene seguidores y engagement pero su embudo de conversión tiene fugas enormes.

**Datos de apoyo**:
- Link en bio → chat de WhatsApp = interrumpir cortes para responder precios
- 1 día completo/semana se pierde en gestión administrativa (responder DMs, llamadas, agendar)
- Los clientes que no pueden reservar a las 23:00h se van a la competencia

**Mensaje central**: "Tienes el tráfico. Te falta el sistema que lo convierta en reservas."

**Propuesta de valor**: Convertir seguidores en clientes recurrentes con un sistema autónomo 24/7.

### High (score 7-10): "Compite al siguiente nivel"

**Ángulo**: El negocio ya funciona bien digitalmente pero puede dominar el mercado local.

**Datos de apoyo**:
- Los negocios con agente IA reducen no-shows del 15% al ~2%
- La presencia en el Local Pack de Google genera el mayor ROI de cualquier canal
- El upselling automatizado (basado en historial) incrementa el ticket medio 15-20%

**Mensaje central**: "Automatiza lo repetitivo y dedica el tiempo a lo que te diferencia: tu arte."

**Propuesta de valor**: Ecosistema operativo autónomo que gestiona, retiene y fideliza sin intervención humana.

---

## Anclaje de precios

**Técnica de Price Anchoring**: Mostrar PRIMERO el coste de una implementación tradicional equivalente.

```
"Una agencia de desarrollo cobraría entre 2.000€ y 5.000€ de inversión inicial
por un sitio web corporativo, más 50-100€/mes de mantenimiento. Sin incluir
el agente de IA, que supondría otros 2.000-3.000€ adicionales de desarrollo."

"Con nuestro modelo WaaS, eliminamos esa barrera: setup 0€ y una cuota mensual
que incluye TODO: desarrollo, hosting, mantenimiento, actualizaciones, soporte
y [según tier: CRM / agente IA]."
```

**Tabla de anclaje para la propuesta**:

| Concepto | Agencia tradicional | Nuestro modelo WaaS |
|---|---|---|
| Desarrollo web | 2.000€ - 5.000€ | 0€ (incluido) |
| Hosting anual | 200€ - 600€ | 0€ (incluido) |
| Mantenimiento anual | 600€ - 1.200€ | 0€ (incluido) |
| SSL + Dominio | 50€ - 100€/año | 0€ (incluido) |
| SEO local | 300€ - 500€/mes | 0€ (incluido) |
| Chatbot / Agente IA | 2.000€ - 3.000€ | 0€ (incluido en Tier 2-3) |
| **Total primer año** | **5.000€ - 12.000€** | **desde 1.188€** (99€/mes) |

---

## ROI Calculator

### Para el salón (argumento de venta)

**Inputs necesarios del perfil del negocio:**
- `revenue_monthly`: Facturación mensual estimada (o inferida de servicios × capacidad)
- `no_show_rate`: Tasa de no-shows (preguntar o estimar 10-15% como estándar del sector)
- `admin_hours_week`: Horas semanales en gestión administrativa (estimar 8h/semana = 1 día)
- `hourly_rate`: Valor/hora del propietario (facturación mensual / horas trabajadas)

**Cálculos:**

```
Pérdida mensual por no-shows = revenue_monthly × no_show_rate
Ahorro con recordatorios automáticos = pérdida × 0.80 (reducción del 80%)

Coste admin mensual = admin_hours_week × 4 × hourly_rate
Ahorro con automatización = coste_admin × 0.60 (60% automatizable)

Reservas nocturnas perdidas = revenue_monthly × 0.10 (10% de intención de compra nocturna)

BENEFICIO BRUTO MENSUAL = ahorro_no_shows + ahorro_admin + reservas_nocturnas
BENEFICIO NETO = beneficio_bruto - cuota_mensual_tier
ROI ANUAL = ((beneficio_neto × 12) / (cuota × 12)) × 100
```

**Ejemplo con salón tipo (Tier 2, 199€/mes):**

| Mejora | Impacto mensual | Cómo |
|---|---:|---|
| Reducción no-shows | +180€ | Recordatorios WhatsApp + depósitos |
| Tiempo admin recuperado | +240€ | Automatización de reservas |
| Reservas nocturnas capturadas | +320€ | Sistema 24/7 online |
| SEO local (clientes nuevos) | +400€ | Aparecer en Local Pack de Google |
| **Beneficio bruto** | **+1.140€** | |
| Cuota WaaS | -199€ | Suscripción mensual |
| **Beneficio neto** | **+941€/mes** | |
| **ROI anual** | **374%** | |
| **Payback** | **7-8 semanas** | |

### Para la agencia (modelo financiero interno)

**A 50 clientes Tier 2 (225€/mes promedio):**

| Métrica | Mensual | Anual |
|---|---:|---:|
| MRR | 11.250€ | 135.000€ |
| COGS por cliente (~19€: hosting + dominio + soporte) | -950€ | -11.400€ |
| Beneficio bruto | 10.300€ | 123.600€ |
| Margen bruto | 91,6% | |

---

## Scripts de outreach

### Instagram DM

**Estructura**: Validación del trabajo → Cuello de botella identificado → Demo pre-construida → CTA sin compromiso

```
Hola [Nombre]. Llevo un tiempo siguiendo vuestra cuenta; el nivel técnico
de vuestros [servicio estrella: balayages/cortes/etc.] es espectacular.

Me he fijado en que el enlace de vuestra biografía redirige a un chat manual.
Probablemente eso implica interrumpir cortes para contestar dudas o agendar
citas, perdiendo horas valiosas cada semana.

Me dedico a construir sistemas de reservas autónomos con IA que filtran
clientes y cierran citas 24/7. De hecho, he creado un prototipo visual
interactivo con vuestras fotos para enseñaros cómo se vería implementado
en [nombre negocio].

¿Estáis abiertos a que os envíe el enlace privado para que le deis un
vistazo rápido, sin compromiso alguno?
```

**Personalización obligatoria**: Cambiar [servicio estrella] por algo específico detectado en el scraping. Nunca enviar un DM genérico.

### Cold Call

**Estructura**: Reconocimiento del contexto → Dolor financiero → Demo personalizada → CTA con opciones concretas

```
Hola [Nombre]. Sé que seguramente estás atendiendo a un cliente ahora
mismo, así que seré muy directo.

Ayudo a salones de belleza a resolver su mayor fuga de ingresos: el tiempo
perdido gestionando reservas por WhatsApp y el dinero evaporado cuando un
cliente no se presenta a la cita.

Implemento sistemas automatizados que gestionan la agenda y envían
recordatorios autónomos, reduciendo las ausencias casi a cero.

No pretendo venderte nada por teléfono; simplemente he diseñado una
maqueta digital adaptada a la estética de tu salón para enseñarte cómo
funciona.

¿Cuándo tendrías 5 minutos esta semana, martes o jueves por la mañana,
para compartirte pantalla y mostrártela?
```

### Value Propositions por persona

| Persona | Propuesta de valor |
|---|---|
| Propietario agotado | "Recupera 1 día completo de trabajo semanal" |
| Salón en crecimiento | "Captura clientes 24/7 online, reduce no-shows 80%" |
| Competidor local | "Domina el Local Pack de Google, aparece primero en 'cerca de mí'" |
| Preocupado por ley | "Cumple RGPD, LOPDGDD y LSSI-CE automáticamente" |

---

## Protocolo de demo

### Antes de la demo
1. Verificar que la maqueta funciona correctamente
2. Confirmar que el disclaimer legal está activo
3. Tener el perfil del negocio abierto para referencias durante la presentación
4. Preparar los datos del ROI calculator personalizados

### Durante la demo (15-20 minutos)
1. **Revelación visual** (2 min): Compartir pantalla, mostrar la web. Dejar que el silencio haga su trabajo. El impacto visual es más poderoso que cualquier explicación.

2. **Recorrido guiado** (5 min): Navegar por las secciones. Señalar cómo sus propios servicios, precios y fotos están integrados. Mobile view obligatorio.

3. **Demostración de valor tecnológico** (5 min, solo Tier 2-3): Interactuar con el bot/agente IA EN VIVO. Simular una reserva compleja: "Necesito un corte de pelo rizado, pero solo tengo libre el martes a las 18:00". La capacidad del sistema para responder inteligentemente cristaliza el valor.

4. **Educación financiera** (3 min): Presentar el ROI calculator personalizado. Mostrar el ahorro estimado vs coste de la suscripción. Usar la tabla de anclaje de precios.

5. **Cierre** (3 min): Presentar el modelo WaaS. Setup 0€ (o 300-500€ para Tier 3). Cuota mensual todo incluido. "¿Cuándo quieres que lo pongamos en marcha?"

### Tácticas de cierre
- **Inversión del riesgo**: "Si en 90 días no ves resultados, cancelas sin penalización"
- **Urgencia legítima**: "La web que ves ya está construida. Solo falta vincularla a tu dominio"
- **Opción binaria**: "¿Prefieres que empecemos con el Tier 2 o el Tier 3?"

---

## Manejo de objeciones

| Objeción | Respuesta |
|---|---|
| "Ya tengo Instagram" | "Instagram es genial para captar atención, pero no te pertenece. Si Meta cambia el algoritmo mañana, pierdes alcance. Tu web es tuya, tu tráfico es tuyo, y tus datos de clientes son tuyos." |
| "Es muy caro" | "Entiendo. Hagamos números: si pierdes 2 clientes al mes por no tener web (buscan online, no te encuentran, van a otro), eso son ~80€/mes perdidos. Más los no-shows. Más las horas de WhatsApp. La web se paga sola en 6-8 semanas." |
| "Mis clientes llaman" | "Sí, y cada vez que suena el teléfono mientras estás con un cliente, alguien espera. El 70% de las reservas del sector ya son digitales. Los que llaman seguirán llamando, pero capturarás a los que NO llaman." |
| "No tengo tiempo" | "Por eso es 'Done-For-You'. No necesitas hacer nada. Nosotros diseñamos, desarrollamos, mantenemos y actualizamos. Tu única tarea es seguir haciendo lo que mejor sabes hacer." |
| "Conozco a alguien que me lo hace más barato" | "Seguramente sí. La diferencia es: ¿quién mantiene la web? ¿Quién actualiza el SSL? ¿Quién optimiza el SEO? ¿Quién responde a las 23:00h? Con nosotros, todo está incluido. Sin sorpresas." |
| "Ya tengo web" | "Permíteme: ¿apareces en los primeros resultados cuando buscas '[tipo negocio] + [barrio]' en Google? ¿Tu web carga en menos de 3 segundos en móvil? ¿Puedes reservar una cita directamente? Si la respuesta a alguna es no, estás perdiendo clientes." |
| "Lo tengo que pensar" | "Claro, es una decisión importante. Te dejo el enlace de la demo activo 7 días para que lo compartas con tu socio/equipo. ¿Te parece bien que hablemos el [día específico] para resolver cualquier duda?" |

---

## Propuesta en Notion

Estructura de la página de Notion generada automáticamente (Fase 3):

### Secciones de la propuesta

1. **Portada**
   - Logo del negocio (si disponible)
   - Nombre del negocio
   - "Propuesta de Transformación Digital"
   - Fecha

2. **Resumen ejecutivo** (3-4 líneas)
   - Quiénes somos
   - Qué hemos detectado
   - Qué proponemos

3. **Análisis de presencia digital actual**
   - Score de madurez digital: X/10
   - Desglose del score (tabla)
   - Fortalezas detectadas
   - Oportunidades de mejora
   - Pain points identificados (de reviews y análisis)

4. **Perfil del negocio compilado**
   - Datos generales
   - Servicios y posicionamiento de precios
   - Presencia en RRSS (seguidores, engagement, rating)
   - Reviews destacadas

5. **Producto recomendado**
   - Tier recomendado con nombre y justificación
   - Tabla de entregables
   - Stack técnico (simplificado para el cliente)
   - Comparativa con alternativas del mercado

6. **Impacto económico estimado**
   - ROI calculator personalizado
   - Tabla de ahorro vs inversión
   - Payback estimado

7. **Inversión**
   - Setup: X€
   - Mensualidad: X€
   - Qué incluye (todo)
   - Tabla de anclaje vs agencia tradicional

8. **Próximos pasos**
   - 1. Aceptar propuesta
   - 2. Firmar contrato + Encargo de Tratamiento
   - 3. Validar contenido (fotos con consentimiento, textos)
   - 4. Publicación de la web (estimación: 1-2 semanas desde firma)

---

## Follow-up comercial

### Cadencia post-demo

| Día | Acción | Canal |
|---|---|---|
| 0 | Enviar propuesta en Notion + enlace demo | Gmail MCP |
| 2 | Mensaje de seguimiento: "¿Pudiste echarle un vistazo?" | WhatsApp / Instagram DM |
| 5 | Compartir dato relevante: "X clientes buscaron '[servicio] + [barrio]' este mes en Google" | |
| 7 | Demo caduca — último aviso: "El enlace de tu demo expira mañana" | |
| 14 | Si no responde: mensaje final sin presión | |

### Automatización con Google Calendar MCP
- Al enviar la propuesta, crear evento de follow-up a los 2 días
- Crear reminder a los 5 días
- Crear alerta de caducidad de demo a los 7 días

### Señales de compra caliente
- Pregunta por precios específicos → Listo para cerrar
- Comparte la demo con su socio/equipo → Validación interna en proceso
- Pregunta por plazos de implementación → Mentalidad de ejecución
- Pide modificaciones en la demo → Engagement alto, introducir tarifa de setup si aplica
