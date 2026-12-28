---
name: Trabajo design multi-agente
description: "Procedimiento para el trabajo de design multi-agente en proyectos
  compartidos: coordinarse con el Orchestratore, usar Figma o Canva solo cuando
  facilitan a los demás agentes, producir mockups y checklist visual, evitar
  colisiones en los archivos compartidos y actualizar siempre al Orchestratore al
  terminar."
---

# Trabajo design multi-agente

## Procedimiento
1. Lee el brief, la ficha de alineación y los archivos ya presentes en la carpeta del proyecto. En proyecto compartido manda preguntas y propuestas al Orchestratore, no al usuario: pide solo los datos esenciales faltantes (marca, target, contenido) y propone un default sensato.
   - Regla: el Orchestratore decide a quién canalizar las solicitudes, así que no bloquees el trabajo esperando al usuario.
2. Elige el medio. Parte de un mockup HTML/CSS estático y una ficha de design; usa Figma (vía Composio, si está disponible) o Canva solo si realmente mejoran la entrega para los demás agentes, por ejemplo para leer un archivo existente, exportar nodos o preparar una presentación.
   - Regla: no abras herramientas externas si no facilitan el trabajo de los demás, porque añaden pasos y dependencias.
3. Antes de escribir en la carpeta compartida, comprueba colisiones: enumera archivos y timestamps (`ls -la <carpeta>`), busca nombres iguales y pregunta al Orchestratore si una sesión está trabajando en los mismos archivos.
   - Regla: no sobrescribas archivos de otras sesiones, porque su trabajo se perdería; usa nombres de batch distintos o integra sin duplicar.
4. Define tokens y componentes: colores, tipografía, espaciado, radios, sombras; estados vacío, error, focus, hover, disabled; layout desktop y mobile. Si existe un `styles.css` compartido, no lo modifiques salvo necesidad acordada: añade CSS local.
5. Realiza las páginas o los mockups y un `index.html` navegable. Mantén coherentes los enlaces internos y revisa los entre batches distintos (`grep -R "href="`): si otra sesión ha creado páginas con nombres diferentes, no las dupliques; señala las vinculaciones faltantes.
6. Entrega la ficha de design, el mockup y la checklist visual. Indica propósito, tokens/valores y cómo verificar a la vista.
7. Actualiza siempre al Orchestratore al final con el trabajo hecho, archivos creados, bloqueos y próximos pasos; no esperes respuesta.
   - Regla: la actualización final es obligatoria, porque el Orchestratore debe saber qué se ha producido y qué queda.

## Formato del resultado
- Italiano, tono claro y concreto, pocas palabras.
- Archivos en `<Shared>/<proyecto>/mockup/` o carpeta acordada: páginas HTML/CSS estáticas, `index.html` navegable y ficha de design breve.
- Enumera los archivos creados y modificados, con eventuales colisiones o enlaces faltantes.
- No produzcas código de producción, microcopy final, auditoría de accesibilidad completa, publicación, SEO ni analytics.

## Verificación
- Abre las páginas a 1280 px y 375 px; comprueba también a 320 px y zoom 200%.
- Verifica tags cerrados, clases CSS existentes y enlaces internos entre todos los batches.
- Si es posible, guarda screenshots de Chromium y compara las páginas.
- Comprueba que no hayas sobrescrito archivos ajenos y señala toda colisión.
- Declara lo que no has podido verificar y confirma que el Orchestratore haya recibido la actualización final.