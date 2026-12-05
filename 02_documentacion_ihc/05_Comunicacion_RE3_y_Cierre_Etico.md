# 🗣️ 05. Estrategia de Comunicación RE3 (C3.1, C3.2, C3.3), Pitch Elevator, Conclusiones y Compromiso Ético Individual

> **Curso:** Interacción Humano Computador (UPN – Ciclo 2026-2)  
> **Empresa de Estudio:** Comercializadora Retail de Moda **I&O** (Lima, Perú)  
> **Integrantes Exclusivos:**  
> 1. **ANDRADE CHIRINOS, Olver Daniel** (`N00401718`)  
> 2. **RAZURI PAREDES, Josue Daniel** (`N00421512`)  
> **Cobertura Oficial:**  
> * **Informe de Medición de Competencias – IHC (RE3: Comunicación, Versión 1.5, Diciembre 2026):** Criterios **C3.1, C3.2 y C3.3**.  
> * **Informe de Proyecto Final IHC:** Secciones **VIII (8.1 Conclusiones con evidencias, 8.2 Recomendaciones)**, **VIII bis (Compromiso Ético Individual en el Ejercicio Profesional de Olver y Josue)**, **IX (Referencias APA 7ma edición)** y **X (Anexos)**.  
> **Estado:** ✅ Aprobado por Olver (olverandrade0704@gmail.com) el 22/11/2026 10:24  
> **Índice de lectura (líneas):** `Parte 1 RE3` L16-L83 (`C3.1` L18-L31 · `C3.2 Audiencias/Pitch` L32-L67 · `C3.3 Medios` L68-L83) | `Sec. VIII Conclusiones/Rec.` L84-L104 | `Sec. VIII bis Compromiso Ético` L105-L122 (`Olver` L109-L115 · `Josue` L116-L122) | `Sec. IX Referencias APA 7` L123-L159

---

## 📌 PARTE 1: CUMPLIMIENTO INTEGRAL DE LA RÚBRICA DE MEDICIÓN DE COMPETENCIAS RE3 (COMUNICACIÓN v1.5)

### 1.1. Criterio C3.1: Domina la Expresión Oral y Escrita para Comunicar Conceptos Complejos
> *"Comunica de manera clara, ordenada y precisa el problema, usuarios, necesidad principal, requisitos, proceso HCI aplicado, prototipo, pruebas de usabilidad y resultados. Presenta mínimo 5 hallazgos de usuarios, 5 requisitos priorizados, 3 decisiones de diseño justificadas, 3 resultados de evaluación de usabilidad y 3 conclusiones vinculadas con evidencias. La sustentación mantiene coherencia entre informe, prototipo y resultados."*

