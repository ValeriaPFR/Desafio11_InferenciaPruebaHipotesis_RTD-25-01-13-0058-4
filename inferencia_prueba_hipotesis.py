import pandas as pd
import numpy as np
import scipy.stats as stats

# =============================================================================
# 0. CONFIGURACIÓN INICIAL Y GENERACIÓN DE DATOS (BASE DEL DESAFÍO)
# =============================================================================

# Generar datos poblacionales simulados con semilla fija para reproducibilidad
np.random.seed(42)
datos_poblacion = {
    'calificacion': np.random.normal(loc=8.5, scale=1.5, size=5000).clip(1, 10),
    'recomienda': np.random.choice([1, 0], size=5000, p=[0.75, 0.25])
}

poblacion_df = pd.DataFrame(datos_poblacion)
poblacion_df['calificacion'] = poblacion_df['calificacion'].round(1)

# Extraer la muestra aleatoria controlada para el análisis (n=100)
muestra_df = poblacion_df.sample(n=100, random_state=101)

print("=== PROCESAMIENTO INICIAL DE LA MUESTRA ===")
print(muestra_df.head())
print(f"Tamaño de la muestra analizada: {len(muestra_df)} clientes.\n")

# Estadísticos muestrales base para los requerimientos
n = len(muestra_df)
media_muestral = muestra_df['calificacion'].mean()
desviacion_muestral = muestra_df['calificacion'].std()
proporcion_muestral = muestra_df['recomienda'].mean()

print(f"Métricas descriptivas de la muestra:")
print(f" - Media muestral: {media_muestral:.4f}")
print(f" - Desviación estándar muestral: {desviacion_muestral:.4f}")
print(f" - Proporción muestral (Tasa de recomendación): {proporcion_muestral:.4f}\n")


# =============================================================================
# 1. INFERENCIA SOBRE LA MEDIA CON DESVIACIÓN ESTÁNDAR CONOCIDA
# =============================================================================
print("=== REQUERIMIENTO 1: media con sigma conocida ===")
sigma_conocida = 1.5
z_95 = 1.96

# Cálculo del margen de error e intervalos
error_estandar_z = sigma_conocida / np.sqrt(n)
ic_media_con_sigma = (media_muestral - z_95 * error_estandar_z, 
                      media_muestral + z_95 * error_estandar_z)

print(f"Intervalo de Confianza (95%) para la media: [{ic_media_con_sigma[0]:.4f}, {ic_media_con_sigma[1]:.4f}]")
print("Interpretación: Con un nivel de confianza del 95%, la calificación promedio real de la totalidad ")
print(f"de los clientes de 'Café Rápido' se encuentra entre {ic_media_con_sigma[0]:.2f} y {ic_media_con_sigma[1]:.2f} puntos.\n")


# =============================================================================
# 2. INFERENCIA SOBRE LA MEDIA CON DESVIACIÓN ESTÁNDAR DESCONOCIDA
# =============================================================================
print("=== REQUERIMIENTO 2: media con sigma desconocida ===")
df_grados = n - 1
# Valor crítico t para 95% de confianza (bilateral)
t_95 = stats.t.ppf(0.975, df=df_grados)

# Cálculo del margen de error usando desviación muestral (s)
error_estandar_t = desviacion_muestral / np.sqrt(n)
ic_media_sin_sigma = (media_muestral - t_95 * error_estandar_t, 
                      media_muestral + t_95 * error_estandar_t)

print(f"Valor crítico t (95%): {t_95:.4f}")
print(f"Intervalo de Confianza (95%, t-Student): [{ic_media_sin_sigma[0]:.4f}, {ic_media_sin_sigma[1]:.4f}]")
print("Comparación: Este intervalo es más estrecho que el del Requerimiento 1 porque la desviación estándar ")
print(f"de nuestra muestra (s = {desviacion_muestral:.4f}) resultó menor que la histórica poblacional (sigma = {sigma_conocida}).\n")


# =============================================================================
# 3. INFERENCIA SOBRE UNA PROPORCIÓN
# =============================================================================
print("=== REQUERIMIENTO 3: Inferencia sobre una proporción ===")
# Intervalo de confianza para la proporción (Z-test aproximado por Normal)
error_estandar_prop = np.sqrt((proporcion_muestral * (1 - proporcion_muestral)) / n)
ic_proporcion = (proporcion_muestral - z_95 * error_estandar_prop, 
                 proporcion_muestral + z_95 * error_estandar_prop)

print(f"Intervalo de Confianza (95%) para la proporción: [{ic_proporcion[0]:.4f}, {ic_proporcion[1]:.4f}]")
print(f"Conclusión: La verdadera proporción de clientes satisfechos que recomendarían la marca a nivel ")
print(f"nacional se encuentra entre el {ic_proporcion[0]*100:.2f}% y el {ic_proporcion[1]*100:.2f}%.\n")


# =============================================================================
# 4. IMPACTO DEL NIVEL DE CONFIANZA
# =============================================================================
print("=== REQUERIMIENTO 4: Impacto del nivel de confianza (99%) ===")
# Valor crítico t para 99% de confianza (bilateral)
t_99 = stats.t.ppf(0.995, df=df_grados)

# Intervalo al 99%
ic_media_99 = (media_muestral - t_99 * error_estandar_t, 
               media_muestral + t_99 * error_estandar_t)

print(f"Valor crítico t (99%): {t_99:.4f}")
print(f"Intervalo de Confianza (99%, t-Student): [{ic_media_99[0]:.4f}, {ic_media_99[1]:.4f}]")
print("Explicación: Al subir la confianza al 99%, el intervalo se vuelve más ancho. Para tener mayor certeza ")
print("de capturar el parámetro real sin cambiar la muestra, matemáticamente se debe ampliar el margen de tolerancia.\n")


# =============================================================================
# 5. CÁLCULO DEL TAMAÑO DE LA MUESTRA ÓPTIMO
# =============================================================================
print("=== REQUERIMIENTO 5: Cálculo del tamaño muestral óptimo ===")
margen_error_deseado = 0.04  # E = 4%

# Aplicación de la fórmula para el tamaño de muestra de proporción
n_calculado = (z_95**2 * proporcion_muestral * (1 - proporcion_muestral)) / (margen_error_deseado**2)
n_optimo = int(np.ceil(n_calculado))  # Redondeo estricto al entero superior

print(f"Tamaño de muestra calculado (exacto): {n_calculado:.4f}")
print(f"Número de clientes recomendados a encuestar: {n_optimo}")