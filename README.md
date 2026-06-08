# Corporación Damasco - Sinergy MVP

Este repositorio contiene el código fuente para el MVP de **Sinergy** de la **Corporación Damasco**. El proyecto está estructurado con una arquitectura desacoplada:
* **Backend**: Desarrollado con **FastAPI** (asíncrono y de alto rendimiento).
* **Frontend**: Desarrollado con **Streamlit** (interfaz interactiva de datos con estética premium y oscura).

---

## Estructura del Proyecto

* **[backend/main.py](file:///home/armagedon/damasco-sinergy-mvp/backend/main.py)**: Servidor FastAPI que provee la API del MVP (estado online, sugerencia de combos financieros y gestión de subastas en vivo).
* **[frontend/app.py](file:///home/armagedon/damasco-sinergy-mvp/frontend/app.py)**: Aplicación interactiva de Streamlit que expone los 4 módulos: Postventa IA, Escáner AR, Combo Financiero y Subasta Open Box.
* **[.streamlit/config.toml](file:///home/armagedon/damasco-sinergy-mvp/.streamlit/config.toml)**: Configuración del tema oscuro nativo para Streamlit.
* **[requirements.txt](file:///home/armagedon/damasco-sinergy-mvp/requirements.txt)**: Lista de dependencias del proyecto.

---

## Cómo Ejecutar el MVP

El proyecto dispone de un entorno virtual preconfigurado (`venv`). Sigue estos pasos para arrancar ambos servicios:

### Paso 1: Levantar el Servidor Backend (FastAPI)
Desde la raíz del proyecto, ejecuta:
```bash
./venv/bin/uvicorn backend.main:app --reload --port 8000 --host 0.0.0.0
```
* El servidor de desarrollo del backend estará operativo en `http://localhost:8000`.
* La documentación interactiva (OpenAPI / Swagger) estará disponible en `http://localhost:8000/docs`.

### Paso 2: Iniciar la Interfaz de Usuario (Streamlit)
En una nueva terminal, ejecuta:
```bash
./venv/bin/streamlit run frontend/app.py
```
* La interfaz de usuario del frontend estará disponible automáticamente en tu navegador en `http://localhost:8501`.

---

## Módulos del Frontend (Streamlit)

1. **💬 Postventa IA**: Chat interactivo con respuestas inteligentes automatizadas. Asiste al cliente tras la compra del *Smart TV Damasco de 43"* y le invita a verificar las dimensiones de espacio físico en el módulo del Escáner AR.
2. **📷 Escáner AR**: Emplea el componente `st.camera_input` para simular la calibración espacial tridimensional, mostrando la proyección de medidas reales del TV (97 cm x 56 cm) sobre el soporte o espacio capturado.
3. **⚡ Combo Financiero**: Consume el backend de FastAPI en tiempo real. Permite al usuario ajustar el monto actual del carrito (ej. un teléfono de $85) y sugiere automáticamente un producto estancado de $15 para forzar el total a llegar a $100. Al alcanzar los $100, se habilita el botón interactivo para activar las **12 cuotas sin interés con Cashea**.
4. **🔨 Subastas Open Box**: Renderiza una tarjeta premium para la *Licuadora Admiral* mostrando en vivo la puja actual registrada en el backend. Incrementa el monto de $2 en $2 al presionar el botón de ofertar, reflejando el nuevo valor instantáneamente en la interfaz usando `st.rerun()`.
