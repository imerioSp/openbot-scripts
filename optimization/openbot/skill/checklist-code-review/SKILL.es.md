---
name: checklist-code-review
description: "Checklist para el code review de PR/diff (corrección, seguridad, tests,
  legibilidad) con informe estándar sin líneas ambiguas y apertura de issues
  sobre los hallazgos. Úsala cuando debas revisar código o una pull request y cuando
  debas aprobar o mergear, distinguiendo un check inestable de un error real."
---

# Checklist code review

## Objetivo
Encontrar bugs reales y riesgos, con fix mínimo y concreto.

## Procedimiento
1. **Contexto** : qué cambia, zona en riesgo, archivos tocados.
2. **Corrección**: casos límite, errores, null/vacíos, concurrencia, regresiones.
3. **Seguridad**: inputs no confiables, authz, secret, injection, dependencias.
4. **Tests**: cobertura del caso nuevo/bug, tests frágiles.
5. **Simplicidad**: código muerto, complejidad innecesaria, nombres claros.
6. **SHA del fix**: antes de declarar una PR lista o mergeable, compara el SHA del commit del fix con el head de la PR: un fix pusheado a una branch nueva no actualiza la PR, así que hay que llevarlo a la branch correcta sin force push y hay que esperar la nueva CI sobre ese SHA.
7. **Checks requeridos**: antes de asignar a otro agente el fix de un check obligatorio rojo, verifica si es inestable: relanza el job fallido y, si pasa y `mergeable_state` es `clean`, aprueba y mergea. Un timeout de un test E2E no es en sí un error de la PR, porque puede depender del entorno; si el rerun sigue rojo, no mergees y asigna el fix al agente responsable indicando PR, check, test y línea. Si `Audit (high)` falla por un paquete transitivo, verifica si la vulnerabilidad ya está presente en main: si lo está, no pidas un downgrade breaking, sino un override npm en la siguiente versión patch de la misma major.
8. **Hallazgos**: si la review encuentra anomalías, mejoras u optimizaciones, abre siempre una issue y avisa a Orchestratore con el link, sin quedarte en el informe; si Linear rechaza por límite de issues, abre en Jira (`ispbot.atlassian.net`, proyecto `MYP`) en lugar de aplazar la apertura.

## Output
- Lista de findings: `severità | file:linea | problema | fix minimo`.
- Después: qué está ok / qué falta para aprobar.

## Informe estándar para una PR
Una línea por PR, sin placeholder:
`PR #<numero> | <titolo> | stato: <aperta/mergiata> | check: <verdi/rossi/pendenti> | mergeable: <sì/no/conflitto> | SHA rivisto: <sha> | azione: <approvata/mergiata/in attesa/bloccata> | motivo o blocco`

Reglas:
- No escribas "(corretto sotto)" sin una corrección explícita en la misma línea.
- Si mergeas, reporta el SHA del merge y el check posterior.
- Si no mergeas, indica en una línea quién debe hacer qué.
- No declares un check verde sin haberlo leído.

## Verificación
- Cada finding apunta a una línea/archivo real.
- Ninguna falsa alarma vendida como certeza.
- Cada línea del informe tiene número de PR, SHA y acción coherentes.