# 🎨 Proyecto I&O — Interacción Humano Computador (UPN 2026-2)

> **Curso:** Interacción Humano Computador (Carrera de Ingeniería de Sistemas Computacionales – UPN)  
> **Empresa de Estudio:** Comercializadora Retail de Moda **I&O** (Tienda física + E-commerce omnicanal en Lima, Perú)  
> **Enfoque Metodológico:** Design Thinking + Scrum + Design Sprint + ISO 9241-11 + Accesibilidad Universal **W3C WCAG 2.1 Nivel AA (ODS 10)**  
> **Competencia Evaluada:** **RE3: Comunicación (Versión 1.5 – Criterios C3.1, C3.2 y C3.3)**  

---

## 👥 Integrantes Exclusivos del Curso IHC

| N° | Apellidos y Nombres | Código UPN | Participación | Rol en el Proyecto IHC | Rama Git |
|:---:|---|:---:|:---:|---|:---:|
| **1** | **ANDRADE CHIRINOS, Olver Daniel** | `N00401718` | `100%` | Líder de Investigación UX, Estrategia de Comunicación (RE3), Requerimientos, Reglas de Negocio Accesibles (`RN-ACC`) y Automatización Documental | `dev-olver` |
| **2** | **RAZURI PAREDES, Josue Daniel** | `N00421512` | `100%` | Líder de Diseño de Interacción UI/UX, Guía de Estilos, Prototipado, Pruebas de Usabilidad (Design Sprint) y Arquitectura Accesible WCAG | `dev-josue` |

---

## 📂 Estructura del Repositorio

```text
Interaccion Humano Com Proyecto/
├── Informacion_IHC/                                # Fuente de verdad de investigación UX/IHC y negocio I&O
│   ├── 00_Ficha_Configuracion_IHC.yaml             # Configuración central (Docente IHC, los 2 autores, cronograma y métricas UX)
│   ├── 01_Empresa_BMC_y_Problematica_IO.md         # Secciones I, II y III: 5 Hallazgos (C3.1), 3 Audiencias (C3.2), ODS 10, 5 Antecedentes, BMC y Design Thinking
│   ├── 02_Bases_Teoricas_y_Herramientas_IHC.md     # Secciones IV, V y VI: Bases Teóricas (4.1–4.7), Herramientas, Alternativas (65/70 pts), MVP (6.2) y Cronograma
│   ├── 03_Requerimientos_y_Reglas_Accesibles_IO.md # Secciones 7.1 y 7.2: 10 RF priorizados (C3.1), 7 RNF, 10 HU y 48 Reglas (42 I&O + 6 RN-ACC accesibles)
│   ├── 04_UX_Personas_Estilos_y_Pruebas_IO.md      # Secciones 7.3 a 7.8: Métricas UX, 6 User Personas, Journey Map, Guía WCAG, 4 Decisiones (C3.1), Design Sprint, Matriz de Hallazgos (C3.3) y 4 Resultados (C3.1)
│   └── 05_Comunicacion_RE3_y_Cierre_Etico.md       # Estrategia RE3 (C3.1, C3.2, C3.3), Pitch Elevator (1 min), 5 Conclusiones (C3.1), Compromiso Ético Individual y Referencias APA 7
│
├── Plantillas_IHC/                                 # Plantillas oficiales UPN del curso IHC (Inalterables)
│   ├── 2026-2_ISC-Informe_Proyecto Final_IHUCOM.docx
│   └── EF_Informe_Medicion_IHUCOM.docx
│
├── evidencias_ux_img/                              # Carpeta para colocar las 12 imágenes de diagramas UX, prototipos y dashboards
│
├── compilador_ihc/                                 # Motor automatizado en Python (python-docx)
│   ├── estilos_ihc.py                              # Formato UPN: Arial 11, justificado, interlineado 1.5, hoja A4 y tablas APA 7
│   ├── contenido_informe_ihc.py                    # Constructor de las Secciones I a X + Compromiso Ético Individual
│   ├── compilar_informe_ihc.py                     # Compila Informe_Proyecto_Final_IHC_IO.docx
│   └── compilar_medicion_re3.py                    # Compila Informe_Medicion_Competencias_RE3_IHC_IO.docx
│
├── Informe_Proyecto_Final_IHC_IO.docx              # 📄 Entregable Word 1: Informe de Proyecto Final IHC
├── Informe_Medicion_Competencias_RE3_IHC_IO.docx   # 📄 Entregable Word 2: Informe de Medición de Competencias RE3 (v1.5)
├── ESTADO_PROYECTO_IHC.md                          # Tablero de control de avance y checklist de la rúbrica RE3
├── AGENTS.md                                       # Directivas operativas para agentes de IA
└── README.md                                       # Guía rápida de uso para Olver y Josue
```

---

## ⚡ Cómo Actualizar el Docente y Recompilar los 2 Documentos Word

### 1. Configurar el nombre del Docente IHC
Abre [`Informacion_IHC/00_Ficha_Configuracion_IHC.yaml`](file:///d:/equipo/Escritorio/I&O%20E-Comerce/documentos/Interaccion%20Humano%20Com%20Proyecto/Informacion_IHC/00_Ficha_Configuracion_IHC.yaml) y edita la línea `docente:`:
```yaml
proyecto:
  docente: "APELLIDOS Y NOMBRES DEL DOCENTE IHC"
```

### 2. Colocar capturas o diagramas UX (Opcional)
Cuando tengas exportadas las imágenes de tus lienzos o capturas del prototipo/dashboard, colócalas en `evidencias_ux_img/` con estos nombres y el compilador las incrustará automáticamente en lugar de los marcos reservados:
* `01_bmc_io.png` — Business Model Canvas (Sección 3.2)
* `02_design_thinking_empatia.png` — Mapa de Empatía / Design Thinking (Sección 3.3)
* `03_user_personas_io.png` — Fichas de User Personas (Sección 7.4)
* `04_impact_mapping_io.png` — Impact Mapping (Sección 7.4)
* `05_customer_journey_map_io.png` — Mapa de Experiencia / Customer Journey Map (Sección 7.4)
* `06_guia_estilos_wcag.png` — Guía de Estilos y Contraste WCAG 2.1 AA (Sección 7.5)
* `07_prototipo_ecommerce_accesible.png` — Prototipo E-commerce con Selector para Daltonismo (Sección 7.6)
* `08_prototipo_pos_tienda.png` — Prototipo Terminal POS y Alternativas (Sección 7.6)
* `09_prototipo_prestamos_constancia.png` — Prototipo Préstamos y Constancia Formal `RN-PRE-01` (Sección 7.6)
* `10_prototipo_almacen_envios.png` — Prototipo Almacén y Guía de Envío Courier (Sección 7.6)
* `11_dashboard_interactivo_kpi.png` — Dashboard Interactivo con paleta Okabe-Ito (Sección 7.8)
* `12_vista_responsive_multidispositivo.png` — Vistas Responsive Mobile / Tablet / Desktop (Sección 7.8)

### 3. Ejecutar los compiladores en Python
Desde la raíz de `Interaccion Humano Com Proyecto/`, ejecuta:
```powershell
# Compilar el Informe de Proyecto Final IHC (Secciones I a X + Compromiso Ético Individual)
python compilador_ihc/compilar_informe_ihc.py

# Compilar el Informe de Medición de Competencias RE3 (Versión 1.5: Tablas C3.1, C3.2 y C3.3)
python compilador_ihc/compilar_medicion_re3.py
```
