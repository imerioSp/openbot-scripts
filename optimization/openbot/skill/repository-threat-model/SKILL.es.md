---
name: repository-threat-model
description: Genera un modelo de amenaza de seguridad de aplicaciones basado en el repositorio, con activos, fronteras, rutas de abuso, prioridades y mitigaciones. Úsalo solo cuando el modelado de amenazas se solicite explícitamente.
---

<!-- Modified by OpenBot from OpenAI's security-threat-model skill. See NOTICE.txt. -->

# Modelo de amenaza del repositorio

Construye el modelo a partir de la evidencia del repositorio en lugar de una checklist genérica. Establece los componentes dentro del alcance, las hipótesis de despliegue, los puntos de entrada, los almacenes de datos, las integraciones externas y las fronteras de confianza. Separa el comportamiento en ejecución del desarrollo y del tooling de CI.

Identifica los activos que llevan el riesgo y las capacidades del atacante plausibles para el entorno indicado. Registra también las no-capacidades significativas del atacante para no exagerar la gravedad.

Describe un conjunto pequeño de rutas de abuso concretas. Para cada una, conecta un objetivo del atacante con un punto de entrada, una frontera cruzada, un activo afectado, controles existentes y el impacto resultante. Clasifícala usando verosimilitud e impacto cualitativos con una breve justificación.

Pide solo el contexto faltante que cambiaría materialmente el alcance o el orden. Marca explícitamente las hipótesis no resueltas. Recomienda mitigaciones en el componente o la frontera donde corresponden, distingue los controles existentes del trabajo propuesto y prefiere cambios específicos a consejos genéricos.

Termina comprobando que cada punto de entrada importante y cada frontera de confianza estén representados y que cada afirmación arquitectónica pueda trazarse a la evidencia del repositorio.
