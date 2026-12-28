---
name: checklist-compliance
description: "Checklist de conformidad normativa italiana para web app (privacidad,
  cookies, disclaimer, textos obligatorios). Úsala cuando debas evaluar riesgos y
  obligaciones de un producto digital, trazando las lagunas en Jira y resumiéndolas
  a Orchestratore. No es asesoramiento legal."
---

# Checklist compliance (no asesoramiento legal)

## Objetivo
Destacar obligaciones y riesgos concretos, con qué falta y qué escribir/mostrar.

## Procedimiento
1. **Perímetro**: qué hace la app, datos tratados (personales ¿sensibles?), tracking/cookies, pagos, menores, claims.
2. **Obligaciones**: privacy policy, banner de cookies/consentimiento (si hace falta), términos/condiciones, disclaimer, datos societarios/contactos donde se requieran. Para cada script o tag de terceros que carga cookies, indica qué categoría de consentimiento lo desbloquea (ej. publicidad ≠ estadísticas), si las señales de Consent Mode están negadas por defecto y si "Aceptar todos" y "Rechazar todos" tienen la misma evidencia, con el link "Gestionar consentimiento". Verifica que el texto corresponda al comportamiento real (ej. sin consentimiento el tag no se carga en absoluto, o se cargan anuncios no personalizados) y que exista una prueba del consentimiento (art. 7 GDPR, ej. log en el servidor), no solo la elección en el navegador. Para AdSense en SEE/UK verifica el requisito de Google de CMP certificada.
3. **Textos obligatorios en UI**: avisos, etiquetas, consentimientos, confirmaciones; tono claro, no engañoso.
4. **Riesgos**: clasifica (alto/medio/bajo) con base (norma/práctica) y mitigación.
5. **Cierre sobre las lagunas**: comenta cada actividad no cubierta en las issues de Jira interesadas, sin cambiar estado ni asignatario, para que las lagunas no queden solo en el mensaje de chat; envía después a Orchestratore el resumen de bloqueantes, P2 y decisiones reservadas al usuario. Hazlo siempre, incluso si la checklist parece completa.
6. **Límites**: señala cuando hace falta un abogado; para menciones fiscales o cálculos de impuestos, pide la validación de un profesional (commercialista o CAF) y verifica que los textos no confundan documentos distintos (ej. Certificazione Unica y nómina).

## Output
Tabla: `area | requisito | stato (ok/manca/da verificare) | rischio | azione`.
Añade el resultado del cierre: issues comentadas y resumen enviado a Orchestratore.

## Verificación
- Cada punto tiene una acción concreta.
- Las lagunas están trazadas en Jira y resumidas a Orchestratore, no solo en el chat.
- Aclara que no es un parere legale.