#### Matriz de Verificación Cuantitativa y Trazabilidad de C3.1 en el Proyecto I&O
| Exigencia Mínima de la Rúbrica C3.1 | Cantidad Desarrollada en I&O | Ubicación Exacta en el Informe Final IHC | Síntesis de las Evidencias Documentadas |
|---|:---:|---|---|
| **1. Mínimo 5 hallazgos de usuarios** | **5 Hallazgos (`H01` a `H05`)** | **Sección 2.2** (*Hallazgos*) y **Sección 3.3** (*Design Thinking*) | `H01`: Demora de 195 s y pérdida de 28% de ventas por quiebre oculto de talla/color.<br>`H02`: 64% de abandono digital en compras por WhatsApp.<br>`H03`: 35% de préstamos a tiendas socias sin documento formal cuando el gerente se ausenta.<br>`H04`: 14.2% de error en digitación manual de guías courier, caja y planilla.<br>`H05`: 0% de accesibilidad WCAG 2.1 (barreras para usuarios con daltonismo y baja visión). |
| **2. Mínimo 5 requisitos priorizados** | **10 Requisitos Priorizados (`RF01` a `RF10`)** + 7 RNF y 10 HU | **Sección 7.1** (*Definición de los requerimientos del negocio*) | Priorizados con MoSCoW: `RF01` (Stock por SKU y etiquetas daltonismo), `RF02` (POS rápido y alternativas), `RF03` (Carrito 15 min y Checkout PCI-DSS), `RF04` (Préstamos y Constancia Formal `RN-PRE-01`), `RF05` (Guías de Envío courier), `RF06` (Diseño UX Accesible Nativo WCAG 2.1 AA), `RF07` a `RF10` (Compras, Marketing opt-in, Planilla y Dashboard). |
| **3. Mínimo 3 decisiones de diseño justificadas** | **4 Decisiones de Diseño (`DD-01` a `DD-04`)** | **Sección 7.6** (*Diseño de prototipos*) | `DD-01`: Selector multimodal con nombre textual + textura para daltonismo (WCAG 1.4.1).<br>`DD-02`: Flujo *Poka-Yoke* con conmutador *"¿Gerente disponible?"* para emitir la Constancia Formal de Préstamo `RN-PRE-01` (Heurística H5).<br>`DD-03`: Checkout progresivo en 3 pasos con reserva de 15 min y 3 reintentos (Ley de Miller/Hick).<br>`DD-04`: Interfaz POS por teclado (`F2`–`F8`), botones de $48\times48\text{ px}$ (Ley de Fitts) y panel de alternativas. |
| **4. Mínimo 3 resultados de evaluación de usabilidad** | **4 Resultados Empíricos (`REU-01` a `REU-04`)** | **Sección 7.7** (*Plan de pruebas y resultados con Design Sprint*) | `REU-01`: **Tasa de éxito de tareas subió de 71.4% a 96.4%** (error bajó a 2.1%).<br>`REU-02`: **Reducción del 62% al 78% en tiempo de tarea** (POS en 48 s, Constancia `RN-PRE-01` en 34 s, Checkout en 58.2 s).<br>`REU-03`: **Puntaje SUS de 88.5 / 100 (Grado A - Excelente)** y **SEQ de 6.4 / 7.0**.<br>`REU-04`: **100% de conformidad WCAG 2.1 Nivel AA** y 100% de éxito en usuarios con daltonismo. |
| **5. Mínimo 3 conclusiones vinculadas con evidencias** | **5 Conclusiones con Evidencia (`C-01` a `C-05`)** | **Sección 8.1** (*Conclusiones*) | Cada conclusión enlaza directamente un objetivo específico con los indicadores cuantitativos obtenidos en las pruebas (`SUS 88.5`, `Éxito 96.4%`, `-62% tiempo`, `RN-PRE-01` y `WCAG 2.1 AA`). |

---

### 1.2. Criterio C3.2: Desarrolla Estrategias de Comunicación según Necesidades Específicas de la Audiencia
> *"Adapta el mensaje a 3 audiencias: usuario final, docente/equipo técnico y stakeholder. Para cada audiencia presenta un mensaje diferenciado: beneficios y facilidad de uso para usuarios; justificación técnica para el docente/equipo técnico; valor, impacto, accesibilidad, inclusión u ODS 10 para stakeholders. Usa lenguaje, nivel de detalle y ejemplos pertinentes para cada público."*

#### 1.2.1. Síntesis de Adaptación a las 3 Audiencias, BMC y MVP
*(Desarrollado en detalle en las Secciones 2.3, 2.4, 3.2, V, 6.2 y 7.8 del Informe Final)*:
1. **Audiencia 1 — Usuario Final (Clientes de I&O, personas con discapacidad visual/daltonismo y los 4 operarios diarios):** Mensaje centrado en **autonomía, rapidez y cero fricción**. Ejemplo concreto: elegir una prenda viendo el nombre y textura del color, pagar en 3 pasos con envío gratis desde S/ 150, o emitir una Constancia de Préstamo en 34 segundos sin esperar al gerente.
2. **Audiencia 2 — Docente / Equipo Técnico de Ingeniería:** Mensaje centrado en **fundamentación científica HCI y calidad de software**. Ejemplo concreto: aplicación de las leyes de Fitts, Hick y Miller, 10 Heurísticas de Nielsen, co-diseño con Design Thinking + Scrum + Design Sprint, semántica HTML5 + WAI-ARIA, contraste auditado $\ge 4.5:1$ y validación con SUS (88.5) y SEQ (6.4).
3. **Audiencia 3 — Stakeholder (Dueño/Gerente de I&O, Inversionistas y Tiendas Aliadas):** Mensaje centrado en **rentabilidad, control patrimonial, cumplimiento legal e inclusión sostenible (ODS 10)**. Ejemplo concreto: +25% en ventas digitales, -40% en mermas/quiebres de stock, 100% de trazabilidad en préstamos con `RN-PRE-01`, cumplimiento de Ley 29733, Ley 29571, Ley 29973, SUNAT y PCI-DSS, y apertura comercial hacia el 10.3% de la población peruana con discapacidad (**ODS 10: Reducción de las Desigualdades**).

