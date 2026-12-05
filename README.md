# IHC_G3 — Diseño Centrado en el Usuario, UX/UI y Accesibilidad WCAG 2.1 AA (Empresa Retail I&O)

Proyecto Final del curso **Interacción Humano Computador (IHC)** · Universidad Privada del Norte (UPN · 2026-2 · **Clase / NRC `23788`**)  
**Docente:** Mg. Hugo Alejandro Mamanchura Lima · **Grupo 3**  
**Despliegue en vivo:** https://i-o-e-comerce.vercel.app/

---

## Integrantes Exclusivos (Grupo 3)

| Integrante | Código UPN | Rol en el Proyecto IHC |
| :--- | :---: | :--- |
| **Andrade Chirinos, Olver Daniel** | `N00401718` | Investigación UX (Design Thinking), BMC, Requerimientos, Reglas RN-ACC, Estrategia RE3 y Compilación |
| **Razuri Paredes, Josue Daniel** | `N00421512` | Diseño UI/UX, Personas, Journey Map, Guía Espresso & Piedra WCAG 2.1 AA, Design Sprint y Software |

---

## Resultados Clave Validados (Design Sprint · 2 Iteraciones · 10 Usuarios)

- **Satisfacción SUS:** `88.5 / 100` (*Grado A — Excelente, percentil > 95*)
- **Facilidad Percibida SEQ:** `6.4 / 7.0` (*Muy Fácil*)
- **Tasa de Éxito en Tareas:** `71.4 % → 96.4 %` (*tasa de error reducida de `14.2 %` a `2.1 %`*)
- **Eficiencia Operativa:** `-62 %` a `-78 %` en tiempo de ejecución (`195 s → 48 s` en POS; `34 s` en Constancia RN-PRE-01)
- **Accesibilidad Universal:** `100 %` conformidad **W3C WCAG 2.1 Nivel AA** en escaparate comprador (`index.html`, ODS 10)

---

## Arquitectura Limpia del Repositorio (`IHC_G3/`)

```text
IHC_G3/
├── 01_entregables_ef/                              # Entregables oficiales del Examen Final
│   ├── 1.1_Informe_Proyecto_Final_IHUCOM_IO_G3.docx
│   ├── 1.2_EF_Informe_Medicion_IHUCOM_IO_G3.docx
│   ├── 2_Presentacion_Proyecto_IHC_IO_G3.pptx
│   └── generar_zip_producto.ps1                    # Regenera 3_Producto_Software_IHC_IO_G3.zip desde 04_producto_software/
├── 02_documentacion_ihc/                           # Fuentes maestras (00_Ficha_Configuracion_IHC.yaml y 01..05 .md)
├── 03_evidencias_ux/                               # 12 evidencias gráficas UX/UI (01 a 12)
├── 04_producto_software/                           # Código fuente limpio del producto (sin .git ni duplicados)
│   ├── frontend/                                   # Vite + TypeScript + HTML5 + CSS3 + Bootstrap 5.3 (8 vistas)
│   ├── backend/                                    # Node.js + Express + TypeScript + Zod + OpenAPI 3.0
│   ├── DB/                                         # Esquemas SQL Server (18 tablas) y seeds
│   ├── DESIGN.md · GUIA_MAQUETACION_FIGMA_IO.html · README_EJECUCION.md
├── 05_plantillas_upn/                              # Plantillas y rúbrica oficial RE3 v1.5
├── 06_anexos/                                      # actas/, consentimientos/, pruebas_usabilidad/
└── compilador_ihc/                                 # Motores Python para recompilar ambos Word oficiales
```

---

## Comandos Útiles

```bash
# Recompilar el Informe Final Word (APA 7, 4 índices Ctrl+Click y secciones horizontales)
python compilador_ihc/compilar_informe_ihc.py

# Recompilar el Informe de Medición de Competencias RE3 (v1.5)
python compilador_ihc/compilar_medicion_re3.py

# Ejecutar el frontend en local
cd 04_producto_software/frontend && npm install && npm run dev
```
