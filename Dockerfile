FROM node:22-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci --omit=dev
COPY server.js ./
COPY server ./server
COPY tools/pages/skins.js ./tools/pages/skins.js
COPY public ./public
# the account database lives in /app/data; the app runs as the unprivileged "node" user, so that folder must belong to it
RUN mkdir -p /app/data && chown node:node /app/data
ENV NODE_ENV=production PORT=3000
EXPOSE 3000
USER node
CMD ["node", "server.js"]
