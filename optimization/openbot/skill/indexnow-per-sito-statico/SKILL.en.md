---
name: IndexNow for static site
description: Enables IndexNow on a static site with a public key file, a script
  that sends only new or changed URLs and a CI step after deploy. Use it when you
  need to notify Bing or other engines on every publication.
example-prompt: Enable IndexNow on the static site and verify that the key is
  served and that submission works.
---

# IndexNow for static site

Outcome: the site serves `https://<host>/<key>.txt` and on every deploy notifies the engine only of new or changed URLs; a second run with no changes sends nothing.

## 1. Identify the static root and deploy

- Find the directory that actually ends up in the deploy (e.g. `public/` for Astro/Vite, `dist/` for build) and the workflow that publishes.
- The key goes in the served root: a file in `src/` is not published.
- Rule: do not notify preview or noindex URLs, because they consume quota without being indexable.

## 2. Generate the key and file

- 32-128 hexadecimal characters: `openssl rand -hex 32`.
- Create `<static-root>/<key>.txt` containing only the key.
- Rule: the key is public by definition; do not treat it as a secret and do not invent tokens or credentials.

## 3. Write the submission script

Create `scripts/indexnow.mjs` that:

1. reads URLs from the build sitemap (or from the list of published pages);
2. loads the saved state (`.indexnow-state.json`, URL -> hash or timestamp map);
3. compares and keeps only new or changed-content URLs;
4. if the list is empty exits without calling the API;
5. otherwise POSTs to `https://api.indexnow.org/indexnow` with header `Content-Type: application/json; charset=utf-8` and body `{ host, key, keyLocation, urlList }`;
6. saves the updated state only after a 200/202 response.

- `host` is the domain without scheme and without path; `keyLocation` is the absolute HTTPS URL of the key file; `urlList` contains absolute URLs.
- Rule: do not send all URLs every time, otherwise the comparison is useless and the engine receives only noise.
- Rule: do not save state if the API fails, otherwise lost URLs will never be sent again.

## 4. Add the CI step after deploy

- In the production job, after deploy: restore state from cache with `key: indexnow-state-${{ github.run_id }}` and `restore-keys: indexnow-state-`, run the script, then save the cache with the same key.
- Rule: a unique key per run plus a prefix in `restore-keys` is needed because an existing cache cannot be overwritten.
- Rule: the step runs only in production, never on previews.

## 5. Verify

- `curl -s https://<host>/<key>.txt` returns the key and the response is 200.
- Run the script: the API responds 200/202.
- Run again without changes: no request should start.
- Rule: 200/202 confirms submission, not indexing; the engine may still decide not to index.