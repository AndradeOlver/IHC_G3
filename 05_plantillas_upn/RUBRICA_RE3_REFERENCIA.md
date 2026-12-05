# 📘 Referencia Oficial UPN: Rúbrica RE3 (v1.5) e Informe IHC (Consulta Bajo Demanda)

> **Propósito:** Guía técnica de evaluación extraída de [EF_Informe_Medicion_IHUCOM.docx](EF_Informe_Medicion_IHUCOM.docx) y [2026-2_ISC-Informe_Proyecto Final_IHUCOM.docx](2026-2_ISC-Informe_Proyecto%20Final_IHUCOM.docx) para consultar **solo bajo demanda** al redactar, ampliar o auditar una sección. Para el estado operativo, revisar [ESTADO_PROYECTO_IHC.md](../ESTADO_PROYECTO_IHC.md).

---

## 🎯 1. Competencia RE3: Comunicación (Versión 1.5 — Diciembre 2026)

### C3.1. Domina la Expresión Oral y Escrita para Comunicar Conceptos Complejos
* **Exigencia:** Comunicar de manera clara, ordenada y precisa el problema, usuarios, necesidad principal, requisitos, proceso HCI aplicado, prototipo, pruebas de usabilidad y resultados.
* **Umbrales mínimos obligatorios:**
  1. Mínimo **5 hallazgos de usuarios** (`Sec. 2.2` — proyecto I&O documenta `H01`–`H05`).
  2. Mínimo **5 requisitos priorizados** (`Sec. 7.1` — proyecto I&O documenta `RF01`–`RF10`).
  3. Mínimo **3 decisiones de diseño justificadas** (`Sec. 7.6` — proyecto I&O documenta `DD-01`–`DD-04`).
  4. Mínimo **3 resultados de evaluación de usabilidad** (`Sec. 7.7` — proyecto I&O documenta `REU-01`–`REU-04`).
  5. Mínimo **3 conclusiones vinculadas con evidencias** (`Sec. 8.1` — proyecto I&O documenta `C-01`–`C-05`).
* **Mapeo en Tabla 1 (`EF_Informe_Medicion_IHUCOM.docx`):** `II` (`2.1`, `2.2`), `III` (`3.3`, `3.4`), `VI` (`6.1`), `VII` (`7.1`, `7.3`, `7.4`, `7.5`, `7.6`, `7.7`), `8.1` + **Tabla 2 (Expresión oral)**: coherencia en sustentación entre informe, prototipo y resultados.

### C3.2. Desarrolla Estrategias de Comunicación según Necesidades de la Audiencia
* **Exigencia:** Adaptar lenguaje, nivel de detalle y ejemplos a **3 audiencias diferenciadas**:
  1. **Usuario final:** Beneficios prácticos, autonomía y facilidad de uso sin jerga técnica.
  2. **Docente / Equipo técnico:** Justificación técnica, métricas, proceso HCI y arquitectura accesible.
  3. **Stakeholder:** Valor de negocio, impacto, accesibilidad, inclusión y alineamiento con el **ODS 10**.
* **Mapeo en Tabla 3 (`EF_Informe_Medicion_IHUCOM.docx`):** `2.3`, `2.4`, `3.2` (BMC), `V`, `VII`, `7.8`, `6.2` (MVP) + **Tabla 4**: soporte mediante **Pitch Elevator (1 min)** y **Presentación visual**.

### C3.3. Integra de Manera Estratégica Diferentes Medios y Tecnologías
* **Exigencia:** Utilizar mínimo **5 medios pertinentes** (p. ej. informe ejecutivo-técnico, presentación visual, prototipo navegable o funcional, matriz de hallazgos de usabilidad, dashboard interactivo/gráfico, infografía, vídeo demo pitch elevator 1 min, mapa de experiencia), legibles, accesibles y coherentes entre sí.
* **Cobertura I&O:** Se integran **7 medios** en `Sec. 7.3`–`7.8` y `Anexo A` (Tablas 5 y 6 de la medición RE3).

