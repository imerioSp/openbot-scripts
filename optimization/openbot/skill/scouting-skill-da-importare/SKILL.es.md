---
name: Habilidad para importar skills
description: Habilidad para buscar y evaluar nuevas habilidades que se importarán en agentes OpenBot: análisis del repositorio, verificación de licencia y requisitos, pruebas en casos reales, votación y decisión, adaptación del fork, registro MCP, actualización de reglas de agente y revisión final.
---

## Procedimiento

1. **Búsqueda y análisis** : encontrar nuevos repositorios o packages propuestos como habilidades, verificar su licencia, estructura y documentación.
2. **Verificación de requisitos** : asegurarse de que la habilidad cumpla con las necesidades de OpenBot: modularidad, frontmatter claro, scripts reutilizables, compatibilidad i18n.
3. **Pruebas en casos reales** : probar la habilidad en escenarios reales de agentes, verificar que funcione como se espera y que no rompa flujos de trabajo existentes.
4. **Votación y decisión** : proponer la habilidad al coordinador con una puntuación; el coordinador la aprueba o solicita modificaciones según los criterios (cero costo, ningún despliegue sin ok explícito, sin contactos externos).
5. **Fork y adaptación** : si se aprueba, crear un fork, adaptar el código a las convenciones OpenBot, actualizar los archivos frontmatter y i18n.
6. **Registro MCP** : registrar la nueva habilidad en el sistema MCP, actualizar las reglas del agente y la documentación.
7. **Segunda revisión** : realizar una revisión final para confirmar que todo esté ordenado antes de publicar.