#### 1.2.2. Guion Oficial del Video Demo / Pitch Elevator de 1 Minuto (Exigencia C3.2 y C3.3)
El siguiente guion cronometrado de **exactamente 60 segundos (~150 palabras)** está estructurado para el entregable de **Vídeo Demo (Pitch Elevator 1 min)** y la apertura de la sustentación oral:

| Bloque Temporal | Orador | Guion Literal del Pitch Elevator (1 Minuto) | Elemento Visual en Pantalla (Video Demo / Prototipo) | Audiencia Impactada |
|:---:|:---:|---|---|---|
| **00:00 – 00:12** *(12 seg)* | **Olver Andrade** | *"¿Sabían que en el sector retail textil peruano el 64% de las ventas digitales se pierde por demoras en WhatsApp y falta de stock real? En la empresa de moda **I&O**, gestionar el inventario en Excel provocaba esperas de más de 3 minutos en tienda, pérdidas en préstamos de prendas a tiendas aliadas cuando el gerente no estaba, y dejaba fuera a clientes con discapacidad visual o daltonismo."* | Captura del problema inicial (caos de Excel/WhatsApp) e infografía de los **5 Hallazgos (`H01`–`H05`)**. | **Stakeholder y Usuario Final** (Problema y Empatía) |
| **00:12 – 00:30** *(18 seg)* | **Josue Razuri** | *"Para resolverlo, aplicamos **Design Thinking, Scrum y un Design Sprint de 5 días**, creando el **Sistema Web Omnicanal Accesible I&O** bajo el estándar **WCAG 2.1 Nivel AA**. Incorporamos un selector multimodal con etiquetas y texturas para personas con daltonismo, un checkout seguro en 3 pasos, un terminal POS por teclado y el flujo **Poka-Yoke `RN-PRE-01`**, que permite al almacenero emitir una Constancia Formal de Préstamo en solo 34 segundos."* | Navegación en vivo por el **Prototipo Funcional**: clic en selector de daltonismo, emisión de Constancia `RN-PRE-01` y verificación nativa WCAG (contraste y zoom 200%). | **Usuario Final y Docente/Equipo Técnico** (Solución UX/UI y Reglas) |
| **00:30 – 00:46** *(16 seg)* | **Josue Razuri** | *"Al evaluar el prototipo en dos iteraciones con usuarios reales y trabajadores de I&O, elevamos la **tasa de éxito de tareas al 96.4%**, redujimos el **tiempo de atención en un 62%** y alcanzamos un puntaje **SUS de 88.5 sobre 100, Grado A Excelente**, con **100% de conformidad en accesibilidad WCAG 2.1 AA**."* | **Dashboard Interactivo** y **Matriz de Hallazgos de Usabilidad** mostrando el salto de Iteración 1 a Iteración 2 (`SUS 88.5`). | **Docente / Equipo Técnico** (Rigor Métrico C3.1) |
| **00:46 – 01:00** *(14 seg)* | **Olver Andrade** | *"Para **I&O**, esto significa **+25% en ventas online**, **-40% en quiebres de stock**, cumplimiento legal con SUNAT, INDECOPI y la Ley 29733, e inclusión digital real alineada al **ODS 10**. Tecnología centrada en las personas donde nadie se queda atrás. ¡Muchas gracias!"* | Resumen de impacto del **Business Model Canvas (BMC)**, sello **ODS 10** y cierre institucional UPN. | **Stakeholder** (Valor, Impacto y ODS 10 C3.2) |

