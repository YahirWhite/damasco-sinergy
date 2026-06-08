# Manual de Ingeniería y Diseño UI/UX: Ecosistema Sinergy
**Corporación Damasco**  
*Documento Técnico de Arquitectura de Software, Manual de Estilos e Interacciones*

---

## 1. Resumen de Arquitectura y Rutas

El MVP del Ecosistema **Sinergy** de la **Corporación Damasco** ha evolucionado de una Single Page Application (SPA) básica a una estructura multi-página desacoplada pero sincronizada por el servidor. El servidor backend de alto rendimiento está desarrollado en **FastAPI** (corriendo sobre el puerto `8000`) y sirve archivos HTML estáticos de forma limpia, además de responder a peticiones de lógica de negocio en tiempo real.

### Mapa de Rutas del Sistema
* **GET `/chat`** $\rightarrow$ Sirve `frontend/chat.html` (Postventa IA)
* **GET `/scanner`** $\rightarrow$ Sirve `frontend/scanner.html` (Escáner AR Virtual Home)
* **GET `/carrito`** $\rightarrow$ Sirve `frontend/carrito.html` (Simulador de Crédito y Carrito)
* **GET `/subasta`** $\rightarrow$ Sirve `frontend/subasta.html` (Portal de Subastas Concurrentes)
* **GET `/pago-express`** $\rightarrow$ Sirve `frontend/pago_express.html` (Lámina de Pago Express R4)
* **GET `/`** $\rightarrow$ Health Check de conectividad en vivo.
* **GET `/api/combos?current_price=<float>`** $\rightarrow$ Retorna sugerencias de combos e inventario estancado.
* **GET `/api/subasta`** $\rightarrow$ Retorna el estado concurrente de las subastas en memoria.
* **POST `/api/subasta`** $\rightarrow$ Recibe pujas con incrementos personalizados (`bid_increment`) y postor de forma segura bajo un candado asíncrono.
* **POST `/api/subasta/reset`** $\rightarrow$ Restaura los valores de fábrica de las subastas para demostraciones.
* **GET `/api/r4/token`** $\rightarrow$ Genera token firmado y efímero para autorizaciones biométricas R4.

```mermaid
graph TD
    A[Navegador del Cliente] -->|GET /chat| B[chat.html]
    A -->|GET /scanner| C[scanner.html]
    A -->|GET /carrito| D[carrito.html]
    A -->|GET /subasta| E[subasta.html]
    A -->|GET /pago-express| I[pago_express.html]
    
    C -->|sessionStorage| D
    B & C & D & E & I -->|Fetch HTTP API| F(FastAPI Server - Puerto 8000)
    F -->|asyncio.Lock| G[Estado de Subastas en Memoria]
    F -->|Decrement Timer Loop| H[Tareas en Segundo Plano]
```

---

## 2. Lineamientos de Diseño e Identidad Visual (Estricto Damasco Vzla)

El diseño está optimizado para imitar la línea gráfica oficial de **damascovzla.com** en **Modo Claro (Light Mode)**, utilizando tipografía moderna e institucional Sans-Serif (`Outfit` e `Inter`) cargada de Google Fonts.

### Tokens de Color y Estilo en Tailwind CSS:
* **Rojo Corporativo (`damascoRedMain`: `#B42D34`)**: Botones primarios de llamado a la acción, acentos y resaltados de precios.
* **Rojo Oscuro (`damascoRedDark`: `#93252A`)**: Cintillo superior de anuncios y cabecera de elementos institucionales.
* **Fondo Base (`damascoBgLight`: `#FDFDFD`)**: Base del portal, tarjetas y contenedores de e-commerce.
* **Amarillo Alerta (`damascoYellow`: `#FACC15`)**: Amarillo brillante para etiquetas de descuento (-10%) o estados de advertencia.
* **Texto Principal (`damascoDarkText`: `#1E293B`)**: Para títulos e información clave de máxima legibilidad.
* **Texto Muted (`damascoGrayMuted`: `#64748B`)**: Para leyendas y detalles secundarios.
* **Bordes y Sombras**: Curvatura amplia (`rounded-2xl`, `rounded-3xl`) y sombras sutiles de alta gama (`shadow-[0_8px_30px_rgba(0,0,0,0.04)]`).

