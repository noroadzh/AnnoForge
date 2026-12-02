# Design: compose-nginx-web

Multi-stage `web/Dockerfile`: node build → copy `dist` into `nginx:alpine` with custom conf. Nginx listens 80; Compose maps `8080:80`. Proxy `/api/`, `/health`, `/ready` to `api:8000` with `Upgrade`/`Connection` for WS. SPA `try_files $uri /index.html`.