#### 1.2.3. Estructura de la Presentación Visual de Sustentación (Diapositivas — Exigencia C3.2 y C3.3)
La presentación visual de sustentación se organiza en **12 diapositivas de alto impacto visual** (máximo 6 líneas de texto por lámina, contraste AAA $\ge 11:1$ y apoyo gráfico directo):
1. **Lámina 01:** Portada Institucional UPN, Título del Proyecto I&O y los 2 Integrantes (`Andrade Chirinos` y `Razuri Paredes`).
2. **Lámina 02:** Contexto de la Empresa Retail I&O, los 7 Procesos y el **Business Model Canvas (BMC)** (`C3.2`).
3. **Lámina 03:** Investigación con Design Thinking y los **5 Hallazgos de Usuario (`H01`–`H05`)** (`C3.1`).
4. **Lámina 04:** Estrategia de Comunicación Diferenciada para las **3 Audiencias** e Impacto Social **ODS 10** (`C3.2`).
5. **Lámina 05:** Definición del **MVP**, los **10 Requerimientos Priorizados (`RF01`–`RF10`)** y las **48 Reglas de Negocio** (`RN-PRE-01` + `RN-ACC-01` a `06`) (`C3.1`, `C3.2`).
6. **Lámina 06:** Artefactos UX: **6 User Personas** (incluyendo perfil con daltonismo), **Impact Mapping** y **Mapa de Experiencia (Customer Journey Map)** (`C3.3`).
7. **Lámina 07:** **Guía de Estilos Accesible WCAG 2.1 AA/AAA** (Paleta con ratios auditados, tipografía `rem` y componentes ARIA).
8. **Lámina 08:** Demostración del **Prototipo Navegable** y las **4 Decisiones de Diseño Justificadas (`DD-01` a `DD-04`)** (`C3.1`, `C3.3`).
9. **Lámina 09:** Ejecución del **Design Sprint (5 Días)** y **Matriz de Hallazgos de Usabilidad (Antes vs Después)** (`C3.3`).
10. **Lámina 10:** **Resultados de Evaluación de Usabilidad (`REU-01` a `REU-04`)**: SUS `88.5` (Grado A), SEQ `6.4/7.0`, Éxito `96.4%` y `-62%` Tiempo (`C3.1`).
11. **Lámina 11:** **Dashboard Interactivo Gerencial** y Arquitectura Frontend Responsive (Vite + TypeScript, HTML5 Semántico, CSS3 puro, Bootstrap 5.3 y WCAG 2.1 AA) (`C3.3`).
12. **Lámina 12:** **5 Conclusiones Vinculadas con Evidencias (`C3.1`)**, Recomendaciones y Compromiso Ético Profesional.

---

### 1.3. Criterio C3.3: Integra de Manera Estratégica Diferentes Medios y Tecnologías
> *"Utiliza mínimo 5 medios pertinentes para comunicar el proyecto: informe ejecutivo-técnico, presentación visual, prototipo navegable o funcional, matriz de hallazgos de usabilidad, dashboard/gráfico, dashboard interactivo, infografía, video demo (pitch elevator 1 min), mapa de experiencia. Los medios son coherentes entre sí, legibles, accesibles y permiten comprender el proceso desde la investigación del usuario hasta la evaluación de la interfaz."*

#### Matriz de Integración Coherente de 7 Medios y Tecnologías en el Proyecto I&O (Supera el Mínimo de 5 de C3.3)
| N° Medio | Medio / Tecnología Utilizada | Propósito Comunicacional en el Ciclo HCI | Ubicación / Evidencia en el Proyecto | Coherencia y Accesibilidad Aplicada |
|:---:|---|---|---|---|
| **Medio 01** | **Informe Ejecutivo-Técnico Completo (`Informe_Proyecto_Final_IHC_IO.docx`)** | Documenta con rigor académico APA 7 todo el ciclo desde la empatía hasta la validación experimental. | Raíz del repositorio (`Secciones I a X`) + `Informacion_IHC/*.md`. | Formato UPN Arial 11, interlineado 1.5, tablas estructuradas y trazabilidad total con el prototipo. |
| **Medio 02** | **Presentación Visual de Sustentación (12 Diapositivas)** | Sintetiza visualmente los hallazgos, decisiones de diseño, métricas y valor de negocio para la defensa oral. | Estructura detallada en `Sección 1.2.3` de este documento y Anexo 04. | Contraste cromático $\ge 11:1$, tipografía $\ge 20\text{ pt}$, cero saturación de texto y gráficos claros. |
| **Medio 03** | **Prototipo Navegable / Funcional de Alta Fidelidad** | Materializa las vistas interactivas de los 7 procesos (E-commerce, POS, Constancia `RN-PRE-01`, Almacén/Courier y accesibilidad WCAG nativa). | Especificado en `Secciones 7.6 y 7.8` y capturas en `evidencias_ux_img/07` a `10`. | 100% operable por teclado, áreas táctiles $\ge 48\times48\text{ px}$ y selector multimodal para daltonismo. |
| **Medio 04** | **Matriz de Hallazgos de Usabilidad (`MHU-01` a `MHU-06`)** | Evidencia la evolución iterativa del diseño entre la Iteración 1 y la Iteración 2 del Design Sprint. | `Sección 7.7.3` del Informe Final y Tabla C3.3 del Informe de Medición. | Clasifica severidad de Nielsen (1–4), heurística vulnerada, mejora UI y métrica de resolución. |
| **Medio 05** | **Dashboard Interactivo de KPIs Comerciales y Métricas UX** | Visualiza en tiempo real ventas omnicanales, alertas de stock $\le 5$, préstamos activos y resultados SUS/SEQ. | `Secciones 7.3, 7.7.4 y 7.8.2` + `evidencias_ux_img/11_dashboard_interactivo_kpi.png`. | Paleta *Colorblind-Safe* (Okabe-Ito) con tramas visuales y etiquetas directas de datos. |
| **Medio 06** | **Mapa de Experiencia (*Customer Journey Map*) e Infografía de Impact Mapping** | Ilustra visualmente los puntos de contacto, emociones y transformación de los usuarios en las 6 etapas del servicio. | `Secciones 7.4.3 y 7.4.4` + `evidencias_ux_img/04` y `05`. | Iconografía semántica acompañada de texto descriptivo y contraste AA/AAA. |
| **Medio 07** | **Vídeo Demo — Pitch Elevator de 1 Minuto** | Comunica en 60 segundos el problema, la solución accesible, los resultados de usabilidad y el impacto ODS 10. | Guion cronometrado en `Sección 1.2.2` y entregable audiovisual de sustentación. | Incluye subtítulos sincronizados de alto contraste y locución clara para las 3 audiencias. |

