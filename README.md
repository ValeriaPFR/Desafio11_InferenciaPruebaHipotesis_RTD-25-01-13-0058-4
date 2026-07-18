# Café Rápido - Análisis de Inferencia Estadística y Satisfacción

## 📄 Descripción del Proyecto

Este repositorio contiene el desarrollo del desafío técnico para la empresa ficticia **"Café Rápido"**, una cadena de cafeterías que busca comprender profundamente la experiencia de sus clientes a nivel nacional.

El objetivo central de este proyecto es aplicar técnicas rigurosas de **inferencia estadística** sobre una muestra controlada de encuestas de satisfacción. Se estiman parámetros poblacionales críticos (calificación promedio y tasa de recomendación activa) bajo distintos supuestos metodológicos, culminando con el diseño paramétrico óptimo para la próxima medición de la empresa.

## 🎯 Objetivos del Análisis

1.  **Estimación de la Calificación Media:** Construir intervalos de confianza (95%) para la nota promedio poblacional, contrastando los escenarios de desviación estándar poblacional conocida vs. desconocida.
2.  **Estimación de la Tasa de Recomendación:** Determinar el rango en el que se encuentra la verdadera proporción nacional de clientes que perciben la experiencia como "Excelente" (y recomendarían la marca).
3.  **Análisis de Sensibilidad de Confianza:** Evaluar matemática y teóricamente el impacto en la amplitud (precisión) del intervalo de la media al incrementar el nivel de confianza del 95% al 99%.
4.  **Dimensionamiento Muestral:** Calcular el tamaño de muestra ($n$) óptimo necesario para el próximo estudio de satisfacción, cumpliendo con los requisitos de la gerencia de margen de error máximo y nivel de confianza específicos.

## 🛠️ Tecnologías y Librerías

El análisis fue desarrollado íntegramente en Python (versión 3.8+), utilizando el stack core de Data Science para asegurar la eficiencia y reproducibilidad del procesamiento:

*   **Pandas:** Para la manipulación, estructuración y análisis descriptivo de los datos en DataFrames.
*   **NumPy:** Fundamental para la generación de datos simulados pseudoaleatorios y operaciones matemáticas avanzadas.
*   **SciPy (stats):** Crítica para la inferencia estadística, proporcionando acceso a las funciones de distribución de probabilidad (Normal estándar 'Z' y t-Student) necesarias para calcular valores críticos, errores estándar y p-valores.

2.  **Instalar dependencias:**
    Asegúrate de tener Python instalado. Se recomienda usar un entorno virtual. Instala las librerías necesarias con `pip`:
    ```bash
    pip install pandas numpy scipy
    ```

3.  **Ejecutar el análisis:**
    Corre el script principal desde la terminal:
    ```bash
    python analisis_cafe_rapido.py
    ```

### Mecanismos de Reproducibilidad Implementados

*   **Generación de Datos:** El dataset poblacional de 5000 registros no es estático, sino que se genera de forma pseudoaleatoria siguiendo parámetros fijos (`distribución Normal` para notas y `Bernoulli` para recomendaciones).
*   **Semillas de Aleatoriedad Fijas:** Se establecieron semillas específicas (`42` para la población y `101` para la muestra) en el código mediante `np.random.seed` y el parámetro `random_state`. Esto anula la fluctuación por azar inherente a la generación aleatoria entre ejecuciones. Si ejecutas el script múltiples veces o en computadoras diferentes, obtendrás exactamente los mismos DataFrames de población y muestra, y, por ende, los mismos resultados inferenciales, garantizando la **auditoría completa** del flujo de trabajo.

## 📈 Conclusiones Principales

El análisis proporcionó hallazgos valiosos para "Café Rápido":

1.  **Sólida Calificación Real:** Las estimaciones poblacionales sitúan la calificación promedio real consistentemente por encima de los **8.2 puntos** (en escala 1-10).
2.  **Alta Tasa de Recomendación:** Con un 95% de confianza, la verdadera tasa nacional de clientes que recomendarían la marca está entre el **65.4% y el 82.6%**.
3.  **Diseño Futuro Eficiente:** Para estabilizar las métricas y reducir el margen de error del 7.4% actual a un 4.0% deseado, el próximo estudio requiere encuestar a un mínimo de **474 clientes**.
4.  **Validación Metodológica:** El análisis demostró la importancia de utilizar diseños muestrales rigurosos (como el estratificado) y fijar semillas aleatorias para evitar distorsiones por fluctuación del azar y garantizar la representatividad demográfica en las métricas clave de negocio.

---
