"""Aplicación principal de MargenPro."""
# 1.Librerias estándar de Python
from pathlib import Path
# 2. Librerías externas (instaladas mediante pip)
import streamlit as st
# 3. Módulos propios del proyecto
from calculos import (calcular_descuento,calcular_ganancia,calcular_margen_real,calcular_markup,calcular_markup_real,calcular_precio_venta, calcular_valor_descuento)
from formatos import formatear_moneda
from informacion import informacion_precio_venta, informacion_descuento

BASE_DIR = Path(__file__).parent

st.set_page_config(
    page_title="MargenPro | Calculá tus precios",
    page_icon=str(BASE_DIR / "assets" / "icono.png"),
    layout="wide",
    initial_sidebar_state="expanded"
    
    )

st.html(BASE_DIR / "styles.css")


def opcion_precio_venta():
    """Muestra la calculadora de precios de venta por margen o markup."""
    
    precio_venta = None
    ganancia_unidad = None
    margen_real = None
    markup_real = None
    porcentaje = None

    with st.container(border=True, key="panel_precio"):
        st.header(":material/payments: Precio de venta")
        st.subheader("Empecemos a calcular")
        st.write("Contanos cuánto te cuesta tu producto y cuánto querés ganar. Nosotros hacemos las cuentas.")

        with st.container(border=True, key="contenedor_precio"):
            
            col_costo, col_metodo, col_porcentaje = st.columns(3)

            with col_costo:
                costo_producto = st.number_input(
                    "Costo del producto (ARS)", 
                    key="costo_producto",
                    min_value=0.01, 
                    step=100.0 , 
                    value=None,
                    placeholder="0",
                    format="%g", 
                    help="Lo que pagas al proveedor o lo que te cuesta producirlo, por unidad."
                )
            with col_metodo:
                metodo_calculo = st.segmented_control(
                    "Método de cálculo",
                    ["Margen", "Markup"],
                    default="Margen",
                    key="metodo_calculo"
                )
            with col_porcentaje:
                if metodo_calculo == "Margen":
                    porcentaje = st.number_input(
                        "Margen que quieres ganar", 
                        key="margen_ganancia",  
                        min_value=0.0, 
                        step=1.0, 
                        value=None,
                        placeholder="25", 
                        format="%g",
                        help="Porcentaje del precio de venta que te queda como ganancia. Menor a 100 %."
                    )
                elif metodo_calculo == "Markup":
                    porcentaje = st.number_input(
                        "Porcentaje que le sumas al costo", 
                        key="markup",
                        min_value=0.0, 
                        step=1.0, 
                        value=None, 
                        placeholder="25", 
                        format="%g", 
                        help="Markup sobre el costo. Puede ser mayor a 100 %: un 100 % duplica el costo."
                    )

            calcular = st.button(":material/calculate: Calcular", type="primary", use_container_width=True,)

            if calcular:
                if costo_producto is None or porcentaje is None:
                    st.error("Completá todos los campos para calcular", icon=":material/error:")
                elif costo_producto <= 0:
                    st.error("El costo del producto debe ser mayor a cero", icon=":material/error:")
                elif metodo_calculo == "Margen" and porcentaje >= 100:
                    st.error("El margen de ganancia debe ser menor al 100%", icon=":material/error:")
                else:
                    if metodo_calculo == "Margen":
                        precio_venta = calcular_precio_venta(costo_producto, porcentaje)
                    elif metodo_calculo == "Markup":
                        precio_venta = calcular_markup(costo_producto, porcentaje)

                    if precio_venta is not None:
                        ganancia_unidad = calcular_ganancia(precio_venta, costo_producto)
                        margen_real = calcular_margen_real(ganancia_unidad, precio_venta)
                        markup_real = calcular_markup_real(ganancia_unidad, costo_producto)

            
            st.subheader(":material/analytics: Resultados de la calculadora")

            precio_mostrar = formatear_moneda(precio_venta) if precio_venta is not None else "—"
            ganancia_mostrar = formatear_moneda(ganancia_unidad) if ganancia_unidad is not None else "—"
            margen_mostrar = f"{round(margen_real, 2):g} %" if margen_real is not None else "—"
            markup_mostrar = f"{round(markup_real, 2):g} %" if markup_real is not None else "—"

            with st.container(key="panel_resultados_precios"):
                col_precio, col_ganancia, col_margen, col_markup = st.columns(4)
                with col_precio:
                    st.metric(
                        label="Precio de venta",
                        value=precio_mostrar,
                        height="stretch",
                        border=True,
                        help="Precio final al que debés vender tu producto."
                    )
                with col_ganancia:
                    st.metric(
                        label="Ganancia",
                        value=ganancia_mostrar,
                        height="stretch",
                        border=True,
                        help="Diferencia entre el precio de venta y el costo ingresado."
                    )
                with col_margen:
                    st.metric(
                        label="Margen",
                        value=margen_mostrar, 
                        height="stretch", 
                        border=True, 
                        help="Porcentaje del precio final que representa la ganancia."
                    )
                with col_markup:
                    st.metric(
                        label="Markup", 
                        value=markup_mostrar, 
                        height="stretch", 
                        border=True, 
                        help="Porcentaje de ganancia respecto al costo."
                    )