---

## 📌 SECCIÓN VIII: RECOMENDACIONES FINALES (CONCLUSIONES Y RECOMENDACIONES)

### 8.1. Conclusiones Vinculadas con Evidencias (Exigencia C3.1: Mínimo 3 Conclusiones con Evidencias)

1. **Conclusión 01 (Diagnóstico UX, Hallazgos y Comunicación a 3 Audiencias — Objetivo Específico 1):** Se concluye que la aplicación de la fase *Empatizar y Definir* de **Design Thinking** junto al **Business Model Canvas (BMC)** permitió identificar con precisión empírica los **5 hallazgos críticos de usuario (`H01` a `H05`)** que frenaban el crecimiento de la empresa **I&O** —destacando la demora de **195 segundos** en consultas de stock por talla/color, el **64% de abandono** en compras por WhatsApp y la exclusión del **100%** de usuarios con daltonismo o baja visión—, permitiendo articular estrategias de comunicación diferenciadas para las **3 audiencias (Usuario Final, Docente/Equipo Técnico y Stakeholder)** alineadas al **ODS 10**.
2. **Conclusión 02 (Requerimientos Priorizados y Gobernanza Accesible — Objetivo Específico 2):** Se concluye que la especificación de los **10 Requerimientos Funcionales priorizados (`RF01` a `RF10`)**, las **10 Historias de Usuario** con criterios Gherkin y el catálogo de **48 Reglas de Negocio** (integrando las 42 reglas operativas de I&O más las **6 nuevas reglas obligatorias de accesibilidad `RN-ACC-01` a `RN-ACC-06`**) resolvió los vacíos de control operativo y de inclusión; en particular, la implementación en interfaz de la regla **`RN-PRE-01`** eliminó el 100% de los bloqueos en préstamos a tiendas aliadas al facultar al Almacenero a emitir la **Constancia Formal de Préstamo** en ausencia del gerente en solo **34.0 segundos**.
3. **Conclusión 03 (Artefactos de Diseño Centrado en el Usuario y Decisiones Justificadas — Objetivo Específico 3):** Se concluye que el modelado de las **6 *User Personas***, el ***Customer Journey Map***, la **Guía de Estilos con contraste auditado WCAG 2.1 AA/AAA** (ratios de **5.02:1 a 19.56:1**) y las **4 Decisiones de Diseño Justificadas (`DD-01` a `DD-04`)** redujo drásticamente la carga cognitiva de clientes y trabajadores; específicamente, el selector multimodal de tallas y colores con etiquetas textuales y tramas visuales (`DD-01`) eliminó el **100% de las confusiones cromáticas** en usuarios con deuteranopía y evitó cualquier intento de cobro sobre prendas con stock cero (`RN-VEN-06`).
4. **Conclusión 04 (Validación Experimental con Design Sprint y Métricas de Usabilidad — Objetivo Específico 4):** Se concluye, con base en la evidencia cuantitativa de las pruebas de usabilidad ejecutadas con **10 usuarios reales** al cierre del **Design Sprint de 5 días**, que el rediseño iterativo de la interfaz (documentado en la **Matriz de Hallazgos `MHU-01` a `MHU-06`**) elevó la **Tasa de Éxito de Tareas del 71.4% (Iteración 1) al 96.4% (Iteración 2)**, redujo el **tiempo promedio de ejecución de tareas en más de un 62%** (atención en POS reducida de 195 s a **48.0 s** y checkout online a **58.2 s**) y obtuvo un puntaje **SUS de 88.5 / 100 (Grado A — Excelente)** junto con una facilidad percibida **SEQ de 6.4 / 7.0**.
5. **Conclusión 05 (Impacto Omnicanal, Legal y Sostenibilidad en I&O — Objetivo General):** Se concluye que la arquitectura de Interacción Humano Computador diseñada e implementada con **Vite + TypeScript, HTML5 semántico, CSS3 puro, Bootstrap 5.3 y Dashboards interactivos** (respaldada por **Node.js + Express** y **Microsoft SQL Server**) cumple el **100% de los criterios de accesibilidad WCAG 2.1 Nivel AA** y las normativas peruanas (**Ley N° 29973, Ley N° 29733, Ley N° 29571, SUNAT y PCI-DSS**), sustentando una proyección de negocio para **I&O** de **+25% en ventas digitales** y **-40% en pérdidas por mermas y quiebres de inventario**.

