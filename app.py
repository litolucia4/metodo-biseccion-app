import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import math
import pandas as pd

class MetodoBiseccion:
    def __init__(self):
        self.historial = []
        
    def f(self, x, funcion):
        """Evalúa la función matemática en un punto x"""
        try:
            expr = funcion.replace('^', '**').replace('sen', 'sin')
            return eval(expr, {'x': x, 'sin': math.sin, 'cos': math.cos, 
                             'tan': math.tan, 'exp': math.exp, 'log': math.log, 
                             'sqrt': math.sqrt, 'pi': math.pi, 'e': math.e})
        except Exception as e:
            raise ValueError(f"Error al evaluar la función: {e}")
    
    def biseccion(self, funcion, a, b, tolerancia, max_iteraciones):
        self.historial = []
        
        fa = self.f(a, funcion)
        fb = self.f(b, funcion)
        
        if fa * fb >= 0:
            raise ValueError("No se cumple el Teorema de Bolzano: f(a)*f(b) debe ser < 0")
        
        iteracion = 0
        error = abs(b - a)
        
        while error > tolerancia and iteracion < max_iteraciones:
            c = (a + b) / 2
            fc = self.f(c, funcion)
            
            info_iteracion = {
                'iteracion': iteracion + 1,
                'a': a,
                'b': b,
                'c': c,
                'f(a)': fa,
                'f(b)': fb,
                'f(c)': fc,
                'error': error
            }
            self.historial.append(info_iteracion)
            
            if abs(fc) < 1e-15:
                break
            
            if fa * fc < 0:
                b = c
                fb = fc
            else:
                a = c
                fa = fc
            
            error = abs(b - a)
            iteracion += 1
        
        resultado = {
            'raiz': c,
            'iteraciones': iteracion,
            'error_final': error,
            'f_raiz': fc,
            'convergio': error <= tolerancia
        }
        
        return resultado

class GraficadorFunciones:
    def __init__(self):
        pass
    
    def determinar_rango(self, funcion, a, b):
        margen = (b - a) * 0.5
        x_min = a - margen
        x_max = b + margen
        
        x_vals = np.linspace(x_min, x_max, 1000)
        y_vals = [self.f(x, funcion) for x in x_vals]
        
        y_min = min(y_vals)
        y_max = max(y_vals)
        y_min = min(y_min, -0.5)
        y_max = max(y_max, 0.5)
        
        return x_min, x_max, y_min, y_max
    
    def f(self, x, funcion):
        try:
            expr = funcion.replace('^', '**').replace('sen', 'sin')
            return eval(expr, {'x': x, 'sin': math.sin, 'cos': math.cos, 
                             'tan': math.tan, 'exp': math.exp, 'log': math.log, 
                             'sqrt': math.sqrt, 'pi': math.pi, 'e': math.e})
        except:
            return 0
    
    def graficar_funcion(self, funcion, a, b, raiz=None, historial=None):
        fig, ax = plt.subplots(figsize=(10, 6))
        
        x_min, x_max, y_min, y_max = self.determinar_rango(funcion, a, b)
        x_vals = np.linspace(x_min, x_max, 1000)
        y_vals = [self.f(x, funcion) for x in x_vals]
        
        ax.plot(x_vals, y_vals, 'b-', linewidth=2, label=f'f(x) = {funcion}')
        ax.axhline(y=0, color='k', linestyle='-', alpha=0.3)
        ax.axvline(x=0, color='k', linestyle='-', alpha=0.3)
        ax.grid(True, alpha=0.3)
        
        ax.axvline(x=a, color='r', linestyle='--', alpha=0.7, label=f'a = {a:.4f}')
        ax.axvline(x=b, color='g', linestyle='--', alpha=0.7, label=f'b = {b:.4f}')
        
        if raiz is not None:
            ax.plot(raiz, self.f(raiz, funcion), 'ro', markersize=8, 
                   label=f'Raíz ≈ {raiz:.6f}')
        
        ax.set_xlabel('x')
        ax.set_ylabel('f(x)')
        ax.set_title('Gráfica de la Función y Proceso de Bisección')
        ax.legend()
        ax.set_xlim(x_min, x_max)
        ax.set_ylim(y_min, y_max)
        
        return fig

