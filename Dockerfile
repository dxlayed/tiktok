FROM nginx:alpine
COPY tiktok_gifting.html /usr/share/nginx/html/index.html
EXPOSE 80
