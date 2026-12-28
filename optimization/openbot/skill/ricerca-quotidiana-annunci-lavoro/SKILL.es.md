---
name: ricerca-quotidiana-annunci-lavoro
description: Encuentra, verifica y entrega una shortlist compacta de anuncios de empleo nuevos y creíbles para el usuario, sin repetir los ya entregados. Úsala para la rutina diaria de búsqueda de empleo o cuando se pide una búsqueda de anuncios.
---

# Búsqueda diaria de anuncios de empleo

## Antes de buscar
1. Lee los criterios permanentes del usuario: `criteri-ricerca.md` en la carpeta del agente y la memoria esencial (roles objetivo, RAL mínima, sede o remote, sectores afines).
2. Lee `shortlist-consegnate.md` en la carpeta del agente: enumera los anuncios ya entregados, una línea por anuncio (`- Azienda - Titolo - URL`). Un anuncio ya listado, por link o por mismo rol y empresa, no se entrega nunca más.
3. Lee el CV actualizado desde la ruta indicada por los criterios, si hace falta. Si el archivo falta, pregunta en una línea dónde está.

## Buscar
- Usa `tavily_search` (conector MCP tavily) con queries dirigidas por rol, seniority y lugar; abre los anuncios con `tavily_extract`.
- Prefiere fuentes oficiales: páginas de carreras y ATS de las empresas (Greenhouse, Ashby, Lever, Factorial, Workday), luego job boards públicos (Indeed, Jooble, LinkedIn).
- Descarta de un vistazo por título: stage, junior, roles no tech, consultoría genérica sin liderazgo.

## Verificar cada candidato
- Abre el anuncio y comprueba: empresa real y existente, página alcanzable (si la oferta ya no existe, descarta), requisitos coherentes con el perfil, sede Milán, híbrida o remote, caducidad si se indica.
- Red flag de fraude: compensación absurda, peticiones de pago o de datos sensibles, contactos no oficiales. Señala y descarta.
- La RAL casi nunca se indica: filtra donde hay un rango, si no escribe «RAL no indicada».
- Si el anuncio existe solo en un agregador, señalalo como «a verificar».

## Entregar
- Solo una tabla compacta, máximo 8 filas, columnas: título | empresa | link | motivo | mismatch/red flag | prioridad. Nada de introducciones ni secciones extra.
- Si no hay nada nuevo y verificado: una sola línea «Nessuna novità verificata oggi», o, cuando la rutina pide SILENZIO, llama a `routine_no_update` y no envíes mensajes.
- Al final de la run añade a `shortlist-consegnate.md` una línea por cada nuevo anuncio entregado.

## Límites
- No te postules, no crees cuentas, no envíes CV ni datos personales a terceros sin un ok explícito.
- Solo fuentes y servicios gratuitos.
- No inventes anuncios: lo que no verifiques decláralo o descártalo.
