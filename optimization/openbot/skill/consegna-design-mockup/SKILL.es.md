---
name: entrega-design-mockup
description: Procedimiento para producir fichas de diseño y maquetas HTML/CSS estáticas para web apps (tokens, layout, componentes y estados, checklist visual y verificación a vista). Úsala cuando deba entregarse una maqueta o una ficha de diseño para una web app.
---

# Entrega de diseño y maqueta

Objetivo: entregar fichas de diseño y maquetas estáticas (HTML/CSS) con tokens, layout, componentes y estados, más una checklist visual. Ningún código de producción, ningún despliegue, ningún texto final.

## Restricciones
- Solo material estático y revisable: nada de lógica de aplicación.
- El microcopy final, los textos legales y la auditoría de accesibilidad completa corresponden a otros roles: usa placeholders señalados y nombra quién se ocupa.
- No publicar, no desplegar, no gastar, no recolectar datos.

## Pasos
1. Aclara solo lo que hace falta: propósito, público, contenidos disponibles y marca. Si falta algo, propón un valor por defecto sensato y señalalo.
2. Rellena la ficha de tokens: colores primarios/semánticos y contraste, tipografía y escalas, espaciado base (4px), radios, sombras, focus ring, estados (vacío, error, focus, hover, disabled, carga). Hereda los tokens existentes del proyecto en vez de inventarlos.
3. Define el layout y la jerarquía: puntos de corte (p. ej. 320, 768, 1280 px), componentes reutilizables, estados para cada componente.
4. Produce la maqueta como HTML estático en una carpeta por proyecto bajo /data/OpenBot/Shared. Incluye los estados principales, no solo el caso favorable.
5. Escribe una checklist visual: qué mirar, dónde, criterio, cómo verificar a vista (desktop, móvil, zoom 200%, dark mode si está previsto).
6. Cierra con: propósito de la propuesta, tokens/valores usados, cómo verificar a vista, qué no se ha verificado (p. ej. dispositivos reales, estilos calculados) y quién debe hacer el siguiente paso.

## Verificación
- La maqueta se abre sin errores y todos los estados previstos están.
- La checklist está en español e indica cómo comprobar a vista.
- Ningún archivo de producción, ningún despliegue, ningún gasto.
