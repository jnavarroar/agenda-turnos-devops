# AgendaTurnos – Proyecto DevOps

## Descripción del proyecto

AgendaTurnos es un portal web demostrativo de información y solicitud de horas médicas, desarrollado para la evaluación de la semana 8 de la asignatura DevOps de IACC.

La aplicación permite visualizar especialidades médicas, consultar horarios simulados y acceder a un formulario de solicitud de hora no funcional. También incorpora una página de verificación para comprobar que el servidor web responde correctamente.

El proyecto utiliza datos ficticios y no registra reservas ni información de pacientes.

## Tecnologías utilizadas

- HTML5 y CSS3 para la interfaz web.
- Nginx Alpine como servidor web.
- Docker y Docker Compose para ejecutar el servicio.
- Python unittest para las pruebas automatizadas.
- Git y GitHub para el control de versiones.
- GitHub Actions para implementar el pipeline CI/CD.

## Estructura del proyecto

- `src/index.html`: página principal de AgendaTurnos.
- `src/styles.css`: estilos visuales del portal.
- `src/verificacion.html`: página de verificación del servicio.
- `tests/test_portal.py`: pruebas automatizadas del contenido.
- `Dockerfile`: instrucciones para construir la imagen de Nginx.
- `compose.yaml`: configuración del servicio, puerto, healthcheck y límites de recursos.
- `.github/workflows/ci-cd.yml`: pipeline de construcción, pruebas y despliegue simulado.
- `.gitignore`: exclusión de archivos temporales y privados.

## Requisitos

Para ejecutar el proyecto se necesita Docker Desktop con el motor de Docker iniciado y una terminal de comandos.

## Ejecución local

Desde la carpeta principal del proyecto, validar la configuración:

`docker compose config --quiet`

Construir e iniciar el servicio:

`docker compose up -d --build`

Revisar el estado del contenedor:

`docker compose ps`

La página principal queda disponible en:

http://localhost:8080

La página de verificación se encuentra en:

http://localhost:8080/verificacion.html


### Verificación de la respuesta HTTP

Para comprobar que Nginx entrega correctamente la página
de verificación, ejecutar desde PowerShell:

```powershell
curl.exe -I http://localhost:8080/verificacion.html
```

El resultado esperado es `HTTP/1.1 200 OK`.

Esta comprobación permite verificar que la ruta obligatoria
responde correctamente. Se complementa con el healthcheck,
las pruebas automatizadas y la revisión de logs y métricas.

Para detener y eliminar los contenedores del proyecto:

`docker compose down`

## Pruebas automatizadas

Las pruebas comprueban la existencia de los archivos estáticos, las secciones de especialidades y horarios, el formulario demostrativo y el contenido de la página de verificación.

Si Python está instalado en el equipo, ejecutar:

`python -m unittest discover -s tests -p "test_*.py" -v`

También es posible ejecutar las pruebas mediante Docker, sin instalar Python localmente:

`docker run --rm -v "${PWD}:/app" -w /app python:3.12-slim python -m unittest discover -s tests -p "test_*.py" -v`

El segundo comando está preparado para una terminal PowerShell.

## Pipeline CI/CD

El proyecto utiliza GitHub Actions mediante el archivo `.github/workflows/ci-cd