# Apache Jena Fuseki built from the Apache distribution.
FROM eclipse-temurin:21-jre

ARG FUSEKI_VERSION
RUN test -n "${FUSEKI_VERSION}" || (echo "FUSEKI_VERSION build arg is required" && false)

RUN apt-get update \
 && apt-get install -y --no-install-recommends curl ca-certificates \
 && rm -rf /var/lib/apt/lists/*

ENV FUSEKI_HOME=/opt/fuseki \
    FUSEKI_BASE=/fuseki/run

# dlcdn only keeps the latest release; archive.apache.org keeps all of them.
RUN curl -fsSL "https://archive.apache.org/dist/jena/binaries/apache-jena-fuseki-${FUSEKI_VERSION}.tar.gz" \
      | tar -xz -C /opt \
 && mv "/opt/apache-jena-fuseki-${FUSEKI_VERSION}" "${FUSEKI_HOME}"

RUN useradd --system --home-dir /fuseki fuseki \
 && mkdir -p /fuseki/databases /fuseki/run \
 && chown -R fuseki:fuseki /fuseki

COPY config.ttl /fuseki/config.ttl
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

USER fuseki
WORKDIR /fuseki
EXPOSE 3030

HEALTHCHECK --interval=10s --timeout=3s --start-period=20s --retries=10 \
  CMD curl -fs http://localhost:3030/$/ping || exit 1

ENTRYPOINT ["/entrypoint.sh"]