def opcion_descuento():
    """Muestra la calculadora de descuentos y ahorro del cliente."""

    # Inicialización de variables
    precio_final = None
    valor_descuento = None
    # Encabezado
    with st.container(border=True, key="panel_descuento"):
        st.header(":material/sell: Descuentos")
        st.subheader("Creemos tu próxima oferta")
        st.write("Contanos cuánto cuesta tu producto y qué descuento querés aplicar. Nosotros hacemos las cuentas.")
    # Entrada de datos
        with st.container(border=True, key="contenedor_descuento"):

            col_precio, col_descuento = st.columns(2)
            
            with col_precio:
                precio_venta = st.number_input("Precio de venta (ARS)", key="precio_descuento", min_value=0.01, step=1.0, value=None, placeholder="0", format="%g", help="El precio normal del producto, antes del descuento.")
            with col_descuento:
                descuento = st.number_input("Descuento (%)", key="porcentaje_descuento", min_value=0.0, step=1.0, value=None, placeholder="30", format="%g", help="Entre 0 y 100 %. Acepta decimales, como 12,5.")
        calcular_dto = st.button(":material/calculate: Calcular", type="primary", use_container_width=True, )
    # Validación de datos
        if calcular_dto:
            if precio_venta is None or descuento is None:
                st.error("Completá todos los campos para calcular", icon=":material/error:")
            elif precio_venta <= 0:
                st.error("El precio de venta debe ser mayor a cero", icon=":material/error:")
            elif descuento < 0 or descuento > 100:
                st.error("El descuento debe estar entre 0% y 100%", icon=":material/error:")
            else:
                precio_final = calcular_descuento(precio_venta, descuento)
                valor_descuento = calcular_valor_descuento(precio_venta, precio_final)
    # Cálculo de resultados
        st.subheader(":material/analytics: Resultados de la calculadora")
    
        precio_final_mostrar = (formatear_moneda(precio_final) if precio_final is not None else "—")
        valor_descuento_mostrar = (formatear_moneda(valor_descuento) if valor_descuento is not None else "—")
        descuento_mostrar = (f"{descuento:g} %" if precio_final is not None else "—")
    # Formato de resultados
        with st.container(key="panel_resultados_descuentos"):

            col_precio_final ,col_valor_descuento, col_descuento_aplicado = st.columns(3)

            with col_precio_final:
                st.metric(
                    label="Precio final",
                    value=precio_final_mostrar,
                    height="stretch",
                    border=True,
                    help="Lo que pagará tu cliente después del descuento."
                )

            with col_valor_descuento:
                st.metric(label="Valor del descuento", value=valor_descuento_mostrar, height="stretch", border=True, help="Cuánta plata ahorra tu cliente.")
            with col_descuento_aplicado:
                st.metric(label="Descuento aplicado", value=descuento_mostrar, height="stretch", border=True, help="Porcentaje de descuento sobre el precio original.")


def mostrar_encabezado():
    logo, navegacion = st.columns([1,2], vertical_alignment="center")

    with logo:
        with st.container(
            horizontal=True,
            horizontal_alignment="left",
            vertical_alignment="center",
            gap=None
        ):
            st.image(
                str(Path(__file__).parent / "assets" / "icono.png"),
                width=120
            )

            st.html("""
                <div class="marca">
                    <h2>Margen<span>Pro</span></h2>
                    <p>Calculadora de precios</p>
                </div>
            """)
    with navegacion:
        opcion = st.segmented_control(
                "Navegación",
                ["Precio de venta", "Descuentos"],
                default="Precio de venta",
                label_visibility="collapsed",
                format_func=lambda opcion: {
                "Precio de venta": ":material/calculate: Precio de venta",
                "Descuentos": ":material/sell: Descuentos"
                }[opcion]
            )
    st.divider()

    return opcion


