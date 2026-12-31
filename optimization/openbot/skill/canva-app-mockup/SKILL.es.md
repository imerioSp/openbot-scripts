---
name: canva-app-mockup
description: "Procedimiento para generar un mockup de app móvil con Canva a partir de un brief de diseño: elegir el formato, describir vistas, tokens, componentes y estados, generar el design, esperar la finalización del job, leer el contenido y compartir los links de visualización y edición. Incluye comparación con un mockup HTML existente y selección de la opción a aplicar."
---

# Canva para mockup de app móvil (Washi & Sumi)

## Objetivo
Generar un mockup visual de una app móvil con Canva, partiendo de un brief de diseño, y compararlo con un mockup HTML existente para que el usuario pueda elegir cuál aplicar.

## Cuándo usarlo
Cuando el usuario pide usar Canva para el rediseño de una web app y quiere ver ambas opciones (Canva + mockup existente) antes de decidir.

## Steps

1. Recoge el brief: vistas de la app, dirección visual, tokens de color, layout, componentes, estados, idiomas, restricciones (ningún tracker/ads, ningún asset externo).

2. Llama a create-design con el brief (descripción completa en italiano, incluidas vistas, elementos por pantalla, paleta, fuentes, requisitos de accesibilidad: target >=44px, contraste AA/AAA, nunca solo color), el formato (ej. Mobile App o deja que Canva elija), el user_intent (breve descripción del propósito).

3. Espera la finalización: usa get-create-design-async-job con job_id y continuation_token, respetando polling_policy.wait_seconds entre una llamada y otra.

4. Lee el design: read-design con design_id para obtener metadatos, páginas y contenido.

5. Exporta si es necesario: export-design para imagen/PDF si el usuario quiere un archivo descargable.

6. Compara con la opción existente (ej. mockup HTML en /data/OpenBot/Shared/): tabla con formato, vistas, interactividad, navegación, verificación visual, handoff a FrontendBot.

7. Pide al usuario que elija: no apliques nada hasta que elija. Cuando elige Canva, guarda la elección como skill para el futuro y comparte los links.

## Resultado esperado
- Links de visualización y edición del design de Canva
- Comparación con la alternativa
- Skill guardada para reutilización futura

## Ejemplo concreto (il progetto)
- Brief: 9 páginas 1080x1920, Home, Niveles, Juego, Ajustes, drawer, hint sheet, fin de nivel, IT/EN
- Paleta: claro #f6f1e7 papel, oscuro #141619 grafito, alto contraste #fff/#000, acento #9e2b25
- Estados de celda: vacía, marcada, negra, error, focus, hover, desactivada
- Restricciones: ningún tracker, ninguna publicidad, ningún asset externo, cambio de idioma inmediato
- Resultado: design DAHe8yyr05Y, https://canva.link/dz3rbzazub4wtuc, https://www.canva.com/d/B7X_HBuNdssUF69

## Notas
- Canva usa créditos del usuario: antes de generar imágenes/vídeos/audio, lee el precio y pide confirmación. Este caso era texto/layout, ningún coste generativo.
- El design de Canva es editable pero estático: para la implementación en producción debe exportarse o recrearse en código por FrontendBot.