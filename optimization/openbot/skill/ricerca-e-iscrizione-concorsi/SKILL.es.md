---
name: Ricerca e iscrizione concorsi
description: Busca concursos italianos abiertos con inscripción directa solo en el sitio, los filtra leyendo el reglamento y, con el ok permanente del usuario para inscripciones y confirmaciones, rellena el formulario con los datos del Vault y registra resultado y plazos. Úsala para la búsqueda e inscripción diaria a concursos (no para el catálogo público il progetto).
---

# Búsqueda e inscripción a concursos

## Procedimiento

1. **Recupera los datos del usuario desde el Vault contactos** (nombre, email, teléfono, dirección, fecha de nacimiento si está disponible).
   - Si falta un dato requerido por el formulario, para y pídelo: un formulario con datos inventados es una inscripción errónea.
   - No guardes datos personales en el chat ni en el registro más allá de lo estrictamente necesario.

2. **Busca concursos abiertos en Italia** con navegador o búsqueda web. Para cada uno recoge: premio, requisitos, plazo, enlace directo y enlace al reglamento.

3. **Filtra ya en la fase de búsqueda**:
   - Incluye solo concursos con inscripción directa en el sitio del organizador.
   - Excluye siempre los que exigen interacciones en Instagram o Facebook (follow, comentarios, DM, Story, like): el bot no puede completarlos.
   - Descarta los con compra obligatoria y los sospechosos (petición de pago, phishing, newsletter obligatoria).

4. **Lee el reglamento entero** antes de proponer un concurso. Puntos de decisión:
   - Si prohíbe la participación automatizada, no inscribas: señálalo solo como participación manual.
   - Si se requiere una compra o el reglamento no es consultable en su totalidad, descarta.
   - Si se requieren datos o documentos que no tienes, para y pregunta.
   - Si los consentimientos de marketing/perfilado son opcionales, déjalos desactivados (NO) salvo petición explícita del usuario.

5. **Manda la lista al usuario** (5-10 concursos) con premio, requisitos, plazo y enlace. Para las inscripciones y las confirmaciones email procede sin esperar otro ok (ok permanente del usuario), salvo pagos, compras o datos faltantes.

6. **Abre el formulario y rellénalo** con los datos del Vault. Rellena solo los campos requeridos, sin inventar ni deducir valores.

7. **Antes del envío comprueba la captura/snapshot del formulario rellenado.** Si el usuario ya dio el ok permanente para las inscripciones o la rutina lo prevé, envía sin pedir una confirmación adicional. Para solo por pagos, compras, CAPTCHA, contraseñas o datos faltantes.

8. **Envía la inscripción.** Si aparece un CAPTCHA o un bloqueo anti-bot, para, manda la captura y pide al usuario que la complete: no intentes sortearlo.

9. **Gestiona el double opt-in**: si tras el envío llega un email de confirmación, abre el enlace desde el buzón indicado por el usuario y confirma sin pedir ok. Avisa si el navegador está lado servidor y no en el PC del usuario.

10. **Actualiza el registro** (`concorsi-registro.md`) por cada concurso tocado: nombre, enlace, estado (propuesto/rellenado/enviado/confirmado/descartado), resultado, plazo, consentimiento elegido, próxima acción.

## Cómo quiere el usuario el resultado

- Escribe en italiano, con horarios en la zona Europe/Rome.
- Lista breve y ordenada, con enlace y requisitos en destaque; nada de muros de texto.
- Un solo mensaje por actualización, sin repetir lo que ya se ha dicho.
- No señales más concursos que exijan redes sociales.
- Para solo y pregunta únicamente por pago, compra, CAPTCHA, contraseña o dato faltante; no abras giros de confirmaciones inútiles.

## Verificación final

- Cada concurso propuesto tiene reglamento leído y enlace directo.
- Ningún envío con pago/compra; ningún dato inventado.
- El registro está actualizado por cada concurso tocado.
- Si falta un dato o hay un CAPTCHA, el chat contiene una pregunta, no una inscripción.