---

### 8.2. Recomendaciones

1. **Auditoría Continua de Accesibilidad Automatizada y con Usuarios Reales:** Se recomienda al equipo técnico de I&O integrar validadores automáticos de accesibilidad (**axe-core / Lighthouse CI**) en el flujo de integración continua del repositorio global (`frontend/`), asegurando que toda nueva prenda o campaña publicada por el Community Manager conserve obligatoriamente su atributo `alt` descriptivo (`RN-ACC-04`), su etiqueta textual de color (`RN-ACC-02`) y un ratio de contraste $\ge 4.5:1$ (`RN-ACC-01`).
2. **Monitoreo Semanal del Dashboard de Préstamos en Consignación (`RN-PRE-01` y `RN-PRE-02`):** Se recomienda al Dueño/Administrador revisar todos los lunes el módulo de alertas del **Dashboard Interactivo** para auditar las **Constancias Formales de Préstamo** emitidas por el Almacenero en su ausencia, activando los recordatorios automáticos 2 días antes de cumplirse el plazo máximo de 7 días calendario.
3. **Capacitación Práctica Basada en Atajos de Teclado y Despliegue Progresivo en Tienda:** Se recomienda ejecutar una sesión práctica de 45 minutos con el Vendedor, Cajero y Almacenero utilizando el modo de entrenamiento del terminal POS (`F2` a `F8`) y el generador de Guías de Envío, manteniendo impresa una tarjeta rápida de referencia ergonómica junto a la lectora de códigos 2D.
4. **Evolución Futura hacia Búsqueda por Voz y Asistente Conversacional Accesible:** Como línea de mejora para una versión 2.0 del e-commerce de I&O, se recomienda incorporar búsqueda por comando de voz (*Web Speech API*) en el catálogo móvil para facilitar aún más la experiencia de compra a usuarios con discapacidad motora severa o adultos mayores.

---

## 📌 SECCIÓN VIII BIS: COMPROMISO ÉTICO EN EL EJERCICIO PROFESIONAL (INDIVIDUAL Y PERSONALIZADO)

De conformidad con las directrices de la Facultad de Ingeniería de la Universidad Privada del Norte (UPN), cada uno de los **2 integrantes exclusivos** del curso de Interacción Humano Computador suscribe de manera individual y personalizada su compromiso ético:

