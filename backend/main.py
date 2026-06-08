import asyncio
from datetime import datetime
from typing import Optional, Dict
from fastapi import FastAPI, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

# Inicialización de la aplicación FastAPI con metadatos descriptivos corporativos
app = FastAPI(
    title="Corporación Damasco - Ecosistema Sinergy",
    description="Backend empresarial para el MVP de Sinergy de la Corporación Damasco, que sirve APIs y archivos estáticos.",
    version="2.0.0"
)

# Configuración de CORS habilitando todas las conexiones cruzadas para evitar bloqueos del frontend local
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Estado de las subastas concurrentes en memoria con candado asíncrono para concurrencia segura
state = {
    "subastas": {
        "licuadora": {
            "id": "licuadora",
            "name": "Licuadora Admiral",
            "current_bid": 22.00,
            "last_bidder": "Monto Inicial",
            "time_left": 600, # 10 minutos iniciales
            "image": "https://images.unsplash.com/photo-1578643463396-0997cb5328c1?auto=format&fit=crop&w=300&q=80"
        },
        "speaker": {
            "id": "speaker",
            "name": "Corneta Damasco Sound",
            "current_bid": 15.00,
            "last_bidder": "Monto Inicial",
            "time_left": 330, # 5m 30s iniciales
            "image": "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?auto=format&fit=crop&w=300&q=80"
        },
        "coffee": {
            "id": "coffee",
            "name": "Cafetera Digital",
            "current_bid": 35.00,
            "last_bidder": "Monto Inicial",
            "time_left": 765, # 12m 45s iniciales
            "image": "https://images.unsplash.com/photo-1517256064527-09c53b2d0bc6?auto=format&fit=crop&w=300&q=80"
        }
    },
    "lock": asyncio.Lock()
}

# --- Modelos de Pydantic para Tipado y Documentación ---

class StatusResponse(BaseModel):
    status: str
    message: str
    timestamp: str

class ProductDetail(BaseModel):
    id: str
    name: str
    price: float
    category: str
    description: str

class ComboResponse(BaseModel):
    original_price: float
    required_to_activate_credit: float
    amount_needed: float
    credit_activated: bool
    suggested_product: Optional[ProductDetail] = None

class BidRequest(BaseModel):
    product_id: str = Field(..., description="ID de la subasta a la cual ofertar ('licuadora', 'speaker' o 'coffee')")
    bidder_name: Optional[str] = Field("Tú (Ejecutivo Sinergy)", description="Nombre del postor que realiza la puja")
    bid_increment: Optional[float] = Field(2.0, description="Incremento de la puja (por defecto $2.00)")

class SubastaDetail(BaseModel):
    id: str
    name: str
    current_bid: float
    last_bidder: str
    time_left: int
    image: str

# --- Tareas en Segundo Plano ---
# Hilo de simulación asíncrono que disminuye los contadores de tiempo en el servidor cada segundo
async def decrement_timers_loop():
    while True:
        await asyncio.sleep(1)
        async with state["lock"]:
            for key in state["subastas"]:
                if state["subastas"][key]["time_left"] > 0:
                    state["subastas"][key]["time_left"] -= 1

@app.on_event("startup")
async def startup_event():
    # Iniciamos el bucle del temporizador al arrancar el servidor
    asyncio.create_task(decrement_timers_loop())

# --- Rutas de Interfaz SPA / Rutas Limpias ---

@app.get("/chat", include_in_schema=False)
async def get_chat_page():
    """Sirve la página de chat de postventa IA."""
    return FileResponse("frontend/chat.html")

@app.get("/scanner", include_in_schema=False)
async def get_scanner_page():
    """Sirve la página del escáner de realidad aumentada."""
    return FileResponse("frontend/scanner.html")

@app.get("/carrito", include_in_schema=False)
async def get_carrito_page():
    """Sirve la página del simulador financiero de compras a crédito."""
    return FileResponse("frontend/carrito.html")

@app.get("/subasta", include_in_schema=False)
async def get_subasta_page():
    """Sirve la página del portal de subastas concurrentes."""
    return FileResponse("frontend/subasta.html")

@app.get("/pago-express", include_in_schema=False)
async def get_pago_express_page():
    """Sirve la página de la lámina comparativa de Pago Express R4."""
    return FileResponse("frontend/pago_express.html")

@app.get("/eco-service", include_in_schema=False)
async def get_eco_service_page():
    """Sirve la página del flujo automatizado de servicio técnico ecológico."""
    return FileResponse("frontend/eco_service.html")


# --- Endpoints de la API Backend ---

