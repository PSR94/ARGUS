FROM node:22-alpine
WORKDIR /app
COPY console/package*.json ./
RUN npm install
COPY console ./
CMD ["npm", "run", "dev", "--", "--hostname", "0.0.0.0"]
