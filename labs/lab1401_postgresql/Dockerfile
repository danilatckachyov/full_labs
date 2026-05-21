FROM postgres:16-alpine

ENV POSTGRES_DB=lab5_shop
ENV POSTGRES_USER=lab_user
ENV POSTGRES_PASSWORD=REPLACE_WITH_POSTGRES_PASSWORD

COPY sql/schema.sql /docker-entrypoint-initdb.d/001_schema.sql
COPY sql/queries.sql /opt/lab/queries.sql
COPY sql/index_analysis.sql /opt/lab/index_analysis.sql

EXPOSE 5432