---

## 3. Desglose Técnico de los Componentes Frontend

Cada uno de los 4 archivos HTML implementa exactamente 10 interacciones de JavaScript nativo, minuciosamente documentadas y autocontenidas:

### 3.1. Postventa IA (`frontend/chat.html`)
1. **Historial Fijo de Compra**: Tarjeta informativa con la Smart TV de 43" recién comprada por $85.00 para dar contexto.
2. **Efecto de Escritura (Typing Indicator)**: Animación CSS de tres puntos simulando `IA escribiendo...` por 1.2 segundos al enviar mensajes.
3. **Burbujas de Respuesta Rápida**: Botones interactivos para inyectar consultas frecuentes ("¿Cómo usar el escáner?", "¿Garantía?") directo al chat.
4. **Reproductor de Audio Técnico**: Nota de voz grabada con botón Play/Pause interactivo y barra de progreso SVG de reproducción.
5. **Filtro de Emergencia Eléctrica**: Si el chat lee palabras como "luz" o "bajón", la IA interrumpe el flujo normal para recomendar el regulador de voltaje.
6. **Formulario de Servicio Técnico**: Formulario modular integrado para solicitar citas físicas en la Sede de Las Mercedes ante fallas físicas graves.
7. **Calificación CSAT**: Encuesta interactiva de 5 estrellas al final del flujo que detona un estallido de confeti SVG al calificar con 5 estrellas.
8. **Drag & Drop de Facturas**: Zona interactiva para arrastrar archivos PDF/imágenes de factura con simulación de escaneo OCR automático.
9. **Anillo de Garantía SVG**: Anillo de progreso circular SVG que calcula y muestra los días restantes de cobertura (310 días).
10. **Enrutador Inteligente**: Botón rojo directo que extrae especificaciones físicas y redirige al usuario a `/scanner`.

### 3.2. Escáner Virtual AR (`frontend/scanner.html`)
1. **Selector de Catálogo**: Botones para conmutar entre 5 productos reales (TV, Nevera, Aire, Laptop, Microondas) con imágenes reales de Unsplash.
2. **Alerta de Proximidad**: Cartel amarillo dinámico parpadeante indicando alejarse 1.5 metros para medir profundidad.
3. **Calibrador Óptico de Tiempo**: Temporizador de 3 segundos que cambia automáticamente el estado a verde: "🎯 Espacio Calibrado - Escala 1:1 Activa".
4. **Visor de Cámara**: Contenedor con feed de cámara real (`getUserMedia`) o fallback de video degradado con guías de enfoque rojas.
5. **Barrido Láser**: Animación infinita CSS de una línea de barrido láser horizontal sobre el viewport.
6. **Switch de Tipo de Montaje**: Interruptor toggle (Pared/Mesa) que redibuja las guías de soporte SVG.
7. **Filtro de Luz Ambiental**: Deslizador que aplica filtros CSS de brillo al feed (`brightness(0.2)` a `brightness(1.0)`) para simular día y noche.
8. **Capturador de Render**: Botón que congela la calibración y abre un modal premium confirmando el guardado en la galería.
9. **Desglose Métrico**: Panel lateral interactivo que lee las medidas (ancho, alto, profundidad) exactas en centímetros.
10. **Inyector de Carrito**: Botón flotante que guarda el producto calibrado en el `sessionStorage` y redirige a `/carrito`.

