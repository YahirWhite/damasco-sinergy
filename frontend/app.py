import streamlit as st
import requests

# Configuración de página de Streamlit
st.set_page_config(
    page_title="Damasco Sinergy MVP",
    page_icon="⚡",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Estilos CSS personalizados para una estética oscura y premium
st.markdown(
    """
    <style>
    /* Estilo del contenedor principal */
    .stApp {
        background: radial-gradient(circle at top right, #1E232E 0%, #0D0F12 100%);
    }
    
    /* Títulos y Subtítulos */
    .main-title {
        font-family: 'Outfit', 'Inter', sans-serif;
        font-weight: 800;
        color: #FF9900;
        text-align: center;
        margin-bottom: 5px;
        text-shadow: 0px 4px 10px rgba(255, 153, 0, 0.2);
    }
    .main-subtitle {
        color: #A0AAB2;
        text-align: center;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    
    /* Estilo de Tarjetas Premium */
    .premium-card {
        background-color: #1E232E;
        border: 1px solid #2E374A;
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        margin-bottom: 1.5rem;
    }
    
    /* Estilo de Tabs de Navegación */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: rgba(30, 35, 46, 0.5);
        padding: 8px;
        border-radius: 10px;
        border: 1px solid #2E374A;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: transparent;
        border-radius: 8px;
        color: #A0AAB2;
        font-weight: bold;
        transition: all 0.3s ease;
        padding: 10px 16px;
    }
    .stTabs [data-baseweb="tab"]:hover {
        color: #FF9900;
        background-color: rgba(255, 153, 0, 0.05);
    }
    .stTabs [aria-selected="true"] {
        background-color: #FF9900 !important;
        color: #0D0F12 !important;
        box-shadow: 0 4px 12px rgba(255, 153, 0, 0.3);
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Cabecera Premium
st.markdown("<h1 class='main-title'>DAMASCO SINERGY ⚡</h1>", unsafe_allow_html=True)
st.markdown("<p class='main-subtitle'>Portal MVP de Experiencia y Financiamiento al Consumidor</p>", unsafe_allow_html=True)

# Inicializar las pestañas para los módulos
tab1, tab2, tab3, tab4 = st.tabs([
    "💬 Postventa IA", 
    "📷 Escáner AR", 
    "⚡ Combo Financiero", 
    "🔨 Subastas Open Box"
])

# URLs de la API del Backend (Puerto 8000)
BACKEND_BASE = "http://localhost:8000"
API_COMBOS = f"{BACKEND_BASE}/api/combos"
API_SUBASTA = f"{BACKEND_BASE}/api/subasta"


# =====================================================================
# 1) MÓDULO: 💬 Postventa IA
# =====================================================================
with tab1:
    st.subheader("Asistencia de Postventa Damasco")
    st.write("Nuestro asistente inteligente está listo para ayudarte con tu nueva compra.")
    
    # Inicializar el historial de chat si no existe en la sesión
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = [
            {
                "role": "assistant", 
                "content": "¡Hola! Muchísimas gracias por tu compra del **Smart TV Damasco de 43\"** 📺. Nos alegra tenerte en la familia Damasco. Si tienes dudas sobre si el equipo cabrá adecuadamente en tu espacio, te sugiero usar nuestro **Escáner AR** (disponible en la pestaña de arriba) para visualizar sus dimensiones antes de abrirlo. ¿En qué más puedo ayudarte hoy?"
            }
        ]
        
    # Mostrar el historial del chat
    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            
    # Entrada de mensajes del usuario
    if user_input := st.chat_input("Escribe aquí tu consulta..."):
        # Agregar mensaje del usuario
        st.session_state.chat_history.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)
            
        # Generar respuesta simulada basada en palabras clave
        user_input_lower = user_input.lower()
        if any(w in user_input_lower for w in ["medida", "espacio", "cabe", "dimension", "tamaño"]):
            bot_reply = "El **Smart TV Damasco de 43\"** tiene unas medidas físicas aproximadas de **97 cm de ancho x 56 cm de alto** (sin contar la base). Te sugerimos calibrar tu espacio usando la cámara en la pestaña **Escáner AR** para proyectarlo en tiempo real."
        elif any(w in user_input_lower for w in ["credito", "cashea", "financiar", "cuota"]):
            bot_reply = "Para habilitar las opciones de financiamiento con Cashea, recuerda que tu carrito debe tener un valor mínimo de **$100.00**. Puedes simular la completación del total en la pestaña **Combo Financiero** de este portal."
        elif any(w in user_input_lower for w in ["subasta", "puja", "oferta", "open box"]):
            bot_reply = "¡Tenemos subastas Open Box activas! En la pestaña **Subastas Open Box** podrás ofertar por productos de exhibición y cajas abiertas a precios increíbles con incrementos de $2."
        else:
            bot_reply = "¡Excelente pregunta! Recuerda que cuentas con soporte técnico oficial y 1 año de garantía en tu **Smart TV Damasco de 43\"**. Si requieres apoyo adicional para instalación o configuraciones, no dudes en decírmelo."
            
        # Agregar respuesta del bot
        st.session_state.chat_history.append({"role": "assistant", "content": bot_reply})
        with st.chat_message("assistant"):
            st.markdown(bot_reply)


# =====================================================================
# 2) MÓDULO: 📷 Escáner AR
# =====================================================================
with tab2:
    st.subheader("Calibrador de Espacio en Realidad Aumentada")
    st.info("Utiliza la cámara para escanear la ubicación donde quieres instalar tu TV y verificar la compatibilidad de espacio.")
    
    # Entrada de cámara
    camera_img = st.camera_input("Encuadra el lugar donde colocarás la TV:")
    
    if camera_img is not None:
        st.success("¡Espacio capturado con éxito! Realizando calibración AR...")
        
        # Simulación premium de proyección de medidas
        st.markdown(
            """
            <div style="border: 2px dashed #FF9900; background-color: rgba(255, 153, 0, 0.08); padding: 1.5rem; border-radius: 12px; margin-top: 15px; text-align: center; border-image: initial;">
                <h4 style="color: #FF9900; margin-top: 0; margin-bottom: 10px;">📺 Proyección: Smart TV Damasco 43"</h4>
                <div style="display: inline-block; background-color: #0D0F12; padding: 10px 20px; border-radius: 8px; border: 1px solid #2E374A; margin-bottom: 12px;">
                    <span style="font-size: 1.2rem; font-weight: bold; color: #F8F9FA;">97 cm</span> <span style="color: #A0AAB2;">(Ancho)</span> 
                    <span style="color: #FF9900; font-weight: bold; margin: 0 10px;">×</span> 
                    <span style="font-size: 1.2rem; font-weight: bold; color: #F8F9FA;">56 cm</span> <span style="color: #A0AAB2;">(Alto)</span>
                </div>
                <p style="font-size: 0.95rem; color: #E2E8F0; margin: 5px 0 15px 0;">
                    El área escaneada posee espacio suficiente. Se recomienda dejar al menos 5 cm libres a los lados para ventilación.
                </p>
                <span style="background-color: #2E7D32; color: #FFFFFF; padding: 6px 12px; border-radius: 6px; font-size: 0.85rem; font-weight: bold; letter-spacing: 0.5px;">
                    ✓ ESPACIO COMPATIBLE
                </span>
            </div>
            """,
            unsafe_allow_html=True
        )


# =====================================================================
# 3) MÓDULO: ⚡ Combo Financiero
# =====================================================================
with tab3:
    st.subheader("Simulador de Combos Financieros")
    st.write("La opción de crédito se activa automáticamente al alcanzar un monto mínimo de **$100.00** en el carrito.")
    
    # Slider interactivo para simular el precio actual
    current_cart_price = st.slider(
        "Monto de tu artículo en el carrito ($)", 
        min_value=10.0, 
        max_value=150.0, 
        value=85.0, 
        step=5.0,
        help="Arrastra para ajustar el valor del carrito y ver cómo reacciona el backend."
    )
    
    # Realizar consulta al backend
    try:
        response = requests.get(API_COMBOS, params={"current_price": current_cart_price})
        if response.status_code == 200:
            data = response.json()
            
            # Mostrar métricas del carrito
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Total de tu Carrito", f"${data['original_price']:.2f}")
                st.metric("Faltante para Crédito", f"${data['amount_needed']:.2f}")
            with col2:
                st.metric("Umbral Requerido", f"${data['required_to_activate_credit']:.2f}")
                if data['credit_activated'] and data['amount_needed'] == 0:
                    st.success("🎉 ¡Excelente! Tu carrito ha calificado para financiamiento a crédito.")
                else:
                    st.warning("⚠️ Tu carrito aún no alcanza el monto mínimo para crédito.")
            
            # Mostrar producto sugerido para autocompletar si existe faltante
            if data['suggested_product']:
                prod = data['suggested_product']
                st.markdown("### 🎁 Sugerencia para activar el crédito")
                
                st.markdown(
                    f"""
                    <div style="background-color: #1E232E; border-left: 5px solid #FF9900; padding: 1.2rem; border-radius: 8px; margin-bottom: 1.5rem; border-top: 1px solid #2E374A; border-bottom: 1px solid #2E374A; border-right: 1px solid #2E374A;">
                        <h4 style="color: #FF9900; margin: 0 0 5px 0;">{prod['name']}</h4>
                        <p style="margin: 0 0 8px 0; font-size: 1.05rem;"><strong>Precio Recomendado:</strong> ${prod['price']:.2f}</p>
                        <p style="font-size: 0.9rem; color: #A0AAB2; margin: 0;">{prod['description']}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                
                if st.button("🛒 Agregar Producto Sugerido y Habilitar Crédito", use_container_width=True):
                    st.success(f"¡{prod['name']} ha sido agregado! Tu carrito ahora suma $100.00.")
                    st.info("Línea de crédito activada correctamente.")
                    st.session_state.combo_forced = True
                    
            # Botón de simulación de Cashea
            st.markdown("---")
            st.markdown("### Simulación de Financiamiento")
            
            # Deshabilitar visualmente o advertir si el monto del carrito es menor a 100
            if current_cart_price < 100.0 and not st.session_state.get("combo_forced", False):
                st.info("ℹ️ Para activar el financiamiento especial de 12 cuotas de Cashea, completa los $100 con el producto sugerido o ajusta el carrito.")
            
            if st.button("⚡ Activar 12 Cuotas Sin Interés con Cashea", use_container_width=True):
                if current_cart_price >= 100.0 or st.session_state.get("combo_forced", False):
                    st.success("¡Plan Cashea Activado! Inicial del 40% y 12 cuotas quincenales sin interés procesadas.")
                    # Reiniciar estado para simulaciones futuras
                    st.session_state.combo_forced = False
                else:
                    st.error("No se puede activar el financiamiento. El total del carrito debe ser igual o superior a $100.00.")
                    
        else:
            st.error("No se pudo obtener una respuesta válida del backend.")
    except requests.exceptions.ConnectionError:
        st.error(f"Fallo de conexión. Por favor, asegúrate de que el servidor FastAPI esté corriendo en {BACKEND_BASE}.")


# =====================================================================
# 4) MÓDULO: 🔨 Subastas Open Box
# =====================================================================
with tab4:
    st.subheader("Subasta en Vivo: Productos Open Box")
    st.write("Participa en tiempo real por artículos de exhibición certificados con garantía Damasco.")
    
    # Realizar consulta al backend para el estado de la subasta
    try:
        response = requests.get(API_SUBASTA)
        if response.status_code == 200:
            subasta_data = response.json()
            if isinstance(subasta_data, dict) and "licuadora" in subasta_data:
                licuadora_info = subasta_data["licuadora"]
            else:
                licuadora_info = subasta_data
            
            current_bid = licuadora_info.get("current_bid", 22.0)
            min_next_bid = current_bid + 2.0
            
            # Tarjeta de Producto Premium para la Licuadora Admiral
            st.markdown(
                f"""
                <div style="background-color: #1E232E; border-radius: 12px; padding: 1.5rem; text-align: center; border: 1px solid #2E374A; box-shadow: 0 4px 20px rgba(0,0,0,0.3); margin-bottom: 20px;">
                    <span style="background-color: #E65100; color: white; padding: 4px 10px; border-radius: 6px; font-size: 0.8rem; font-weight: bold; text-transform: uppercase; letter-spacing: 0.5px;">
                        Open Box
                    </span>
                    <h3 style="color: #F8F9FA; margin-top: 15px; margin-bottom: 5px;">Licuadora Admiral de 3 Velocidades</h3>
                    <p style="color: #A0AAB2; font-size: 0.9rem; margin-bottom: 15px;">Modelo: AD-BL120 | Condición: Excelente (Caja Abierta)</p>
                    <div style="background-color: #0D0F12; border-radius: 8px; padding: 1rem; margin: 15px auto; max-width: 250px; border: 1px solid #2E374A;">
                        <span style="color: #A0AAB2; font-size: 0.85rem; display: block; text-transform: uppercase; letter-spacing: 0.5px;">Oferta Actual</span>
                        <span style="font-size: 2.2rem; font-weight: bold; color: #FF9900;">${current_bid:.2f}</span>
                    </div>
                    <p style="color: #F8F9FA; font-size: 0.95rem;">Monto mínimo sugerido para la siguiente oferta: <strong>${min_next_bid:.2f}</strong></p>
                </div>
                """,
                unsafe_allow_html=True
            )
            
            col_puja, col_reset = st.columns(2)
            
            with col_puja:
                if st.button("🔨 Ofertar +$2.00", use_container_width=True):
                    post_res = requests.post(API_SUBASTA, json={"product_id": "licuadora", "bidder_name": "Tú (Streamlit App)", "bid_increment": 2.0})
                    if post_res.status_code == 200:
                        st.toast("¡Puja registrada exitosamente!", icon="🎉")
                        st.rerun()
                    else:
                        st.error("Error al registrar tu puja en el servidor.")
                        
            with col_reset:
                if st.button("🔄 Reiniciar Subasta ($22.00)", use_container_width=True):
                    reset_res = requests.post(f"{API_SUBASTA}/reset")
                    if reset_res.status_code == 200:
                        st.toast("Subasta reiniciada al precio base.", icon="🔄")
                        st.rerun()
                    else:
                        st.error("Error al reiniciar la subasta en el servidor.")
                        
        else:
            st.error("No se pudo obtener información de la subasta desde el backend.")
            
    except requests.exceptions.ConnectionError:
        st.error(f"Fallo de conexión. Por favor, asegúrate de que el servidor FastAPI esté corriendo en {BACKEND_BASE}.")