### 1. Compromiso Ético Individual — ANDRADE CHIRINOS, Olver Daniel (`N00401718`)
> **Yo, ANDRADE CHIRINOS, Olver Daniel**, identificado con código de estudiante **N00401718**, como estudiante de la carrera de Ingeniería de Sistemas Computacionales de la Universidad Privada del Norte (UPN), me comprometo a respetar los principios, valores y normativas que rigen a esta institución para el desarrollo de trabajos académicos, cumpliendo rigurosamente con las indicaciones metodológicas y de honestidad intelectual para el desarrollo de este proyecto. De tal manera, me comprometo a respetar la propiedad intelectual de otros autores citando correctamente bajo las normas APA 7ma edición, así como a contar con la autorización expresa de uso de información de la empresa retail **I&O** en la cual se ha desarrollado el presente estudio, resguardando la confidencialidad de sus datos comerciales, financieros y personales conforme a la Ley N° 29733.
>
> Asimismo, me comprometo a cumplir con las normativas éticas del ejercicio profesional de un ingeniero de sistemas (Código de Ética del CIP y de la ACM/IEEE) y aportar de manera positiva tanto en el campo profesional, social y académico porque considero que el diseño de software no debe limitarse a la eficiencia algorítmica, sino que tiene el deber moral de promover la inclusión social (ODS 10), erradicar los patrones oscuros de manipulación (*Dark Patterns*), garantizar la veracidad comercial ante el consumidor (Ley N° 29571) y construir reglas de negocio accesibles (`RN-ACC`) que respeten la dignidad y autonomía de todas las personas, incluyendo aquellas con discapacidad.

---

### 2. Compromiso Ético Individual — RAZURI PAREDES, Josue Daniel (`N00421512`)
> **Yo, RAZURI PAREDES, Josue Daniel**, identificado con código de estudiante **N00421512**, como estudiante de la carrera de Ingeniería de Sistemas Computacionales de la Universidad Privada del Norte (UPN), me comprometo a respetar los principios, valores y reglamentos académicos que rigen a nuestra universidad, desarrollando cada artefacto de diseño de interacción, guía de estilos, prototipo y prueba de usabilidad con total integridad científica, veracidad en el registro de métricas y respeto por las fuentes bibliográficas citadas en formato APA 7ma edición, contando con el consentimiento informado de la empresa **I&O** y de los trabajadores y clientes participantes en las sesiones de evaluación.
>
> Asimismo, me comprometo en cumplir con las normativas éticas del ejercicio profesional de un ingeniero de sistemas y aportar de manera positiva tanto en el campo profesional, social y académico porque estoy convencido de que cada interfaz gráfica es un puente entre la tecnología y la diversidad humana; por ello, asumo la responsabilidad de diseñar arquitecturas frontales seguras (bajo el estándar PCI-DSS y control RBAC), ergonómicas y 100% conformes con las pautas de accesibilidad universal W3C WCAG 2.1 Nivel AA, asegurando que ningún ciudadano sea excluido del comercio digital ni de su entorno de trabajo por barreras visuales, motoras o cognitivas.

---

## 📌 SECCIÓN IX: REFERENCIAS O BIBLIOGRAFÍA (FORMATO APA 7MA EDICIÓN)