def presentacion_precio_venta():
    """Muestra la presentación y las tarjetas de ejemplo de precios."""
    
    with st.container(horizontal=True,horizontal_alignment="center",vertical_alignment="center",gap="medium",key="presentacion"):

        st.html("""
        
            <div class="presentacion-texto">
                <div class="etiqueta-presentacion">
                    <span class="material-symbols-rounded">
                        trending_up
                    </span>
                    Herramientas para emprendedores
                </div>

                <h1 class="titulo-principal">
                    Calculá tus precios.<br><span class="texto-destacado">Potenciá tu negocio</span>
                </h1>
                <p class="descripcion">
                    Calculá el precio que de verdad te deja el margen que buscás.
                </p>
                <p class="descripcion">
                    Rápido. Simple. Preciso y lo mejor <span class = "texto-destacado-descripcion">gratis</span>.
                    </p>
            </div>
        """)
    st.html("""
    <div class="tarjetas-flotantes">

        <div class="tarjeta-flotante tarjeta-precio">
            <!-- SVG de precio de venta -->
            <span class="material-symbols-rounded icono-tarjeta">
                sell
            </span>
            <div class="contenido-tarjeta">
                <p>Precio de venta</p>
                <h3>$ 15.000</h3>
            </div>
        </div>

        <div class="tarjeta-flotante tarjeta-ganancia">
            <span class="material-symbols-rounded icono-tarjeta">
                payments
            </span>
            <div class="contenido-tarjeta">
                <p>Tu ganancia</p>
                <h3>+$ 5.000</h3>
            </div>
        </div>

        <div class="tarjeta-flotante tarjeta-margen">
            <span class="material-symbols-rounded icono-tarjeta">
                percent
            </span>
            <div class="contenido-tarjeta">
                <p>Margen real</p>
                <h3>33,33 %</h3>
            </div>
        </div>

    </div>      
    """)


def presentacion_descuento():
    """Muestra la presentación y las tarjetas de ejemplo de descuentos."""
    with st.container(horizontal=True, horizontal_alignment="center", vertical_alignment="center", gap="medium", key="presentacion"):
    
        st.html("""
        <div class="presentacion-texto">
            <div class="etiqueta-presentacion">
                <span class="material-symbols-rounded">
                sell
                </span>
                Herramientas para emprendedores
            </div>
            <h1 class="titulo-principal">
                Calculá tus Descuentos.<br><span class="texto-destacado">Creá mejores ofertas</span>
            </h1>
            <p class="descripcion">
                Conoce el precio final y cuánto ahorrarán tus clientes
            </p>
            <p class="descripcion">
                Rápido. Simple. Preciso y lo mejor <span class = "texto-destacado-descripcion">gratis</span>.
            </p>
        </div>
        """, width="content")
    st.html("""
    <div class="tarjetas-flotantes">
    
        <div class="tarjeta-flotante tarjeta-precio">
            <!-- SVG de precio de venta -->
            <span class="material-symbols-rounded icono-tarjeta">
                shopping_cart
            </span>
            <div class="contenido-tarjeta">
                <p>Precio final</p>
                <h3>$ 10.500</h3>
            </div>
        </div>

        <div class="tarjeta-flotante tarjeta-ganancia">
            <span class="material-symbols-rounded icono-tarjeta">
                savings
            </span>
            <div class="contenido-tarjeta">
                <p>Ahorro del cliente</p>
                <h3>+$ 4.500</h3>
            </div>
        </div>

        <div class="tarjeta-flotante tarjeta-margen">
            <span class="material-symbols-rounded icono-tarjeta">
                percent
            </span>
            <div class="contenido-tarjeta">
                <p>Descuento aplicado</p>
                <h3>30 %</h3>
            </div>
        </div>

    </div>      
    """)


def mostrar_footer():
    st.html("""
        <footer class="footer">
            <p class="footer-marca">ExeTech | Soluciones tecnológicas.</p>
            <p class="footer-autor">Desarrollado por Exequiel Salinas</p>
            <p class="footer-frase">Creando soluciones simples para problemas reales</p>
            <div class="footer-redes">
                <a href="https://wa.me/5492615791020?text=Hola%2C%20te%20conoc%C3%AD%20a%20trav%C3%A9s%20de%20MargenPro"
                target="_blank" rel="noopener noreferrer" class="link-wsp">
                <i class="fa-brands fa-whatsapp" aria-hidden="true"></i>
                    WhatsApp
                </a>
                <a href="https://www.instagram.com/exe_tech29/"
                target="_blank" rel="noopener noreferrer" class="link-instagram">
                <i class="fa-brands fa-instagram" aria-hidden="true"></i>
                    @exe_tech29
                </a>
            </div>
            <p class="footer-copyright">© 2026 ExeTech · MargenPro</p>
            
            
        </footer>
    """)

def main():
    """Coordina la navegación y las funcionalidades de MargenPro."""

    opcion = mostrar_encabezado()
    
    if opcion == "Precio de venta":
        presentacion_precio_venta() 
        opcion_precio_venta()

        st.divider()

        informacion_precio_venta()

    elif opcion == "Descuentos":
        presentacion_descuento()
        opcion_descuento()

        st.divider()

        informacion_descuento()

    mostrar_footer()


if __name__ == "__main__":
    main()