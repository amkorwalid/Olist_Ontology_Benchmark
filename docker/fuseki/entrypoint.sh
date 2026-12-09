#!/bin/sh
# Writes shiro.ini so the admin UI/API ($/**) uses ADMIN_PASSWORD, then starts Fuseki.
set -eu

: "${ADMIN_PASSWORD:?ADMIN_PASSWORD must be set (FUSEKI_ADMIN_PASSWORD in .env)}"

cat > "${FUSEKI_BASE}/shiro.ini" <<SHIRO
[users]
admin=${ADMIN_PASSWORD}

[urls]
/\$/ping = anon
/\$/metrics = anon
/\$/** = authcBasic,user[admin]
/** = anon
SHIRO

# JVM_ARGS (e.g. -Xmx4g) is read by the fuseki-server launcher script.
exec "${FUSEKI_HOME}/fuseki-server" --config=/fuseki/config.ttl
