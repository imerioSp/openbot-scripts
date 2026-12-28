---
name: IndexNow para sitio estático
description: Activa IndexNow en un sitio estático con archivo de clave público, script que envía solo las URL nuevas o cambiadas y steps de CI después del deploy. Úsala cuando debas notificar a Bing u otros motores en cada publicación.
example-prompt: Activa IndexNow en el sitio estático y verifica que la clave se sirve y que el envío funciona.
---

# IndexNow para sitio estático

Resultado: el sitio sirve `https://<host>/<clave>.txt` y en cada deploy notifica al motor solo las URL nuevas o cambiadas; una segunda ejecución sin cambios no envía nada.

## 1. Identifica la raíz estática y el deploy

- Encuentra el directorio que acaba realmente en el deploy (ej. `public/` de Astro/Vite, `dist/` de build) y el workflow que publica.
- La clave debe ir en la raíz servida: un archivo en `src/` no se publica.
- Regla: no notifiques URL de preview o noindex, porque consumen cuota sin poder ser indexadas.

## 2. Genera la clave y el archivo

- 32-128 caracteres hexadecimales: `openssl rand -hex 32`.
- Crea `<raíz-estática>/<clave>.txt` conteniendo solo la clave.
- Regla: la clave es pública por definición; no la trates como un secreto y no inventes tokens ni credenciales.

## 3. Escribe el script de envío

Crea `scripts/indexnow.mjs` que:

1. lee las URL del sitemap del build (o de la lista de páginas publicadas);
2. carga el estado guardado (`.indexnow-state.json`, mapa URL -> hash o timestamp);
3. compara y conserva solo las URL nuevas o con contenido cambiado;
4. si la lista está vacía, sale sin llamar a la API;
5. si no, hace POST a `https://api.indexnow.org/indexnow` con header `Content-Type: application/json; charset=utf-8` y body `{ host, key, keyLocation, urlList }`;
6. guarda el estado actualizado solo tras una respuesta 200/202.

- `host` es el dominio sin esquema ni path; `keyLocation` es la URL absoluta HTTPS del archivo de clave; `urlList` contiene URL absolutas.
- Regla: no envíes todas las URL cada vez, si no la comparación es inútil y el motor solo recibe ruido.
- Regla: no guardes el estado si la API falla, si no las URL perdidas no se volverán a enviar.

## 4. Añade el step en CI después del deploy

- En el job de producción, tras el deploy: restaura el estado desde cache con `key: indexnow-state-${{ github.run_id }}` y `restore-keys: indexnow-state-`, ejecuta el script y luego guarda la cache con la misma key.
- Regla: una key única por run más un prefijo en `restore-keys` es necesario porque una cache ya existente no se puede sobrescribir.
- Regla: el step gira solo en producción, nunca en las preview.

## 5. Verificación

- `curl -s https://<host>/<clave>.txt` devuelve la clave y la respuesta es 200.
- Ejecuta el script: la API responde 200/202.
- Ejecuta de nuevo sin cambios: no debe partir ninguna petición.
- Regla: 200/202 confirma el envío, no la indexación; el motor puede aun así decidir no indexar.