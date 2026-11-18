# 🤖 Directivas de Agente para el Proyecto IHC – Empresa I&O (Interacción Humano Computador)

> **Aplicación:** Reglas obligatorias para cualquier modelo, asistente o subagente que opere en este repositorio.  
> **Fuente de Verdad del Curso IHC:** [ESTADO_PROYECTO_IHC.md](file:///d:/equipo/Escritorio/I&O%20E-Comerce/documentos/Interaccion%20Humano%20Com%20Proyecto/ESTADO_PROYECTO_IHC.md)  
> **Curso:** Interacción Humano Computador (Ingeniería de Sistemas Computacionales – UPN, Ciclo 2026-2)  
> **Integrantes Exclusivos:** **ANDRADE CHIRINOS, Olver Daniel (`N00401718`)** y **RAZURI PAREDES, Josue Daniel (`N00421512`)**  
> **Metodologías y Estándares:** Design Thinking + Scrum + Design Sprint + ISO 9241-11 + W3C WCAG 2.1 Nivel AA  

---

## 🚨 REGLAS CRÍTICAS DE OBLIGATORIO CUMPLIMIENTO

### 1. Exclusividad de Integrantes y Separación de Repositorios
1. **Equipo Exclusivo de 2 Integrantes:** En este curso participan **ÚNICAMENTE**:
   * **ANDRADE CHIRINOS, Olver Daniel** (`N00401718` — Participación: `100%`)
   * **RAZURI PAREDES, Josue Daniel** (`N00421512` — Participación: `100%`)
   * Queda **estrictamente prohibido** agregar a cualquier otro estudiante del curso hermano (`../Model Soft Proyecto/`).
2. **Separación de Código Fuente del Sistema:** Este repositorio (`Interaccion Humano Com Proyecto/`) gestiona **exclusivamente la documentación académica, artefactos de investigación UX/IHC, guías de estilo, evidencias visuales y los compiladores a Word (`.docx`) del curso IHC**. El código fuente del sistema de software (`.html`, `.css`, `.ts`, `.js`) vive en las carpetas globales del proyecto (`frontend/`, `backend/` y `DB/`).

---

### 2. Actualización Inmediata de `ESTADO_PROYECTO_IHC.md`
Cada vez que el agente cree, modifique, audite o reciba aprobación sobre cualquier archivo de `Informacion_IHC/` o de los entregables `.docx`:
1. Actualizar la fecha y hora de última modificación en el encabezado de `ESTADO_PROYECTO_IHC.md`.
2. Reflejar el estado real de los archivos en la Tabla de Control de Versiones y Aprobaciones (Sección 2).
3. Actualizar el checklist de cumplimiento de la **Rúbrica de Medición de Competencias RE3 (Comunicación v1.5: C3.1, C3.2 y C3.3)** y de las Secciones `I` a `X` del Informe Final IHC.
4. Ejecutar inmediatamente `python compilador_ihc/compilar_informe_ihc.py` y `python compilador_ihc/compilar_medicion_re3.py` para mantener ambos documentos Word sincronizados.

---

### 3. Protocolo de Supervisión Selectiva (`⚠️ Falta revisión` vs `🤖 Auto-verificado por IA`)
* **Alcance Exclusivo de Supervisión Humana (`⚠️ Falta revisión` → `✅ Aprobado`):**
  1. Archivos de investigación UX y negocio en `Informacion_IHC/` (`00_Ficha_Configuracion_IHC.yaml` al `05_Comunicacion_RE3_y_Cierre_Etico.md`).
  2. Entregables Word oficiales compilados (`Informe_Proyecto_Final_IHC_IO.docx` e `Informe_Medicion_Competencias_RE3_IHC_IO.docx`).
* **Exención para Scripts e Infraestructura (`🤖 Auto-verificado por IA`):**
  * Todos los scripts del motor compilador (`compilador_ihc/*.py`), guías (`README.md`), reglas (`AGENTS.md`) y archivos de configuración (`.gitignore`, `.gitkeep`) se validan automáticamente como **`🤖 Auto-verificado por IA`**.

---

### 4. Sincronización con el Negocio Global I&O y Reglas de Accesibilidad (`RN-ACC`)
* La lógica de negocio base de la empresa **I&O** (los 7 procesos: `Venta en Tienda`, `Venta Online`, `Envíos`, `Compras`, `Marketing`, `Préstamos` con emisión de Constancia Formal por el Almacenero en ausencia del gerente `RN-PRE-01`, y `Planilla`, así como las 42 reglas operativas y los 5 antecedentes en APA 7) debe mantenerse 100% coherente con la realidad de I&O, enriquecida en este curso con el **dominio obligatorio de Accesibilidad Universal (`RN-ACC-01` a `RN-ACC-06`, WCAG 2.1 AA / ODS 10)**.

---

### 5. Cumplimiento Innegociable de la Rúbrica RE3 (Comunicación v1.5)
Todo cambio en los documentos debe preservar los umbrales mínimos de la rúbrica oficial:
* **C3.1:** Mínimo **5 hallazgos de usuarios** (`2.2`), mínimo **5 requisitos priorizados** (`7.1`), mínimo **3 decisiones de diseño justificadas** (`7.6`), mínimo **3 resultados de evaluación de usabilidad** (`7.7`) y mínimo **3 conclusiones vinculadas con evidencias** (`8.1`).
* **C3.2:** Mensajes diferenciados para las **3 audiencias** (`Usuario final`, `Docente/Equipo técnico`, `Stakeholder` con valor, accesibilidad, inclusión y **ODS 10**), **Business Model Canvas (BMC)** (`3.2`), **MVP** (`6.2`) y **Pitch Elevator de 1 minuto**.
* **C3.3:** Integración coherente de **mínimo 5 medios** (en este proyecto se integran 7 medios: Informe ejecutivo-técnico, Presentación visual, Prototipo navegable, Matriz de hallazgos de usabilidad, Dashboard interactivo, Mapa de experiencia / Infografía y Vídeo demo pitch 1 min).
* **Compromiso Ético Individual:** Dos párrafos personalizados e individuales firmados por **ANDRADE CHIRINOS, Olver Daniel** y **RAZURI PAREDES, Josue Daniel**.
