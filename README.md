# Proyecto Final MLOps — Pipeline Inteligente

## Descripción

Aplicación modular en Python que integra:

- LLM Connector (modelo de lenguaje)
- Modelo clásico de Machine Learning
- CNN para clasificación de imágenes
- Frontend Gradio

Cada módulo corre en un contenedor independiente, orquestado con Docker Compose y Swarm.

---

## Ejecución rápida

```bash
cd infra
docker compose up --build
```
