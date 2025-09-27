# Paso 1: Importar las librerías necesarias
import matplotlib.pyplot as plt

# Paso 2: DATOS DEL DANE (en miles de habitantes)
print("🇨🇴 ANÁLISIS POBLACIONAL COLOMBIA - DANE")
print("=" * 50)

# Años históricos
años = [2018, 2019, 2020, 2021, 2022]

# Población por departamento (miles de habitantes)
bogota = [7830, 7900, 7970, 8050, 8120]
antioquia = [6420, 6480, 6535, 6590, 6645]
valle = [4840, 4900, 4955, 5020, 5090]

# Mostrar los datos originales
print("DATOS HISTÓRICOS (miles de habitantes):")
print("-" * 40)
print("Año\t\tBogotá\tAntioquia\tValle")
for i in range(5):
    print(f"{años[i]}\t\t{bogota[i]}\t{antioquia[i]}\t\t{valle[i]}")

print()


# Paso 3: CALCULAR TASA DE CRECIMIENTO
def calcular_tasa_crecimiento(poblacion_inicial, poblacion_final, n_años):
    """
    Calcula la tasa de crecimiento anual compuesto
    Fórmula: (P_final / P_inicial)^(1/n) - 1
    """
    tasa = ((poblacion_final / poblacion_inicial) ** (1 / n_años)) - 1
    return tasa


# Calcular tasas para cada departamento (de 2018 a 2022 = 4 años)
n_años = 4

tasa_bogota = calcular_tasa_crecimiento(bogota[0], bogota[-1], n_años)
tasa_antioquia = calcular_tasa_crecimiento(antioquia[0], antioquia[-1], n_años)
tasa_valle = calcular_tasa_crecimiento(valle[0], valle[-1], n_años)

# Mostrar las tasas calculadas
print("TASAS DE CRECIMIENTO ANUAL:")
print("-" * 30)
print(f"Bogotá: {tasa_bogota * 100:.2f}% anual")
print(f"Antioquia: {tasa_antioquia * 100:.2f}% anual")
print(f"Valle del Cauca: {tasa_valle * 100:.2f}% anual")
print()


# Paso 4: PROYECTAR POBLACIÓN 2023-2027
def proyectar_poblacion(poblacion_base, tasa, años_futuros):
    """
    Proyecta la población para los próximos años
    usando la tasa de crecimiento calculada
    """
    proyecciones = []
    poblacion_actual = poblacion_base

    for i in range(años_futuros):
        poblacion_actual = poblacion_actual * (1 + tasa)
        proyecciones.append(int(poblacion_actual))

    return proyecciones


# Años futuros para proyectar
años_futuros = [2023, 2024, 2025, 2026, 2027]

# Calcular proyecciones (desde la población de 2022)
proyeccion_bogota = proyectar_poblacion(bogota[-1], tasa_bogota, 5)
proyeccion_antioquia = proyectar_poblacion(antioquia[-1], tasa_antioquia, 5)
proyeccion_valle = proyectar_poblacion(valle[-1], tasa_valle, 5)

# Mostrar proyecciones
print("PROYECCIONES 2023-2027 (miles de habitantes):")
print("-" * 45)
print("Año\t\tBogotá\tAntioquia\tValle")
for i in range(5):
    print(f"{años_futuros[i]}\t\t{proyeccion_bogota[i]}\t{proyeccion_antioquia[i]}\t\t{proyeccion_valle[i]}")

print()

# Paso 5: CREAR GRÁFICAS

# Gráfica 1: Evolución histórica y proyección
plt.figure(figsize=(12, 8))

# Combinar datos históricos y proyecciones
todos_años = años + años_futuros
bogota_completo = bogota + proyeccion_bogota
antioquia_completo = antioquia + proyeccion_antioquia
valle_completo = valle + proyeccion_valle

