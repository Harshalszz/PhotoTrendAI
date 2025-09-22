# syntax=docker/dockerfile:1
FROM node:20-alpine

WORKDIR /usr/src/app

# Install Angular CLI
RUN npm i -g @angular/cli@18

COPY frontend/package*.json ./
RUN npm ci || npm install

COPY frontend .

EXPOSE 4200
CMD ["ng", "serve", "--host", "0.0.0.0", "--port", "4200"] 