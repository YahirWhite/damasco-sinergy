# Informe de Ingeniería UI/UX y Backend: Ecosistema Sinergy (Damasco)
**Corporación Damasco Vzla**  
*Autor: Principal Full-Stack Architect & UI/UX Expert*

---

## 1. Introducción y Resumen del Ecosistema

El proyecto **Ecosistema Sinergy** es una plataforma corporativa de alto rendimiento diseñada para la **Corporación Damasco**. Permite a los clientes interactuar de forma intuitiva con un conserje postventa IA, verificar si sus electrodomésticos caben en casa usando calibraciones de realidad aumentada (AR), simular planes de crédito extendido (tipo Cashea), y ofertar en tiempo real por artículos "Open Box" con imperfecciones estéticas.

El sistema completo ha sido estructurado en una arquitectura multi-página limpia e institucional con:
1. **Servidor Asíncrono en FastAPI**: Expone APIs y sirve las páginas en rutas de interfaz limpias.
2. **4 Módulos Frontend Independientes**: Ubicados en `frontend/`, implementando los colores y la tipografía oficial de `damascovzla.com` en modo claro.

---

## 2. Mapa del Repositorio y Componentes

```
damasco-sinergy-mvp/
├── backend/
│   └── main.py              # Lógica FastAPI, endpoints, lock concurrente y daemon timers.
├── frontend/
│   ├── chat.html            # Módulo de Postventa IA, CSAT, OCR y Garantía SVG.
│   ├── scanner.html         # Módulo de calibración AR con filtros de luz y cámara.
│   ├── carrito.html         # Carrito simulado, hito crédito $100 y slider Cashea.
│   └── subasta.html         # Multi-Salas en vivo, simulación de bots y cierre de martillo.
├── INFORME_TECNICO.md       # Manual técnico y especificaciones.
└── local.md                 # Informe técnico ejecutivo del proyecto (este archivo).
```

---

## 3. Especificaciones del Backend (`backend/main.py`)

El backend expone endpoints de lógica de negocio robustos y concurrentes:
1. **`GET /`**: Health Check de conectividad.
2. **`GET /api/combos`**: Calcula la distancia faltante del carrito a $100.00 para la activación de crédito. Si recibe $85.00, sugiere *Audífonos Damasco SoundLite* por $15.00.
3. **`GET /api/subasta`**: Retorna el estado concurrente en memoria de las 3 salas de subasta en paralelo.
4. **`POST /api/subasta`**: Procesa pujas concurrentes con un candado de seguridad `asyncio.Lock()` para prevenir carreras de hilos. Soporta incrementos de puja personalizados (`bid_increment: 2.0, 5.0, 10.0`).
5. **`POST /api/subasta/reset`**: Restablece los precios iniciales de subasta para fines demostrativos.
6. **Mapeo de Rutas de Interfaz**: FastAPI utiliza `FileResponse` para servir rutas limpias a la interfaz (`/chat`, `/scanner`, `/carrito`, `/subasta`).

---

## 4. Diseño Visual y Estilos (Visual Guidelines)

El diseño visual imita con precisión el sitio web real de la Corporación Damasco (`damascovzla.com`) usando **Modo Claro (Light Mode)** y Tailwind CSS:
* **`damasco-red-main`**: `#B42D34` $\rightarrow$ Botones primarios, acentos y precios destacados.
* **`damasco-red-dark`**: `#93252A` $\rightarrow$ Cintillo superior de envíos institucionales y top headers.
* **`damasco-bg-light`**: `#FDFDFD` $\rightarrow$ Fondo claro base para dar una sensación de e-commerce limpio y sofisticado.
* **`damasco-yellow`**: `#FACC15` $\rightarrow$ Para alertas de proximidad en el escáner y badges de líderes de puja.
* **Tipografía**: Outfit y Inter de Google Fonts para un look geométrico y tecnológico.
* **Forma**: Bordes muy redondeados (`rounded-2xl`, `rounded-3xl`) y sombras ligeras de alta gama (`shadow-[0_8px_30px_rgba(0,0,0,0.04)]`).

---

## 5. Módulos Frontend y sus 10 Interacciones JavaScript

