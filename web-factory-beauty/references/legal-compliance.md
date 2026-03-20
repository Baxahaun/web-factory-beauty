# Legal Compliance

Marco regulatorio y protocolos de cumplimiento normativo para el modelo WaaS en España. Cubre la fase de demo (scraping + maqueta) y la fase de producción (web en vivo).

## Table of Contents
- [Marco regulatorio aplicable](#marco-regulatorio-aplicable)
- [Protocolo para demos (Build First)](#protocolo-para-demos)
- [Protocolo para producción](#protocolo-para-producción)
- [Disclaimer de demo](#disclaimer-de-demo)
- [Templates legales obligatorios](#templates-legales-obligatorios)
- [Contrato de Encargo de Tratamiento](#contrato-de-encargo-de-tratamiento)
- [Checklist de compliance](#checklist-de-compliance)

---

## Marco regulatorio aplicable

| Normativa | Ámbito | Relevancia para el modelo |
|---|---|---|
| **RGPD** (Reglamento UE 2016/679) | Protección de datos personales | Tratamiento de imágenes de clientes, datos de contacto, reviews |
| **LOPDGDD** (Ley Orgánica 3/2018) | Transposición española del RGPD | Derechos digitales, consentimiento, AEPD |
| **LSSI-CE** (Ley 34/2002) | Servicios de la Sociedad de la Información | Aviso Legal obligatorio, cookies, comercio electrónico |
| **Ley de Propiedad Intelectual** (RDL 1/1996) | Derechos de autor | Fotos, textos, contenido creativo del salón |
| **Veri*factu** (RD 1007/2023) | Facturación electrónica | Obligaciones de facturación digital 2025/2026 |

**Riesgo crítico**: La percepción de que la información pública en RRSS carece de protección legal es ERRÓNEA. La imagen física de una persona, cuando permite su identificación, es un dato personal. La publicación en Instagram NO equivale a consentimiento para explotación comercial por terceros.

**Sanciones**: Hasta 20M€ o 4% del volumen de negocio anual global (RGPD). La eliminación posterior de las imágenes no exime de responsabilidad.

---

## Protocolo para demos

### 1. Aislamiento del entorno de demo

La maqueta pre-construida ("Build First") NUNCA debe ser accesible públicamente ni indexable:

- **Subdominio oculto**: `demo-{slug}.{tudominio}.com` o Vercel preview URL
- **Headers de no-indexación**:
  ```
  X-Robots-Tag: noindex, nofollow
  <meta name="robots" content="noindex, nofollow">
  ```
- **Protección por contraseña**: Vercel Password Protection o HTTP Basic Auth
- **Caducidad automática**: Configurar el deploy para auto-eliminarse tras 7-14 días
- **Sin analytics**: No insertar Google Analytics, Meta Pixel, ni trackers en demos

### 2. Anonimización de contenido

Durante el scraping y la generación de la maqueta:

**Imágenes:**
- DESCARTAR toda imagen que contenga rostros humanos identificables
- PRIORIZAR: fotos de instalaciones, productos, texturas capilares (close-ups sin rostro), decoración, herramientas
- Si es imprescindible usar una imagen con persona: aplicar blur facial persistente ANTES de almacenar
- NUNCA hotlinkear imágenes desde Instagram/Facebook directamente — si se usan, descargar y alojar en infraestructura propia con blur aplicado

**Textos:**
- Parafrasear textos largos, no copiar literalmente posts completos
- Los datos estructurados (servicios, precios, horarios) se pueden usar tal cual — son información factual, no obra creativa
- Reviews: anonimizar nombres de clientes si aparecen (ej: "M.L." en lugar de "María López")

**Datos de contacto:**
- Usar solo los que el negocio publica voluntariamente en sus perfiles públicos
- No buscar datos adicionales en otras fuentes (registros mercantiles, BORME, etc.)

### 3. Disclaimer modal obligatorio

La demo DEBE mostrar un modal de barrera de entrada que el prospecto acepte antes de interactuar. Ver [texto completo del disclaimer](#disclaimer-de-demo).

---

## Protocolo para producción

Una vez el salón firma contrato y la web pasa a producción:

### 1. Transferencia de responsabilidad

- **Responsable del Tratamiento**: El salón (decide qué datos se procesan y para qué)
- **Encargado del Tratamiento**: La agencia WaaS (procesa datos por cuenta del salón)
- Formalizar **Contrato de Encargo de Tratamiento** ANTES de ir a producción

### 2. Contenido del sitio en producción

- **Todas las imágenes** deben contar con consentimiento del salón
- El salón es responsable de obtener consentimiento de sus clientes para fotografiarles
- La agencia proporciona al salón:
  - Plantilla de consentimiento informado para clientes (formato físico para recepción)
  - Plantilla de consentimiento digital (para formularios web)
- **Texto y copy**: Generado por la agencia, propiedad del salón una vez pagado
- **Galería**: Solo fotos aprobadas por el salón con consentimientos verificados

### 3. Textos legales obligatorios en producción

Toda web en producción DEBE incluir (auto-insertados por el sistema):

1. **Aviso Legal** (LSSI-CE Art. 10)
2. **Política de Privacidad** (RGPD Art. 13-14 + LOPDGDD)
3. **Política de Cookies** (LSSI-CE + RGPD)
4. **Banner de Cookies** con gestión granular de consentimiento

Ver [Templates legales](#templates-legales-obligatorios) para contenido específico.

---

## Disclaimer de demo

Texto exacto del modal de barrera de entrada en las demos:

```
AVISO LEGAL DE DEMOSTRACIÓN

El presente entorno web es un prototipo conceptual privado y efímero, diseñado
por [nombre agencia] de forma independiente y sin vinculación contractual previa,
con el propósito exclusivo de ilustrar capacidades tecnológicas a los
administradores de [nombre del negocio].

Los contenidos textuales e imágenes que conforman este diseño han sido extraídos
temporalmente de perfiles de acceso público con una finalidad estrictamente
demostrativa y no constituyen una publicación oficial ni comercial.

[nombre agencia] no se arroga la titularidad de las obras protegidas por
propiedad intelectual mostradas.

En el momento en que se formalice un acuerdo comercial, todo el material gráfico
será sometido a un riguroso proceso de validación y requerirá la acreditación de
los consentimientos expresos de cesión de derechos de imagen por parte de los
clientes finales, de conformidad con lo estipulado en la LOPDGDD (Ley Orgánica
3/2018) y el RGPD (Reglamento UE 2016/679).

Este prototipo se autodestruirá en [X] días.

[Botón: ACEPTO Y ACCEDO A LA DEMO]
```

**Implementación técnica:**
- Modal no descartable (no se puede cerrar con ESC o click fuera)
- Requiere click explícito en "Acepto"
- Registrar timestamp del consentimiento en localStorage
- El modal aparece en CADA visita (no recordar aceptación)

---

## Templates legales obligatorios

### Aviso Legal (LSSI-CE)

Datos mínimos que debe contener:

```
AVISO LEGAL

En cumplimiento del artículo 10 de la Ley 34/2002, de 11 de julio, de Servicios
de la Sociedad de la Información y de Comercio Electrónico, se informa:

Titular: [Nombre del salón / Razón social]
NIF/CIF: [NIF del titular]
Domicilio: [Dirección completa]
Teléfono: [Teléfono]
Email: [Email de contacto]
Inscripción: [Datos registrales si aplica]

Actividad: [Descripción de la actividad: servicios de peluquería y estética]

El presente sitio web ha sido desarrollado y es mantenido por [nombre agencia]
en calidad de Encargado del Tratamiento.
```

### Política de Privacidad (RGPD)

Secciones obligatorias:

1. **Responsable del Tratamiento**: Datos del salón
2. **Finalidad del tratamiento**: Gestión de citas, comunicaciones comerciales, atención al cliente
3. **Base legitimadora**: Consentimiento (formularios), ejecución contractual (reservas), interés legítimo (comunicaciones a clientes existentes)
4. **Destinatarios**: Identificar encargados del tratamiento (agencia WaaS, Vercel, Supabase, proveedor de email)
5. **Transferencias internacionales**: Si Vercel/Supabase tienen servidores fuera de la UE, documentar mecanismos de garantía (SCCs)
6. **Plazo de conservación**: Historial de reservas 3 años (obligación fiscal), marketing hasta revocación, datos de navegación según cookies
7. **Derechos del interesado**: Acceso, rectificación, supresión, portabilidad, oposición, limitación
8. **Reclamación**: Derecho a reclamar ante la AEPD (www.aepd.es)

### Política de Cookies

1. **Cookies técnicas** (necesarias): Sesión, preferencias, consentimiento
2. **Cookies analíticas**: Google Analytics (si aplica) — requieren consentimiento
3. **Cookies de terceros**: Embeds de Instagram, Google Maps, widget de booking
4. **Banner**: Opción granular de aceptar/rechazar por categoría. NO usar "muro de cookies" que bloquee contenido

### Formulario de Consentimiento de Imagen (para el salón)

Plantilla que la agencia entrega al salón para que recabe consentimiento de sus clientes:

```
AUTORIZACIÓN DE USO DE IMAGEN

Yo, _________________________, con DNI/NIE _________________,
AUTORIZO a [nombre del salón] a:

[ ] Fotografiar y/o grabar el resultado del servicio recibido
[ ] Publicar las imágenes en la página web del salón
[ ] Publicar las imágenes en redes sociales del salón (Instagram, Facebook, TikTok)
[ ] Utilizar las imágenes con fines promocionales

Esta autorización se otorga de forma:
[ ] Indefinida
[ ] Por un periodo de _____ meses

Conozco que puedo revocar este consentimiento en cualquier momento
dirigiéndome a [email del salón].

Firma: _____________ Fecha: _____________
```

---

## Contrato de Encargo de Tratamiento

Cláusulas mínimas que debe contener el contrato agencia↔salón (RGPD Art. 28):

1. **Objeto y duración**: Descripción del servicio WaaS y duración de la suscripción
2. **Instrucciones del Responsable**: La agencia solo procesa datos según instrucciones documentadas del salón
3. **Confidencialidad**: Personal de la agencia sujeto a obligación de confidencialidad
4. **Medidas de seguridad**: Descripción de medidas técnicas (encriptación, backups, control de acceso)
5. **Subencargados**: Lista de terceros que procesan datos (Vercel, Supabase, Resend, etc.) con sus garantías
6. **Asistencia al Responsable**: Apoyo en ejercicio de derechos de interesados y notificación de brechas
7. **Notificación de brechas**: Plazo máximo de 72 horas para notificar al salón
8. **Devolución/supresión**: Al finalizar el contrato, devolver o suprimir todos los datos personales
9. **Auditorías**: Derecho del salón a auditar el cumplimiento

---

## Checklist de compliance

### Fase de demo (Build First)
- [ ] Demo en subdominio oculto con contraseña
- [ ] Headers noindex, nofollow configurados
- [ ] Caducidad automática configurada (7-14 días)
- [ ] Sin imágenes con rostros identificables (o con blur aplicado)
- [ ] Disclaimer modal implementado y funcional
- [ ] Sin trackers ni analytics en la demo
- [ ] Textos parafraseados, no copiados literalmente

### Fase de producción
- [ ] Contrato de Encargo de Tratamiento firmado
- [ ] Aviso Legal insertado con datos reales del salón
- [ ] Política de Privacidad completa y actualizada
- [ ] Política de Cookies con banner granular
- [ ] Formularios con checkbox de consentimiento explícito
- [ ] Plantilla de consentimiento de imagen entregada al salón
- [ ] SSL activo (HTTPS forzado)
- [ ] Datos de subencargados documentados (Vercel, Supabase, etc.)