# Crear las líneas del gráfico
plt.plot(todos_años, bogota_completo, 'b-o', linewidth=2, label='Bogotá', markersize=6)
plt.plot(todos_años, antioquia_completo, 'r-s', linewidth=2, label='Antioquia', markersize=6)
plt.plot(todos_años, valle_completo, 'g-^', linewidth=2, label='Valle del Cauca', markersize=6)

# Línea vertical para separar histórico de proyecciones
plt.axvline(x=2022.5, color='black', linestyle='--', alpha=0.7, label='Inicio Proyecciones')

# Configurar el gráfico
plt.title('Población Histórica y Proyecciones Colombia\nDatos DANE 2018-2027',
          fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Año', fontsize=12)
plt.ylabel('Población (miles de habitantes)', fontsize=12)
plt.legend(loc='upper left', fontsize=10)
plt.grid(True, alpha=0.3)

# Mejorar la visualización
plt.xticks(todos_años)
plt.tight_layout()
plt.show()

# Gráfica 2: Comparación de tasas de crecimiento
plt.figure(figsize=(10, 6))

departamentos = ['Bogotá', 'Antioquia', 'Valle del Cauca']
tasas_porcentaje = [tasa_bogota * 100, tasa_antioquia * 100, tasa_valle * 100]
colores = ['blue', 'red', 'green']

barras = plt.bar(departamentos, tasas_porcentaje, color=colores, alpha=0.7, edgecolor='black')

# Añadir los valores encima de cada barra
for barra, tasa in zip(barras, tasas_porcentaje):
    plt.text(barra.get_x() + barra.get_width() / 2, barra.get_height() + 0.05,
             f'{tasa:.2f}%', ha='center', va='bottom', fontweight='bold', fontsize=11)

plt.title('Tasa de Crecimiento Poblacional Anual\npor Departamento (2018-2022)',
          fontsize=14, fontweight='bold', pad=20)
plt.ylabel('Tasa de Crecimiento Anual (%)', fontsize=12)
plt.ylim(0, max(tasas_porcentaje) * 1.3)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.show()

# Paso 6: ANÁLISIS ADICIONAL
print(" ANÁLISIS ADICIONAL:")
print("=" * 50)

print("\n FACTORES QUE INFLUYERON EN EL CRECIMIENTO (2018-2022):")
print("\n1. PANDEMIA COVID-19 (2020-2021):")
print("   • Redujo las migraciones internas")
print("   • Aumentó la mortalidad temporalmente")
print("   • Impactó la economía y natalidad")

print("\n2. 🇻🇪 MIGRACIÓN VENEZOLANA:")
print("   • Mayor impacto en Bogotá (centro económico)")
print("   • Antioquia recibió migrantes por cercanía fronteriza")
print("   • Incrementó población en centros urbanos")

print("\n3.  PROCESO DE URBANIZACIÓN:")
print("   • Bogotá: Principal centro económico del país")
print("   • Antioquia: Medellín como hub industrial y tecnológico")
print("   • Valle del Cauca: Puerto de Buenaventura impulsa economía")

print("\n4. ️ DESPLAZAMIENTO INTERNO:")
print("   • Conflicto armado genera migración hacia ciudades")
print("   • Bogotá como principal receptor nacional")

print("\n CONCLUSIONES:")
print("-" * 20)
print(f"• Valle del Cauca: Mayor crecimiento ({tasa_valle * 100:.2f}% anual)")
print(f"• Antioquia: Crecimiento moderado ({tasa_antioquia * 100:.2f}% anual)")
print(f"• Bogotá: Menor crecimiento relativo ({tasa_bogota * 100:.2f}% anual)")
print("• Todas las regiones muestran crecimiento positivo")
print("• Las proyecciones asumen continuidad de tendencias actuales")

print("\n LIMITACIONES DE LA PROYECCIÓN:")
print("• No considera eventos extraordinarios futuros")
print("• Asume que las tendencias históricas continuarán")
print("• Factores externos pueden alterar las proyecciones")