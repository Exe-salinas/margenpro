"""Contenido educativo sobre precios, márgenes y descuentos."""

import streamlit as st


def informacion_precio_venta():
    """Muestra información educativa sobre precios de venta."""
    st.subheader(
        ":material/school: Aprendé a calcular tus precios",
        text_alignment="center"
    )

    st.markdown(
        "Entendé cómo calcular tus precios y conocé cuánto ganás "
        "realmente con cada venta.",
        text_alignment="center"
    )

    with st.expander("¿Cómo calculo el precio de venta de mi producto?"):
        st.markdown("""
            Primero necesitás saber cuánto te cuesta el producto
            y qué margen de ganancia querés obtener.

            Por ejemplo, si comprás un producto a $10.000 y querés
            tener un margen del 30 %, deberías venderlo a $14.285,71.

            De esa venta, recuperás los $10.000 que invertiste
            y te quedan $4.285,71 de ganancia sobre el costo.
        """)

    with st.expander("¿Qué diferencia hay entre margen y markup?"):
        st.markdown("""
            Aunque parezcan lo mismo, son dos formas diferentes
            de calcular tu ganancia.

            **Margen:** es el porcentaje del precio de venta
            que te queda después de recuperar el costo.

            **Markup:** es el porcentaje que le sumás al costo
            del producto.

            Por ejemplo, si un producto te cuesta $10.000:

            - Con un margen del 30 %, lo vendés a $14.285,71.
            - Con un markup del 30 %, lo vendés a $13.000.

            Como ves, no obtenés la misma ganancia.
        """)

    with st.expander("¿Por qué no alcanza con sumarle un porcentaje al costo?"):
        st.markdown("""
            Si un producto te cuesta $10.000 y le sumás un 30 %,
            lo vendés a $13.000.

            Te quedan $3.000 de ganancia sobre el costo, pero esos
            $3.000 representan solamente el 23,08 % del precio de venta.

            Por eso, sumar un 30 % al costo no es lo mismo
            que obtener un margen del 30 %.
        """)

    with st.expander("¿Qué margen de ganancia me conviene usar?"):
        st.markdown("""
            No existe un porcentaje ideal para todos los negocios.

            Tené en cuenta cuánto te cuesta el producto,
            tus gastos, las comisiones y los precios de la competencia.

            Lo importante es que el precio te permita recuperar
            lo que invertiste, cubrir tus gastos y ganar plata.
        """)

def informacion_descuento():
    """Muestra información educativa sobre descuentos y promociones."""
    st.subheader(
        ":material/school: Aprendé a crear mejores ofertas",
        text_alignment="center"
    )

    st.markdown(
        "Aprendé a ofrecer descuentos atractivos sin perder "
        "de vista las ganancias de tu negocio.",
        text_alignment="center"
    )

    with st.expander("¿Cómo calculo el descuento de un producto?"):
        st.markdown("""
            Supongamos que vendés un producto a $80.000
            y querés ofrecer un 15 % de descuento.

            Multiplicás $80.000 por 15 y dividís el resultado
            por 100.

            Tu cliente ahorra $12.000 y termina pagando $68.000.

            Con nuestra calculadora no necesitás hacer estas
            cuentas manualmente.
        """)

    with st.expander("¿Cuánto descuento puedo ofrecer sin perder plata?"):
        st.markdown("""
            Antes de hacer una oferta, necesitás saber cuánto
            te cuesta realmente vender el producto.

            Por ejemplo, si te cuesta $30.000 y lo vendés a $50.000,
            tenés una diferencia de $20.000.

            Si ofrecés un descuento del 40 %, el precio final
            será de $30.000 y solamente recuperarás el costo del producto.

            Si además tenés comisiones, impuestos u otros gastos,
            podrías perder plata.

            Por eso es importante conocer todos tus costos
            antes de hacer una promoción.
        """)

    with st.expander("¿Un 20 % de descuento más un 10 % es igual a un 30 %?"):
        st.markdown("""
            No, porque el segundo descuento se aplica sobre
            el precio que ya tiene el primer descuento.

            Por ejemplo, en un producto de $100.000:

            - Aplicás un 20 % y queda en $80.000.
            - Aplicás otro 10 % y queda en $72.000.

            En total, el descuento es del 28 % y no del 30 %.
        """)

    with st.expander("¿Qué diferencia hay entre descuento y ahorro?"):
        st.markdown("""
            El descuento es el porcentaje que le restás al precio.
            El ahorro es la cantidad de plata que tu cliente
            deja de pagar.

            Por ejemplo, si un producto cuesta $10.000
            y ofrecés un 15 % de descuento:

            - Descuento: 15 %.
            - Ahorro: $1.500.
            - Precio final: $8.500.
        """)