### 3.3. Simulador de Crédito y Carrito (`frontend/carrito.html`)
1. **Bloque de Producto Base**: Carga el artículo calibrado en el escáner desde el `sessionStorage` (fallback automático a la Smart TV de $85.00 si está vacío).
2. **Grid de Accesorios**: Muestra 8 artículos de completación (protectores de voltaje, soportes, cables, etc.).
3. **Adición y Sustracción Incremental**: Botones `+` y `-` que recalculan subtotales, IVA y neto inmediatamente.
4. **Barra de Hito de Crédito**: Barra de progreso HTML/CSS que se llena hasta alcanzar el hito de los $100.00 necesarios para financiamiento.
5. **Alerta Financiera Fluida**: Banner dinámico. Si total < $100: alerta amarilla de saldo insuficiente. Si total >= $100: activa cupo y habilita financiamiento (verde).
6. **Slider de Pago Inicial**: Permite cambiar la inicial (25% a 50%) recalculando cuotas mensuales en vivo.
7. **Niveles Cashea**: Selector de nivel (1, 2, 3) que ajusta los planes a 3, 6 o 12 cuotas respectivamente.
8. **Stock Crítico**: Alertas de existencias en Las Mercedes que destellan en rojo al presionar botones de cantidad.
9. **Validador de Cupones**: Si el usuario escribe `SINERGY2026`, se descuenta automáticamente un 5% del subtotal neto.
10. **Slide-to-Pay**: Componente horizontal para arrastrar (touch/mouse drag). Al completarse al 100%, detona confeti y abre un modal de aprobación.

### 3.4. Subastas Open Box (`frontend/subasta.html`)
1. **Multi-Salas Paralelas**: 3 tarjetas de subastas corriendo de forma independiente y asíncrona (Licuadora, Corneta, Cafetera).
2. **Cronómetros Regresivos**: Temporizadores de cuenta atrás en formato MM:SS independientes sincronizados con el backend.
3. **Bots Competidores**: Simulación de ofertas automáticas cada 5s por bots random (POST a `/api/subasta`).
4. **Historial de Pujas**: Tabla interna que lista de forma descendente los nombres y montos de los últimos 4 postores.
5. **Alerta de Contra-Oferta**: Destello flash en rojo sobre la tarjeta cuando un bot supera la oferta del usuario.
6. **Carrusel Estético**: Galería de fotos dentro de cada tarjeta mostrando el detalle o raspadura del producto "Open Box".
7. **Pujas Escalonadas**: Tres botones dedicados para pujar rápidamente `+$2`, `+$5` o `+$10` sobre la oferta actual.
8. **Líder de Puja**: Badge naranja "👑 Líder de la Puja" y borde dorado en la tarjeta cuando el usuario es el postor más alto.
9. **Geolocalización de Retiro**: Widget interactivo de ubicación para retiro en Las Mercedes con límite de 48 horas.
10. **Cierre de Martillo (Gavel)**: Al llegar el cronómetro a 0:00, se despliega un overlay con la animación de un martillo de juez y se declara al ganador bloqueando toda interacción.

### 3.5. Pago Express R4 (`frontend/pago_express.html`)
1. **Conmutador de Accesibilidad**: Switch que activa el "Modo Senior" aumentando un 30% las fuentes y forzando máximo contraste.
2. **Entrada de Voz**: Animación de onda de audio y simulación de dictado de comandos por voz en tiempo real.
3. **Disparador de Token R4**: Integración asíncrona mediante Fetch API con `/api/r4/token` mostrando logs firmados en consola interna.
4. **Animación Biométrica**: Lector de huella dactilar SVG con animación láser verde de validación de identidad.
5. **Métricas de Fricción**: Gráfico comparativo en vivo de la fricción del checkout (14 pasos tradicionales vs 1 paso con R4).
6. **Inyección Automática**: Carga automática de perfiles de clientes pre-afiliados (Cédula, Teléfono, Banco).
7. **Alternador del Dolor (Toggle X)**: Botón fuera del mockup que oculta/muestra la "X" roja sobre el teléfono clásico para detallar el formulario caótico.
8. **Simulador de Frustración**: Hace que todos los campos del checkout tradicional fallen a la vez y parpadeen en rojo.
9. **Toast Premium**: Notificación elegante en verde esmeralda al completarse la transacción R4 con éxito.
10. **Recibo Digital QR**: Transición fluida tras autenticarse que muestra un ticket oficial con código QR interactivo de retiro inmediato.