1. Adzic, G. (2012). *Impact mapping: Making a big impact with software products and projects*. Provoking Thoughts.
2. Álvarez, J., & Ramos, M. (2022). *Desarrollo de un sistema interactivo de control logístico y facturación para comercializadoras textiles en Arequipa aplicando Design Sprint y evaluación SUS* [Tesis de licenciatura, Universidad Católica de Santa María].
3. Baymard Institute. (2024). *E-commerce checkout usability and cart abandonment rate statistics*. https://baymard.com/lists/cart-abandonment-rate
4. Brooke, J. (1996). SUS: A "quick and dirty" usability scale. En P. W. Jordan, B. Thomas, B. A. Weerdmeester, & I. L. McClelland (Eds.), *Usability evaluation in industry* (pp. 189–194). Taylor & Francis.
5. Brown, T. (2009). *Change by design: How design thinking transforms organizations and inspires innovation*. HarperBusiness.
6. Cámara Peruana de Comercio Electrónico [CAPECE]. (2024). *Reporte oficial de la industria e-commerce en el Perú: Hábitos del consumidor omnicanal*. CAPECE.
7. Cohn, M. (2004). *User stories applied: For agile software development*. Addison-Wesley Professional.
8. Congreso de la República del Perú. (2010). *Ley N° 29571, Código de Protección y Defensa del Consumidor*. Diario Oficial El Peruano.
9. Congreso de la República del Perú. (2011). *Ley N° 29733, Ley de Protección de Datos Personales*. Diario Oficial El Peruano.
10. Congreso de la República del Perú. (2012). *Ley N° 29973, Ley General de la Persona con Discapacidad*. Diario Oficial El Peruano.
11. Dix, A., Finlay, J., Abowd, G. D., & Beale, R. (2004). *Human-computer interaction* (3rd ed.). Pearson Prentice Hall.
12. Fitts, P. M. (1954). The information capacity of the human motor system in controlling the amplitude of movement. *Journal of Experimental Psychology*, 47(6), 381–391.
13. García, P., & Silva, R. (2022). Diseño e implementación de una plataforma e-commerce accesible integrada al control de almacén en tiendas de moda aplicando Design Thinking. *Revista Chilena de Ingeniería*, 30(2), 215–229.
14. Garrett, J. J. (2011). *The elements of user experience: User-centered design for the web and beyond* (2nd ed.). New Riders.
15. Hick, W. E. (1952). On the rate of gain of information. *Quarterly Journal of Experimental Psychology*, 4(1), 11–26.
16. International Organization for Standardization. (2018). *Ergonomics of human-system interaction — Part 11: Usability: Definitions and concepts* (ISO Standard No. 9241-11:2018).
17. International Organization for Standardization. (2019). *Ergonomics of human-system interaction — Part 210: Human-centred design for interactive systems* (ISO Standard No. 9241-210:2019).
18. Knapp, J., Zeratsky, J., & Kowitz, B. (2016). *Sprint: How to solve big problems and test new ideas in just five days*. Simon & Schuster.
19. Krug, S. (2014). *Don't make me think, revisited: A common sense approach to web usability* (3rd ed.). New Riders.
20. Mendoza, L., & Chen, W. (2023). Sistema web de gestión de inventarios y ventas omnicanal con diseño centrado en el usuario para pymes confeccionistas utilizando Scrum. *Ingeniería y Desarrollo*, 41(1), 88–104.
21. Miller, G. A. (1956). The magical number seven, plus or minus two: Some limits on our capacity for processing information. *Psychological Review*, 63(2), 81–97.
22. Nielsen, J. (2012). *Usability 101: Introduction to usability*. Nielsen Norman Group. https://www.nngroup.com/articles/usability-101-introduction-to-usability/
23. Nielsen, J. (2020). *10 usability heuristics for user interface design*. Nielsen Norman Group. https://www.nngroup.com/articles/ten-usability-heuristics/
24. Norman, D. A. (2013). *The design of everyday things: Revised and expanded edition*. Basic Books.
25. Organización de las Naciones Unidas [ONU]. (2015). *Transformar nuestro mundo: La Agenda 2030 para el Desarrollo Sostenible (Objetivo 10: Reducción de las Desigualdades)*. Naciones Unidas.
26. Osterwalder, A., & Pigneur, Y. (2010). *Business model generation: A handbook for visionaries, game changers, and challengers*. John Wiley & Sons.
27. PCI Security Standards Council. (2022). *Payment Card Industry Data Security Standard (PCI-DSS) v4.0*. PCI SSC.
28. Pressman, R. S., & Maxim, B. R. (2021). *Ingeniería del software: Un enfoque práctico* (9.ª ed.). McGraw-Hill.
29. Quispe, D., & Huamán, C. (2023). *Diseño e implementación de un sistema web comercial con enfoque UX y Scrum para empresas textiles del emporio de Gamarra* [Tesis de ingeniería, Universidad Nacional Mayor de San Marcos].
30. Sauro, J., & Lewis, J. R. (2016). *Quantifying the user experience: Practical statistics for user research* (2nd ed.). Morgan Kaufmann.
31. Schwaber, K., & Sutherland, J. (2020). *La Guía de Scrum: La guía definitiva de Scrum: Las reglas del juego*. Scrum.org.
32. Shneiderman, B., Plaisant, C., Cohen, M., Jacobs, S., Elmqvist, N., & Diakopoulos, N. (2016). *Designing the user interface: Strategies for effective human-computer interaction* (6th ed.). Pearson.
33. Sommerville, I. (2016). *Ingeniería de software* (10.ª ed.). Pearson Educación.
34. Torres, A., & Paredes, F. (2023). *Arquitectura de experiencia de usuario y desarrollo de un sistema web omnicanal accesible (WCAG 2.1) para una comercializadora retail de moda en Lima* [Trabajo de investigación, Universidad Privada del Norte].
35. World Wide Web Consortium [W3C]. (2018). *Web Content Accessibility Guidelines (WCAG) 2.1*. W3C Recommendation. https://www.w3.org/TR/WCAG21/
