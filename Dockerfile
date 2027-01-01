# Fertige Website als kleiner Webserver ohne Root-Rechte. Vorher bauen: ./dmake bau, dann docker build -t blattwerk .
# Die Pipeline (.github/workflows/seite.yml) macht dasselbe und legt das Image unter ghcr.io ab. Mehr: docs/DOCKER.md
FROM nginxinc/nginx-unprivileged:stable-alpine
LABEL org.opencontainers.image.title="Blattwerk" org.opencontainers.image.url="https://s.hilberg.eu"
COPY werkzeuge/docker/nginx.conf /etc/nginx/conf.d/default.conf
COPY werkzeuge/docker/videos.conf /etc/nginx/videos.conf
# Ausführbar im Repo (Git merkt sich das Recht). Der Name ordnet es vor den Start von nginx ein.
COPY --chmod=755 werkzeuge/docker/einstellungen.sh /docker-entrypoint.d/50-blattwerk.sh
COPY LICENSE LICENSE-INHALTE src/lernmodell/LIZENZ.md /usr/share/doc/blattwerk/
COPY dist /usr/share/nginx/html
RUN test -f /usr/share/nginx/html/index.html && nginx -t
EXPOSE 8080
HEALTHCHECK --interval=60s --timeout=3s CMD wget -qO /dev/null http://127.0.0.1:8080/ || exit 1