### 3.6. Soporte Eco Green Damasco (`frontend/eco_service.html`)
1. **Selector de Dispositivo**: Vista de entrada para elegir el equipo a reparar (TV, Nevera, Aire) con transición automática a chatbot.
2. **Chatbot de Diagnóstico**: Interfaz tipo WhatsApp con botones rápidos de fallas según el equipo seleccionado.
3. **Escritura IA**: Simulación de diagnóstico técnico mediante indicador de tres puntos ("IA analizando circuitos...") por 1.5s.
4. **Cotización Inteligente**: Desglose de costos (mano de obra + repuestos originales) y badge de ahorro ecológico ("🌱 Salvando 4.2 kg de chatarra").
5. **Pago Express R4**: Botón de clearing instantáneo con modal de escaneo de huella SVG y animación láser verde.
6. **Live Tracker de 5 Estados**: Línea de tiempo interactiva vertical que representa el progreso del hardware en laboratorio.
7. **Controlador del Pitch**: Botones en el panel de control del expositor para cambiar de estado (atrás/adelante) el tracker manualmente.
8. **Notificaciones Push**: Banners flotantes deslizantes en el teléfono que avisan cambios de estado en tiempo real.
9. **Módulo de Financiamiento**: Switch integrado en la cotización para pasar de pago único a 4 microcuotas financiadas con Cashea.
10. **Reinicio Global**: Botón para resetear todas las variables de JavaScript al estado inicial de selector de dispositivo.

---

## 4. Endpoints de la API Backend (`backend/main.py`)

La API maneja de forma asíncrona y segura la concurrencia. A continuación se detallan los endpoints:

### GET `/api/combos`
* **Propósito**: Calcula cuánto le falta al carrito para llegar a $100.00. Si recibe `current_price=85.00`, sugiere los *Audífonos Damasco SoundLite* de $15.00.
* **Respuesta**:
  ```json
  {
    "original_price": 85.0,
    "required_to_activate_credit": 100.0,
    "amount_needed": 15.0,
    "credit_activated": true,
    "suggested_product": {
      "id": "prod_estancado_15",
      "name": "Audífonos Damasco SoundLite",
      "price": 15.0,
      "category": "Productos Estancados",
      "description": "Agrega este artículo de $15.00 para activar tu línea de crédito..."
    }
  }
  ```

### GET `/api/subasta`
* **Propósito**: Devuelve el estado en memoria de los 3 productos en subasta concurrente (puja actual, último postor, tiempo restante, imagen).

### POST `/api/subasta`
* **Propósito**: Registra una puja. Soporta incrementos personalizados de puja para botones escalonados. Protegido por un lock asíncrono.
* **Parámetros JSON (Pydantic)**:
  ```json
  {
    "product_id": "licuadora",
    "bidder_name": "Tú (Usuario Sinergy)",
    "bid_increment": 5.0
  }
  ```

### GET `/api/r4/token`
* **Propósito**: Genera un token efímero de autorización firmado por la pasarela de seguridad de R4.
* **Respuesta**:
  ```json
  {
    "status": "success",
    "token": "r4_tok_...",
    "expires_in": 300,
    "timestamp": 1780760000,
    "client_ip": "127.0.0.1",
    "signature": "sha256/..."
  }
  ```

---

## 5. Instrucciones de Ejecución y Pruebas en Linux/Ubuntu

Para arrancar el ecosistema en desarrollo local, ejecute la siguiente secuencia en su terminal:

```bash
# 1. Asegurar que el puerto 8000 esté libre
fuser -k 8000/tcp || true

# 2. Levantar el servidor FastAPI
./venv/bin/uvicorn backend.main:app --reload --port 8000 --host 0.0.0.0
```

Abra el navegador en las rutas correspondientes:
* 👉 **`http://localhost:8000/chat`** (Asistente de Postventa)
* 👉 **`http://localhost:8000/scanner`** (Escáner Espacial)
* 👉 **`http://localhost:8000/carrito`** (Simulador Financiero)
* 👉 **`http://localhost:8000/subasta`** (Portal de Subastas)
* 👉 **`http://localhost:8000/pago-express`** (Lámina de Pago Express R4)
* 👉 **`http://localhost:8000/eco-service`** (Soporte Eco Green Damasco)
