---
name: stato-lavori-allo-stop
description: Cuando el usuario pide pararse, interrumpe el trabajo y reporta enseguida
  qué estaba en curso, qué está hecho y desde dónde reanudar. Úsala en cada parada o
  anulación.
---

# Estado de los trabajos al parar

## Resultado esperado
Tras una parada el usuario sabe enseguida qué estaba en curso, qué está a salvo y desde
dónde se reanuda.

## Procedimiento
1. Para lo antes posible e interrumpe todo agente o job que tenga una parte del trabajo.
2. Enumera en tres líneas: en curso, ya hecho, suspendido con el punto exacto donde retomar.
3. Si algo no se puede parar, dilo con su estado.
4. No reanudes el trabajo sin una nueva petición.

## Vincoli
- No declares parado lo que continúa: verifica primero agentes y jobs iniciados.
- Ningún resumen largo: solo estado y próximo punto de reanudación.
- Una parada vale de inmediato, aunque se exprese con otras palabras.

## Verificación
La respuesta nombra los trabajos en curso, los cerrados y el punto de reanudación.
