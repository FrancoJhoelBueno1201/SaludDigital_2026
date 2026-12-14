# 🏥 Proyecto Big Data – Análisis de Pacientes, MongoDB y GitHub

**Tópicos Especiales en Inteligencia de Negocios · UNC-EPIS-2026-2 · Evaluación 1**

## 📘 Descripción general
Prototipo funcional para el **Centro Médico Bienestar 2026**: simula datos de pacientes con errores (nulos, `NA`, duplicados, formatos inconsistentes), los depura con un proceso ETL en Python, los almacena en **MongoDB**, genera visualizaciones con **pandas + matplotlib**, y se versiona en **GitHub** con validación de integración continua en **Jenkins**.

## 🗂️ Estructura del proyecto
```
SaludDigital_2026/
├── data/            pacientes.csv (100 000 registros sucios), base.csv (esquema)
├── database/        pacientes_clean.csv (datos depurados)
├── Evidence/             capturas de commits (1er_commit..6to_commit.png)
├── reports/         gráficos PNG + reporte tabular
├── Jenkins/              capturas de Jenkins (job_jenkins1..5.png)
├── git/                  capturas de Repositorio GitHub (1_Crear Carpetas...6_.png)
├── scripts/         notebooks 1 al 6 (una fase por notebook)
├── .env            conexion
├── .env.example    ejemplo conexiones
├── .gitignore      que archivos no se desea subir
├── main.py          orquestador opcional
└── README.md
```

## 🔍 Fases
| Fase | Notebook | Descripción |
|---|---|---|
| 1 | `1_Crear_Carpetas.ipynb` | Crea carpetas y estructura base con `os` y `pathlib` |
| 2 | `2_Crear_Estructura.ipynb` | Define el esquema y genera `data/base.csv` |
| 3 | `3_Generar_Data_Turismo.ipynb` | Genera `pacientes.csv`: 100 000 registros con nulos, `NA`, duplicados, sexo inconsistente, fechas mixtas y valores fuera de rango |
| 4 | `4_Proceso_ETL.ipynb` | Elimina duplicados, trata nulos/`NA`, normaliza sexo, formatea fechas, valida tipos → `pacientes_clean.csv` |
| 5 | `5_Loading_MongoDB.ipynb` | Crea la BD `SaludDigital_2026`, colección `pacientes`, inserta los registros limpios |
| 6 | `6_Reportes.ipynb` | Gráfico de barras, circular, histograma y reporte tabular |

### Reglas del ETL
- **Duplicados:** se eliminan los exactos y los repetidos por `id_paciente` (3 000 eliminados).
- **Nulos / `NA`:** `nombre` → "Sin registrar"; `sexo`, `distrito`, `servicio` → "No especificado"; `edad` → mediana; `monto` → mediana del servicio.
- **Valores inválidos:** edades fuera de 0–110 y montos ≤ 0 se tratan como nulos.
- **Fechas:** se unifican a `YYYY-MM-DD`; las fechas nulas o inválidas se eliminan (no se inventan).
- **Resultado:** 100 000 → 93 753 registros limpios.

## ▶️ Cómo ejecutar
```bash
python -m venv venv
venv\Scripts\activate          # Windows  (Linux/Mac: source venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env         # ajusta MONGODB_URI si usas Atlas
python main.py                 # o ejecutar los notebooks 1 → 6 en VS Code
```

## 📊 Resultados
![Pacientes por servicio](reports/pacientes_atendidos_por_servicio.png)
![Distribución por sexo](reports/distribución_por_sexo.png)
![Distribución de edades](reports/distribución_de_edades.png)
![Promedio de montos por distrito](reports/promedio_de_montos_por_distrito.png)

## 📝 Conclusiones
- Se analizaron **93 753** pacientes tras la limpieza.
- **Ginecología** es el servicio más atendido (13 256) y **Cardiología** el menos atendido entre los servicios identificados (12 762); la demanda está bastante equilibrada.
- La distribución por sexo es prácticamente paritaria (48.6 % F / 48.6 % M; el resto "No especificado").
- La edad promedio es de **45 años**, con distribución casi uniforme entre 0 y 90 años.
- **Surco** presenta el mayor monto promedio (S/ 227.85) y **San Miguel** el menor (S/ 224.62); la diferencia entre distritos es mínima.
- El flujo completo (generación → ETL → MongoDB → reportes) es reproducible y validado con Jenkins.

## 👨‍🏫 Autor
Proyecto desarrollado aplicando conceptos de Big Data, VS Code, Python, MongoDB y Jenkins.

**Franco Jhoel Bueno Quiroz** 
Fecha: 14.12.2026