def mostrar_guia():
    """Muestra la guía de uso de la aplicación"""
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📖 Guía de Uso")
    
    guia = """
    ## 🔍 Método de Bisección - Guía de Uso
    
    ### 📝 Cómo usar la aplicación:
    
    1. **Ingresar la función**: Escribe tu función usando sintaxis de Python
       - Ejemplos: `x**2 - 4`, `sin(x) - x/2`, `exp(-x) - x`
       - Operadores: `+`, `-`, `*`, `/`, `**` (potencia)
       - Funciones: `sin`, `cos`, `tan`, `exp`, `log`, `sqrt`
    
    2. **Definir el intervalo [a, b]**: 
       - `a` y `b` deben cumplir f(a)*f(b) < 0
       - La raíz debe estar entre a y b
       - Puedes usar números o expresiones matemáticas
    
    3. **Establecer tolerancia**: 
       - Precisión deseada para la raíz
       - Valores típicos: 0.001, 0.0001, etc.
    
    4. **Hacer clic en 'Calcular Raíz'** para ejecutar el método
    
    ### 📊 Resultados obtenidos:
    
    - **Tabla de iteraciones**: Proceso completo del método
    - **Gráfica interactiva**: Visualización de la función y raíces
    - **Resultado final**: Raíz aproximada y métricas de convergencia
    
    ### ⚠️ Consideraciones importantes:
    
    - La función debe ser continua en [a, b]
    - Debe existir al menos una raíz en el intervalo
    - El método garantiza convergencia pero puede ser lento
    """
    
    with st.expander("📖 VER GUÍA COMPLETA", expanded=False):
        st.markdown(guia)

def mostrar_distincion():
    """Muestra la distinción con información de contacto"""
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 🏆 Distinción del Proyecto")
    
    distincion = """
    ## 🔬 Proyecto de Métodos Numéricos
    
    ### 👨‍💻 **AUTORES:**
    **Jhon Carlo Lucia Fong**  
    **Yair Ramos Cuellar**
    
    ### 📞 **Contacto**: 
    **+591 72927779** (Jhon Carlo)  
    **+591 73932543** (Yair Ramos)
    
    ### 🎓 **Institución:**
    Universidad Amazónica de Pando
    Carrera de Ingeniería en Sistemas
    Materia: Métodos Numéricos
    
    ### 🎯 **Objetivo del Proyecto**:
    Implementación del método de bisección para encontrar raíces de ecuaciones no lineales con interfaz web interactiva.
    
    ### 📚 **Características implementadas**:
    
    - ✅ Método de bisección completo
    - ✅ Interfaz web moderna con Streamlit
    - ✅ Visualización gráfica con matplotlib
    - ✅ Tabla de iteraciones detallada
    - ✅ Validación de entrada de datos
    - ✅ Manejo de errores robusto
    - ✅ Exportación de resultados
    - ✅ Documentación completa
    
    ### 🏅 **Firma de autenticidad**:
    Este proyecto fue desarrollado como parte de la materia de Métodos Numéricos de la Universidad Amazónica de Pando.
    
    ### 📅 **Fecha de entrega:**
    Noviembre 2024
    """
    
    with st.expander("🏆 VER DISTINCIÓN", expanded=False):
        st.markdown(distincion)

def evaluar_expresion(expresion, variable_name):
    """Evalúa una expresión matemática de forma segura"""
    try:
        # Diccionario seguro con funciones matemáticas
        math_dict = {
            'sin': math.sin, 'cos': math.cos, 'tan': math.tan,
            'exp': math.exp, 'log': math.log, 'sqrt': math.sqrt,
            'pi': math.pi, 'e': math.e,
            'abs': abs, 'round': round
        }
        
        # Reemplazar notaciones alternativas
        expr_limpia = expresion.replace('^', '**').replace('sen', 'sin')
        
        resultado = eval(expr_limpia, {'__builtins__': {}}, math_dict)
        return float(resultado)
    except Exception as e:
        raise ValueError(f"Error en {variable_name}: '{expresion}' - {e}")

