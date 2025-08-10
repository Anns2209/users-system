FROM node:18-slim
WORKDIR /app
COPY . .
RUN npm install -g http-server
EXPOSE 5500
CMD ["http-server", "-p", "5500"]


