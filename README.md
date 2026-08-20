# Práctica Final DevOps - CI/CD con GitHub Actions

Aplicación web "Hola Mundo" en Python (Flask) con pipeline CI/CD que:
1. Instala dependencias
2. Ejecuta pruebas unitarias (pytest)
3. Construye y sube la imagen Docker a Docker Hub
4. Despliega automáticamente en Render

## Ejecutar localmente

```bash
pip install -r requirements.txt
python app.py
```

## Ejecutar pruebas

```bash
pytest -v
```

## Ejecutar con Docker

```bash
docker build -t practica-devops .
docker run -p 5000:5000 practica-devops
```

## Repositorio

`<PEGAR AQUÍ TU ENLACE DE GITHUB>`

## Aplicación en producción

`<PEGAR AQUÍ TU URL DE RENDER>`
