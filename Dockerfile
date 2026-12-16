# AgendaTurnos - Proyecto DevOps Semana 8
# Imagen base del servidor web Nginx
FROM nginx:alpine

# Copiar los archivos del portal al servidor web
COPY src/ /usr/share/nginx/html/

# Puerto interno utilizado por Nginx
EXPOSE 80

# Iniciar Nginx y mantener el contenedor en ejecución
CMD ["nginx", "-g", "daemon off;"]