---

## 📄 2. Requisitos Estructurales de la Plantilla Final IHC (2026-2)

* **Formato base:** Fuente **Arial 11**, alineación justificada, interlineado **1.5**, hoja **A4**, citación **APA 7ma edición** (en `estilos_ihc.py`: tokens **Espresso & Piedra** `#261E1B` / `#574C46` / `#FAF7F2` / `#F4F0EA` sobre tablas APA 7 blancas).
* **Secciones I a X obligatorias:**
  * `I. Resumen / Abstract` (+ 5 palabras clave).
  * `II. Introducción` (`2.1` Motivación bibliográfica, `2.2` Hallazgos mundial/local, `2.3` Propuestas, `2.4` 6 Impactos: social, cultural, político, ambiental, ético, económico).
  * `III. Análisis del Problema` (mín. 5 antecedentes APA 7, empresa/misión/visión/procesos + **BMC**, problema con **Design Thinking**, objetivos).
  * `IV. Bases Teóricas` (IHC, usabilidad, metodologías ágiles: SCRUM, Design Sprint, BMC, Design Thinking; métricas de usabilidad, UX, requerimientos, reglas).
  * `V. Herramientas de Ingeniería` y `VI. Generación de Soluciones` (alternativas y **MVP con Design Thinking**, cronograma).
  * `VII. Metodología de Desarrollo`: `7.1`–`7.2` Requerimientos y reglas con **respuesta obligatoria a necesidades de personas con discapacidad (`RN-ACC`)**; `7.3` Comparativa de métricas UX; `7.4` User Personas, Scenarios, Histories, Impact Mapping, Journey Map; `7.5` Guía de estilos; `7.6` Prototipos; `7.7` Pruebas con **Design Sprint** y resultados; `7.8` Implementación (CSS/JS, Dashboards, Responsive/Bootstrap, diversidad humana, accesibilidad universal, contextos culturales y lingüísticos).
  * `VIII. Recomendaciones Finales` (`8.1` Conclusiones, `8.2` Recomendaciones) + **Compromiso Ético Individual** (2 párrafos personalizados de Olver Andrade y Josue Razuri) + `IX. Referencias APA 7` + `X. Anexos`.

---

## 🧠 3. Puntos de Percepción Humana Obligatoria (No Auto-Validar por IA)

1. **5 Hallazgos (`H01–H05` — C3.1):** Confirmar que capturan dolores reales observados en I&O (`01_Empresa...`).
2. **Tono ante 3 Audiencias (`C3.2`):** Revisar empatía, claridad y pertinencia para Usuario Final, Docente y Stakeholder (`01_Empresa...` / `05_Comunicacion...`).
3. **Criterios Gherkin `RN-ACC-01..06`:** Evaluar ergonomía real en teclado, daltonismo y lector de pantalla (`03_Requerimientos...`).
4. **Constancia Formal `RN-PRE-01`:** Verificar operatividad real del Almacenero en ausencia del gerente (`03_Requerimientos...`).
5. **4 Decisiones de Diseño (`DD-01..04` — C3.1):** Justificar carga cognitiva contra las capturas reales de Figma (`04_UX_Personas...`).
6. **Matriz de Hallazgos (`C3.3`) y Resultados `SUS/SEQ` (`C3.1`):** Contrastar cifras con sesiones reales del Design Sprint (`04_UX_Personas...`).
7. **Guion Pitch Elevator (1 min):** Lectura en voz alta cronometrada en exactamente 60 s (`05_Comunicacion...`).
8. **Compromisos Éticos Individuales:** Validación y firma personal de **Olver Andrade** y **Josue Razuri** (`05_Comunicacion...`).

> **Regla de coherencia visual:** Cuando se incorporen las 12 capturas en `evidencias_ux_img/`, Olver y Josue deben re-contrastar manualmente los textos planos de `Informacion_IHC/04_UX_Personas_Estilos_y_Pruebas_IO.md` contra las pantallas finales antes de ejecutar `--aprobar`.
