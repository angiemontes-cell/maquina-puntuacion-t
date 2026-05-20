import streamlit as st

st.set_page_config(page_title="Maquina de Puntuacion: Letra T", layout="wide")

st.title("La Maquina de Puntuacion: Reconociendo la letra T")
st.write(
    "Ajusta los pesos de cada pixel para intentar que las imagenes con forma de T "
    "obtengan puntuaciones altas, y las que no son T obtengan puntuaciones bajas."
)

# 1. DEFINICION DE IMAGENES BINARIAS
imagenes = {
    "T Clasica (Positivo)": [
        [1, 1, 1],
        [0, 1, 0],
        [0, 1, 0]
    ],
    "T Alta (Positivo)": [
        [1, 1, 1],
        [0, 1, 0],
        [0, 1, 1]
    ],
    "T Ancha (Positivo)": [
        [1, 1, 1],
        [1, 1, 1],
        [0, 1, 0]
    ],
    "Linea Horizontal (Negativo)": [
        [1, 1, 1],
        [0, 0, 0],
        [0, 0, 0]
    ],
    "Cruz / Mas (Negativo)": [
        [0, 1, 0],
        [1, 1, 1],
        [0, 1, 0]
    ],
    "Invertida / Flecha (Negativo)": [
        [0, 1, 0],
        [0, 1, 0],
        [1, 1, 1]
    ]
}

# 2. INTERFAZ: AJUSTE DE PESOS
st.sidebar.header("Matriz de Pesos")
st.sidebar.write("Modifica el peso de cada posicion:")

pesos = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

for i in range(3):
    cols_pesos = st.sidebar.columns(3)
    for j in range(3):
        pesos[i][j] = cols_pesos[j].slider(
            f"W [{i},{j}]", 
            min_value=-5, 
            max_value=5, 
            value=1 if i==0 or j==1 else -1,
            key=f"w_{i}_{j}"
        )

threshold = st.sidebar.slider("Umbral de decision (Threshold)", min_value=-10, max_value=20, value=3)

st.subheader("Matriz de Pesos Actual")
st.code(f"[\n  {pesos[0]},\n  {pesos[1]},\n  {pesos[2]}\n]", language="python")

st.markdown("---")

# 3. CALCULO DE PUNTAJES
st.subheader("Evaluacion de las Imagenes")
columnas_interfaz = st.columns(3)

for indice, (nombre, img) in enumerate(imagenes.items()):
    col = columnas_interfaz[indice % 3]
    
    with col:
        st.markdown(f"### {nombre}")
        
        grid_texto = ""
        puntaje_total = 0
        detalles_calculo = []
        
        for i in range(3):
            fila_texto = ""
            for j in range(3):
                pixel = img[i][j]
                peso = pesos[i][j]
                
                contribucion = pixel * peso
                puntaje_total += contribucion
                
                if pixel == 1:
                    fila_texto += f"[1](w:{peso}) "
                else:
                    fila_texto += f"[0](w:{peso}) "
                    
                if pixel == 1:
                    detalles_calculo.append(f"({pixel} x {peso})")
            grid_texto += fila_texto + "\n\n"
            
        st.write(grid_texto)
        st.write(f"**Calculo:** {' + '.join(detalles_calculo)} = **{puntaje_total}**")
        
        if puntaje_total >= threshold:
            st.success(f"Clasificado como T! (Puntaje >= {threshold})")
        else:
            st.error(f"NO es una T. (Puntaje < {threshold})")