@app.get("/api/r4/token", tags=["Pago Express R4"])
async def get_r4_token():
    """
    Genera un token de seguridad efímero firmado por la pasarela R4
    para autorizar la transacción biométrica en la aplicación de Damasco.
    """
    import uuid
    import time
    return {
        "status": "success",
        "token": f"r4_tok_{uuid.uuid4().hex[:16]}",
        "expires_in": 300,
        "timestamp": int(time.time()),
        "client_ip": "127.0.0.1",
        "signature": "sha256/damasco-r4-secure-gateway-signature-2026"
    }

@app.get("/", response_model=StatusResponse, tags=["General"])
async def read_root():
    """Retorna el estado de conexión online del servidor backend de Damasco."""
    return StatusResponse(
        status="online",
        message="Servidor del MVP de la Corporación Damasco activo y operando correctamente.",
        timestamp=datetime.utcnow().isoformat() + "Z"
    )

@app.get("/api/combos", response_model=ComboResponse, tags=["Combos Financieros"])
async def get_combo_suggestion(
    current_price: float = Query(
        ...,
        description="Precio del artículo principal en el carrito (ej. 85.0 para simular el teléfono)",
        ge=0.0
    )
):
    """
    Recibe el precio actual y calcula la diferencia necesaria para llegar a los $100.00.
    Si el precio es exactamente 85.00, simula y sugiere el producto estancado de $15.00.
    """
    target = 100.0
    
    if abs(current_price - 85.0) < 1e-9:
        needed = 15.0
    else:
        needed = max(0.0, target - current_price)
        
    credit_activated = (current_price + needed) >= target
    
    suggested_product = None
    if needed > 0.0:
        suggested_product = ProductDetail(
            id="prod_estancado_15" if needed == 15.0 else f"prod_completacion_{int(needed)}",
            name="Audífonos Damasco SoundLite" if needed == 15.0 else "Accesorio de Completación Damasco",
            price=needed,
            category="Productos Estancados",
            description=f"Agrega este artículo de ${needed:.2f} para activar tu línea de crédito instantánea al llegar a $100."
        )
        
    return ComboResponse(
        original_price=current_price,
        required_to_activate_credit=target,
        amount_needed=needed,
        credit_activated=credit_activated,
        suggested_product=suggested_product
    )

@app.get("/api/subasta", response_model=Dict[str, SubastaDetail], tags=["Subastas en Vivo"])
async def get_all_subastas():
    """Retorna el estado actual de las 3 subastas concurrentes en paralelo."""
    async with state["lock"]:
        return state["subastas"]

@app.post("/api/subasta", response_model=SubastaDetail, tags=["Subastas en Vivo"])
async def place_subasta_bid(
    request_data: BidRequest,
    product_id: Optional[str] = Query(None, description="Alternativa para enviar el ID del producto vía Query")
):
    """
    Incrementa de forma concurrente la puja de un producto específico en la cantidad especificada.
    Protegido con un candado asíncrono para garantizar consistencia.
    """
    p_id = product_id or request_data.product_id
    
    async with state["lock"]:
        if p_id not in state["subastas"]:
            raise HTTPException(status_code=404, detail="Subasta de producto no encontrada")
            
        subasta = state["subastas"][p_id]
        if subasta["time_left"] <= 0:
            raise HTTPException(status_code=400, detail="La subasta ya ha finalizado")
            
        increment = request_data.bid_increment if request_data.bid_increment is not None else 2.0
        subasta["current_bid"] += increment
        subasta["last_bidder"] = request_data.bidder_name or "Tú (Ejecutivo Sinergy)"
        
        return subasta

@app.post("/api/subasta/reset", response_model=Dict[str, SubastaDetail], tags=["Subastas en Vivo"])
async def reset_all_subastas():
    """Reinicia el valor de todas las subastas a sus valores base de demostración."""
    async with state["lock"]:
        state["subastas"]["licuadora"]["current_bid"] = 22.00
        state["subastas"]["licuadora"]["last_bidder"] = "Monto Inicial"
        state["subastas"]["licuadora"]["time_left"] = 600
        
        state["subastas"]["speaker"]["current_bid"] = 15.00
        state["subastas"]["speaker"]["last_bidder"] = "Monto Inicial"
        state["subastas"]["speaker"]["time_left"] = 330
        
        state["subastas"]["coffee"]["current_bid"] = 35.00
        state["subastas"]["coffee"]["last_bidder"] = "Monto Inicial"
        state["subastas"]["coffee"]["time_left"] = 765
        
        return state["subastas"]

# Montamos la carpeta frontend para servir archivos estáticos (HTML, JS, CSS, Imágenes)
app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend")