def main():
    st.set_page_config(
        page_title="Método de Bisección",
        page_icon="🔬",
        layout="wide"
    )
    
    st.title("🔬 MÉTODO DE BISECCIÓN")
    
    # MOSTRAR GUÍA Y DISTINCIÓN EN SIDEBAR
    mostrar_guia()
    mostrar_distincion()
    
    metodo = MetodoBiseccion()
    graficador = GraficadorFunciones()
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        funcion = st.text_input(
            "Función f(x):",
            value="x**3 + 2*x**2 + 10*x - 20",
            help="Ejemplos: x**2-4, sin(x)-x/2, exp(-x)-x"
        )
        
    with col2:
        st.markdown("### ⚙️ Configuración del Intervalo")
        
        # Selector de tipo para a y b
        col_tipo_a, col_tipo_b = st.columns(2)
        
        with col_tipo_a:
            tipo_a = st.radio("Tipo de a:", ["Número", "Expresión"], horizontal=True, key="tipo_a")
            if tipo_a == "Número":
                a_val = st.number_input("Valor de a:", value=1.0, step=0.1, key="num_a")
                a = a_val
            else:
                a_expr = st.text_input("Expresión para a:", value="1", key="expr_a")
                try:
                    a = evaluar_expresion(a_expr, "a")
                    st.success(f"✅ a = {a:.6f}")
                except ValueError as e:
                    st.error(str(e))
                    a = None
        
        with col_tipo_b:
            tipo_b = st.radio("Tipo de b:", ["Número", "Expresión"], horizontal=True, key="tipo_b")
            if tipo_b == "Número":
                b_val = st.number_input("Valor de b:", value=2.0, step=0.1, key="num_b")
                b = b_val
            else:
                b_expr = st.text_input("Expresión para b:", value="2", key="expr_b")
                try:
                    b = evaluar_expresion(b_expr, "b")
                    st.success(f"✅ b = {b:.6f}")
                except ValueError as e:
                    st.error(str(e))
                    b = None
        
        # Ejemplos rápidos de expresiones
        st.markdown("**📚 Ejemplos de expresiones:**")
        ejemplos = st.columns(4)
        ejemplos_expresiones = [
            "pi", "e", "pi/2", "2*pi"
        ]
        nombres_ejemplos = ["π", "e", "π/2", "2π"]
        
        for i, (ej, nombre) in enumerate(zip(ejemplos_expresiones, nombres_ejemplos)):
            if ejemplos[i].button(nombre, key=f"ej_{i}"):
                if tipo_a == "Expresión":
                    st.session_state.expr_a = ej
                if tipo_b == "Expresión":
                    st.session_state.expr_b = ej
                st.experimental_rerun()
        
        tolerancia = st.number_input("Tolerancia:", value=0.001, min_value=1e-10, format="%.6f")
        max_iteraciones = st.slider("Iteraciones máx:", 10, 200, 100)
    
    # Mostrar información del intervalo actual
    if a is not None and b is not None:
        st.info(f"**Intervalo actual:** [a = {a:.6f}, b = {b:.6f}] - Ancho: {abs(b-a):.6f}")
    
    if st.button("🚀 Calcular Raíz", type="primary"):
        try:
            if a is None or b is None:
                st.error("❌ Los valores de a y b deben ser válidos")
                return
                
            if a >= b:
                st.error("❌ 'a' debe ser menor que 'b'")
                return
            
            with st.spinner('🔍 Calculando raíz...'):
                resultado = metodo.biseccion(funcion, a, b, tolerancia, max_iteraciones)
            
            tab1, tab2 = st.tabs(["📈 Gráfica", "📊 Resultados"])
            
            with tab1:
                st.markdown("### 📈 Visualización Gráfica")
                fig = graficador.graficar_funcion(funcion, a, b, resultado['raiz'], metodo.historial)
                st.pyplot(fig)
                
            with tab2:
                st.markdown("### 📊 Resultados del Análisis")
                
                if resultado['convergio']:
                    st.success("✅ ¡Convergencia exitosa!")
                else:
                    st.warning("⚠️ Convergencia no alcanzada - máximo de iteraciones")
                
                col_res1, col_res2, col_res3 = st.columns(3)
                with col_res1:
                    st.metric("Raíz encontrada", f"{resultado['raiz']:.8f}")
                with col_res2:
                    st.metric("Iteraciones", resultado['iteraciones'])
                with col_res3:
                    st.metric("Error final", f"{resultado['error_final']:.2e}")
                
                st.markdown("**Detalles adicionales:**")
                st.write(f"- f(raíz) = {resultado['f_raiz']:.2e}")
                st.write(f"- ¿Convergió? = {'Sí' if resultado['convergio'] else 'No'}")
                
                if metodo.historial:
                    st.markdown("### 📋 Tabla de Iteraciones")
                    df = pd.DataFrame(metodo.historial)
                    st.dataframe(df, use_container_width=True)
                    
                    # Opción para descargar
                    csv = df.to_csv(index=False)
                    st.download_button(
                        label="📥 Descargar tabla como CSV",
                        data=csv,
                        file_name="iteraciones_biseccion.csv",
                        mime="text/csv"
                    )
        
        except Exception as e:
            st.error(f"❌ Error: {e}")
    
    else:
        st.info("""
        **📝 Instrucciones:**
        1. Ingresa tu función matemática
        2. Define el intervalo [a, b] (pueden ser números o expresiones)
        3. Establece la tolerancia deseada
        4. Haz clic en 'Calcular Raíz'
        
        **💡 Ejemplos de expresiones para a y b:**
        - `pi`, `e`, `pi/2`, `2*pi`
        - `sqrt(2)`, `log(10)`, `exp(1)`
        - `3/2`, `5*2`, `1+1`
        """)

if __name__ == "__main__":
    main()