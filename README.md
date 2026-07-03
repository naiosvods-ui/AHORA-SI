# mi-ia-programadora

Tu propia IA de código, corriendo en un GitHub Codespace, con una interfaz de
chat estilo terminal. No usa ninguna API paga: el modelo corre 100% dentro
del Codespace (CPU, sin GPU — Codespaces ya no ofrece GPU).

## Cómo usarlo (primera vez)

1. Creá un repositorio nuevo en GitHub (puede estar vacío).
2. Subí esta carpeta completa a ese repositorio:
   ```
   cd code-ai
   git init
   git add .
   git commit -m "mi ia programadora"
   git branch -M main
   git remote add origin https://github.com/TU_USUARIO/TU_REPO.git
   git push -u origin main
   ```
3. En GitHub, andá al repo → botón verde **Code** → pestaña **Codespaces** →
   **Create codespace on main**.
4. Esperá unos minutos: el Codespace se arma solo (instala Ollama y descarga
   el modelo `qwen2.5-coder:1.5b`, ~1GB). Lo ves en la terminal integrada.
5. Cuando termine, en la terminal del Codespace corré:
   ```
   bash start.sh
   ```
6. VS Code te va a avisar que el puerto 8000 está listo y te ofrece abrirlo
   en el navegador. Ahí tenés tu chat de código, andando.

## Uso normal (después de la primera vez)

Cada vez que reabras el Codespace, solo necesitás correr:
```
bash start.sh
```

## Si tenés una compu con más núcleos (mejor calidad de respuestas)

Por defecto usa `qwen2.5-coder:1.5b` (rápido, liviano, anda bien con 2
núcleos). Si en la configuración del Codespace elegís una máquina de 8+
núcleos, podés pasar a un modelo más grande y potente:

```
ollama pull qwen2.5-coder:7b
```

Y en `server/app.py` cambiá:
```python
MODEL_NAME = "qwen2.5-coder:7b"
```

## Estructura del proyecto

```
.devcontainer/       -> config de Codespaces (instala Ollama y el modelo)
server/app.py         -> servidor Flask: sirve el chat y habla con Ollama
frontend/chat.html     -> interfaz de chat (un solo archivo, sin dependencias)
start.sh              -> arranca todo con un solo comando
```

## Notas

- El modelo corre por CPU, así que puede tardar unos segundos en responder
  cosas largas — es normal.
- Todo lo que escribas queda dentro de tu Codespace, no sale a ninguna API
  externa.
- Si el chat dice "Error de conexión con el modelo", asegurate de haber
  corrido `bash start.sh` y esperá a que Ollama termine de cargar.
