FROM mongo:7.0

ENV MONGO_INITDB_DATABASE=shop_mongo

COPY scripts/init.js /docker-entrypoint-initdb.d/001_init.js
COPY scripts/queries.js /opt/lab/queries.js
COPY scripts/comparison.js /opt/lab/comparison.js
COPY scripts/indexes.js /opt/lab/indexes.js

EXPOSE 27017

