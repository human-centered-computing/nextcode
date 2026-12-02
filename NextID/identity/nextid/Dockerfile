ARG CORE_IMAGE=nextid-core:26.8.2-local
FROM ${CORE_IMAGE} AS core-base

FROM maven:3.9-eclipse-temurin-21 AS listener-build
# Compile the product extension against the exact Core jars, without fetching another Core.
COPY --from=core-base /opt/keycloak/lib/lib/main/ /classpath/
COPY identity/nextid/extensions/nextid-nextlog-listener/src/ /src/
RUN mkdir /classes && \
    javac --release 17 -cp '/classpath/*' -d /classes $(find /src/main/java -name '*.java') && \
    cp -R /src/main/resources/. /classes/ && \
    jar --create --file /nextid-nextlog-listener.jar -C /classes .

FROM core-base
LABEL org.opencontainers.image.source="https://github.com/human-centered-computing/nextid" \
      org.opencontainers.image.title="NextID"
COPY --chown=1000:0 themes/nextid/ /opt/keycloak/themes/nextid/
COPY --from=listener-build --chown=1000:0 /nextid-nextlog-listener.jar /opt/keycloak/providers/
RUN /opt/keycloak/bin/kc.sh build --db=postgres --health-enabled=true
ENTRYPOINT ["/opt/keycloak/bin/kc.sh"]