### Módulo 1: Asistente Postventa IA (`/chat`)
* Render de compra anterior de la Smart TV de 43" ($85.00) para contexto.
* Indicador visual de redacción de la IA por 1.2 segundos.
* 4 Burbujas de respuestas rápidas que envían texto directo al flujo.
* Reproductor de audio técnico interactivo de soporte.
* Filtro de seguridad que interrumpe la conversación ante palabras de bajón eléctrico ("luz", "bajón") sugiriendo reguladores.
* Formulario integrado para agendar citas de soporte en Las Mercedes.
* Calificación de 5 estrellas CSAT que detona confeti visual.
* OCR simulado mediante arrastrar y soltar de facturas en PDF.
* Anillo de progreso SVG que calcula la garantía restante (310 días).
* Redirección directa al escáner AR pasando especificaciones del TV.

### Módulo 2: Escáner Virtual AR (`/scanner`)
* Selector interactivo de catálogo con 5 productos reales de Damasco.
* Cartel amarillo interactivo parpadeante de advertencia de proximidad.
* Calibrador visual temporizado (3 segundos) que cambia a verde.
* Stream de cámara real (`getUserMedia`) o fallback degradado con guías rojas.
* Línea CSS horizontal infinita simulando escaneo volumétrico láser.
* Toggle interactivo para alternar entre "Soporte de Pared" o "Base de Mesa".
* Slider de luz ambiental con filtros CSS de brillo.
* Modal con capturador que simula guardar el render en la galería de fotos.
* Panel lateral dinámico que detalla las medidas de espacio en cm.
* Inyección de datos en `sessionStorage` para redirigir a `/carrito`.

### Módulo 3: Simulador Financiero y Carrito (`/carrito`)
* Carga del electrodoméstico desde `sessionStorage` (fallback a la TV de $85.00).
* Grid con 8 accesorios reales de Damasco.
* Adición y sustracción incremental con botones funcionales `+` y `-`.
* Barra de progreso del hito de crédito hacia la meta de $100.00.
* Banner financiero dinámico que alterna colores (Amarillo/Verde).
* Slider de inicial personalizada (25% a 50%) que recalcula las mensualidades en vivo.
* Selector de 3 niveles Cashea que ajusta los planes a 3, 6 o 12 cuotas.
* Alertas de stock crítico en la sede de Las Mercedes que destellan en rojo al presionar cantidades.
* Validador de cupones promocionales (`SINERGY2026` otorga un 5% de descuento).
* Control deslizable premium "Slide-to-Pay" con confeti y modal de compra aprobada.

### Módulo 4: Portal de Subastas Open Box (`/subasta`)
* 3 salas de subasta en paralelo (Licuadora, Corneta, Cafetera).
* Cronómetros regresivos independientes sincronizados con el backend.
* Motor simulador de bots concurrentes que puja cada 5s en el servidor.
* Tabla interna de historial que detalla las últimas 4 pujas en vivo.
* Alerta de contra-oferta que destella la tarjeta en rojo.
* Minicarrusel de fotos que muestra los detalles estéticos del Open Box.
* Pujas escalonadas de `+$2`, `+$5`, `+$10` funcionales en API.
* Banner de líder de puja naranja y borde dorado si el usuario lidera.
* Widget de geolocalización interactivo para el retiro físico en Las Mercedes.
* Cierre de martillo (gavel overlay) con confeti al finalizar el tiempo.

### Módulo 5: Pago Express R4 (`/pago-express`)
* Mockups comparativos de teléfonos móviles (Método Clásico vs R4).
* Conmutador de accesibilidad (Modo Senior con fuentes +30% y alto contraste).
* Simulador de dictado por comandos de voz en tiempo real con animación de onda.
* Generador de token firmado asíncrono consultando `/api/r4/token`.
* Verificación biométrica de huella con animación láser en modal.
* Widget central de comparación de fricción (14 acciones vs 1 acción).
* Inyección de datos automatizada según perfil de cliente seleccionado.
* Ocultamiento/visualización de la cruz del dolor sobre el checkout tradicional.
* Errores de validación caóticos y frustrantes al interactuar con el formulario viejo.
* Alerta premium flotante de transacción aprobada.
* Recibo digital y generación de código QR interactivo de retiro inmediato.

---

## 6. Instrucciones de Inicio Rápido
1. Inicie el servidor FastAPI:
   ```bash
   ./venv/bin/uvicorn backend.main:app --reload --port 8000 --host 0.0.0.0
   ```
2. Abra el navegador en las rutas:
   * **`http://localhost:8000/chat`**
   * **`http://localhost:8000/scanner`**
   * **`http://localhost:8000/carrito`**
   * **`http://localhost:8000/subasta`**
   * **`http://localhost:8000/pago-express`**
