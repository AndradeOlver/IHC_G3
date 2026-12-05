# 📚 02. Bases Teóricas de IHC, Herramientas de Ingeniería y Generación de Soluciones (MVP y Cronograma)

> **Curso:** Interacción Humano Computador (UPN – Ciclo 2026-2)  
> **Empresa de Estudio:** Comercializadora Retail de Moda **I&O** (Lima, Perú)  
> **Integrantes Exclusivos:**  
> 1. **ANDRADE CHIRINOS, Olver Daniel** (`N00401718`)  
> 2. **RAZURI PAREDES, Josue Daniel** (`N00421512`)  
> **Cobertura del Informe Final IHC:** Secciones **IV (Bases Teóricas 4.1 a 4.7)**, **V (Herramientas de Ingeniería 5.1 y 5.2)** y **VI (Generación de Soluciones: 6.1 Alternativas, 6.2 MVP con Design Thinking y 6.3 Cronograma)**.  
> **Vínculo RE3:** Cubre las evidencias de **C3.1** (`6.1 Alternativas de solución`) y **C3.2** (`V. Herramientas de Ingeniería` y `6.2 MVP`).  
> **Estado:** ✅ Aprobado por Olver (olverandrade0704@gmail.com) el 26/11/2026 22:06  
> **Índice de lectura (líneas):** `Sec. IV Bases Teóricas` L15-L114 (`4.1 IHC` L17-L36 · `4.2 Usabilidad` L37-L71 · `4.3–4.7` L72-L114) | `Sec. V Herramientas` L115-L145 (`5.1` L117-L131 · `5.2` L132-L145) | `Sec. VI Soluciones` L146-L202 (`6.1 Alternativas` L148-L166 · `6.2 MVP` L167-L180 · `6.3 Cronograma` L181-L202)
> **Delimitación 24/11/2026 y Alineación 27/11/2026 (`main`):** la evidencia de accesibilidad WCAG 2.1 AA y ODS 10 se ubica en la tienda del comprador (`index.html`, perfil `AN01`) bajo la identidad **Espresso & Piedra** (`tokens.css`). El MVP-05 (`admin.html`, `marketing.html`, `almacen.html` y módulos POS de `TN01`–`TN05`) y `acceso.html` se rigen por rapidez operativa y etiquetas directas, sin Modo Daltonismo, tramas SVG ni anuncios inclusivos, cubriendo las **8 vistas HTML implementadas** en `frontend/`.

---

## 📌 SECCIÓN IV: BASES TEÓRICAS

### 4.1. Interacción Humano Computador (IHC / HCI)

#### 4.1.1. Evolución Histórica e Importancia en la Ingeniería de Sistemas
La **Interacción Humano Computador (IHC)** —*Human-Computer Interaction (HCI)*— es la disciplina científica y de ingeniería dedicada al diseño, evaluación e implementación de sistemas computacionales interactivos para el uso humano, así como al estudio de los fenómenos más significativos que los rodean (ACM SIGCHI, 1992; Dix et al., 2004). Su evolución atraviesa cuatro paradigmas fundamentales:
1. **Interfaces por lotes y línea de comandos (CLI, años 1960–1970):** Interacción reservada a especialistas mediante instrucciones textuales memorizadas con altísima carga cognitiva.
2. **Interfaces Gráficas de Usuario (GUI) y metáfora WIMP (años 1980–1990):** Impulsadas por Xerox PARC, Apple y Microsoft (*Windows, Icons, Menus, Pointer*), introduciendo la manipulación directa (Shneiderman, 1983).
3. **Computación ubicua, web social y diseño móvil táctil (años 2000–2015):** Transición hacia pantallas multitoque, diseño adaptativo (*Responsive Web Design*) y priorización de la experiencia de usuario (UX).
4. **Interfaces inclusivas, omnicanales y centradas en la diversidad humana (2016–Actualidad):** Integración de accesibilidad universal (W3C WCAG 2.1/2.2), diseño ético, micro-interacciones predictivas y omnicanalidad física-digital (*phygital*).

En el contexto de la empresa retail **I&O**, la IHC resulta determinante porque un sistema técnicamente funcional en su base de datos fracasa si su interfaz confunde al cajero en hora punta, oculta el estado del stock al vendedor o impide que un cliente con daltonismo distinga el color de una prenda en el catálogo web.

#### 4.1.2. Fundamentos Visuales y Leyes de Percepción de la Gestalt en IHC
El procesamiento visual humano organiza los estímulos de una pantalla antes de leer el detalle textual. El diseño de las interfaces de I&O se sustenta en cinco principios de la psicología de la **Gestalt** y leyes perceptuales:
* **Ley de Proximidad:** Los elementos cercanos se perciben como pertenecientes a un mismo grupo funcional (e.g., agrupar selector de talla, selector de color con etiqueta textual e indicador de disponibilidad (disponible / no disponible) de una prenda en una misma tarjeta visual).
* **Ley de Similitud:** Los controles que comparten forma, color y tipografía comunican una misma función (e.g., todos los botones primarios de acción transaccional mantienen el mismo estilo visual y área táctil $\ge 44\times44\text{ px}$).
* **Ley de Región Común (Cerramiento):** El uso de contenedores con bordes sutiles y contraste de fondo delimita claramente zonas operativas críticas (como separar la tabla de ítems del carrito del resumen de IGV y total a pagar en el POS).
* **Jerarquía Visual y Escaneo en Patrón F / Z:** Disposición de los elementos críticos (nombre de prenda, precio con IGV, estado de disponibilidad y botón de acción principal) siguiendo el recorrido ocular natural del usuario.

---

### 4.2. Usabilidad en las Aplicaciones de Software

#### 4.2.1. Definición Normativa (ISO 9241-11) y Atributos de Nielsen
De acuerdo con el estándar internacional **ISO 9241-11:2018**, la usabilidad se define como *"el grado en que un sistema, producto o servicio puede ser utilizado por usuarios específicos para alcanzar objetivos específicos con **efectividad**, **eficiencia** y **satisfacción** en un contexto de uso determinado"*. Por su parte, **Jakob Nielsen (2012)** desglosa la usabilidad en cinco atributos medibles:
1. **Facilidad de aprendizaje (*Learnability*):** Qué tan rápido un nuevo vendedor o cliente de I&O logra completar su primera venta o compra sin entrenamiento previo.
2. **Eficiencia (*Efficiency*):** Velocidad con la que un usuario experimentado despacha una guía de envío o emite una constancia de préstamo (`RN-PRE-01`).
3. **Memorabilidad (*Memorability*):** Facilidad para recordar cómo usar el módulo de planilla o compras tras varias semanas sin abrirlo.
4. **Prevención y recuperación ante errores (*Errors*):** Minimización de errores humanos (como vender stock cero o ingresar RUC inválido) y facilidad para corregirlos.
5. **Satisfacción subjetiva (*Satisfaction*):** Comodidad y agrado percibidos durante la interacción, cuantificados mediante la escala **SUS**.

#### 4.2.2. Preceptos Psicológicos, Cognitivos y Leyes Cuantitativas de Interacción
El diseño de las pantallas de I&O aplica cuatro leyes psicofísicas y cognitivas fundamentales:
* **Ley de Fitts (1954):** El tiempo $T$ requerido para mover el puntero o dedo hacia un objetivo visual es función de la distancia $D$ y del ancho del objetivo $W$:
  $$T = a + b \log_2\left(1 + \frac{D}{W}\right)$$
  *Aplicación en I&O:* Los selectores de tallas en la tienda (`.io-size-btn`, `--touch-tactile`), los botones principales de cobro en POS (`.pos-btn-lg`, `.pos-method-btn`) y los controles primarios de acceso (`.io-access-tab`, `.io-access-submit`) utilizan dimensiones amplias ($\ge 48\text{ px}$ de alto), mientras los controles estándar de tienda y administración usan un mínimo de $\ge 44\text{ px}$ (`--touch-min`), reduciendo el tiempo motor y los toques accidentales.
* **Ley de Hick-Hyman (1952):** El tiempo de reacción $T$ para tomar una decisión aumenta logarítmicamente con el número de alternativas $n$:
  $$T = b \log_2(n + 1)$$
  *Aplicación en I&O:* En lugar de mostrar una lista abrumadora de 200 combinaciones de prendas, el catálogo filtra progresivamente por categoría, talla y color, y el menú lateral/barra de cada trabajador muestra únicamente los módulos de su rol (**RBAC**).
* **Ley de Miller (1956) y Carga Cognitiva:** La memoria de trabajo humana retiene alrededor de $7 \pm 2$ bloques de información (*chunks*) simultáneos. Por ello, la especificación del checkout online de I&O se divide en **3 pasos simples** (1. Datos y Envío, 2. Método de Pago, 3. Confirmación; en el prototipo `frontend/` actual, `index.html` implementa la bolsa lateral con reserva de 15 minutos y un disparador demo `cart-checkout` en `main.ts`, quedando el formulario en 3 pasos especificado para su integración con el backend).
* **Umbral de Doherty (1982):** La productividad y satisfacción del usuario se maximizan cuando el sistema responde en menos de **400 ms** (y nunca supera los 2.0 segundos en transacciones con servidor), mostrando esqueletos de carga (*skeleton loaders*) e indicadores de progreso accesibles (`aria-busy="true"`).

#### 4.2.3. Vocabulario Conceptual para Analizar la Interacción Humano-Software (Norman, 2013)
Siguiendo la teoría de la acción de **Donald Norman** (*The Design of Everyday Things*, 2013), el análisis y diseño de la interfaz de I&O emplea seis conceptos nucleares:

| Concepto HCI | Definición Teórica (Norman, 2013) | Aplicación Directa en el Sistema Omnicanal I&O |
|---|---|---|
| **1. Affordance (Prestación)** | Relación entre las propiedades de un objeto y las capacidades del agente que determina cómo podría ser utilizado dicho objeto. | Las tarjetas de producto, botones de talla y controles del carrito están diseñados para ser percibidos inmediatamente como elementos accionables, clicables o arrastrables. |
| **2. Signifiers (Significantes)** | Señales perceptibles (visuales, auditivas o táctiles) que comunican dónde y cómo debe ejecutarse la acción. | Iconos acompañados de texto explícito (`Agregar a la bolsa`), cursores diferenciados, anillo de foco doble de `2px` terracota (`#C98A7B`) + banda interior espresso `2px` (`#261E1B`; `3px #FFFF00` en modo alto contraste/daltonismo) y nombre textual visible del color en cada prenda con tramas SVG activables mediante el switch *Daltonismo y Lectura Ampliada*. |
| **3. Modelo Conceptual (Modelo Mental)** | Representación interna que el usuario construye sobre cómo funciona el sistema a partir de la *Imagen del Sistema*. | El módulo de tienda usa la metáfora familiar de "Bolsa de Compras" y el módulo de consignación replica digitalmente el formato mental de la **Constancia de Préstamo** que el almacenero ya conoce. |
| **4. Retroalimentación (*Feedback*)** | Comunicación inmediata y clara del resultado de una acción ejecutada por el usuario. | Notificaciones *toast* y regiones `aria-live` en `index.html`, cambio instantáneo del estado al reservar una prenda (el stock exacto se gestiona en las vistas internas del personal) y máquina de 6 estados de despacho implementada en `almacen.html` (lista para reflejarse al comprador al conectar el backend, `RN-ECO-04`). |
| **5. Mapeo Natural (*Mapping*)** | Relación espacial y lógica entre los controles de la interfaz y sus efectos en el mundo real. | La grilla de tallas (`XS`, `S`, `M`, `L`, `XL`) se ordena de menor a mayor de izquierda a derecha, y el tablero Kanban de envíos sigue el orden cronológico de preparación a entrega. |
| **6. Restricciones (*Constraints*)** | Límites físicos, lógicos, semánticos o culturales que impiden que el usuario seleccione acciones inválidas o peligrosas (*Poka-Yoke*). | Deshabilitación automática (`disabled` + `aria-disabled="true"`) de tallas con stock cero (`RN-VEN-06`), bloqueo de descuentos mayores al 10% sin clave de gerente (`RN-VEN-03`) y validación de RUC de 11 dígitos antes de emitir Factura (`RN-TRI-02`). |

---

### 4.3. Metodologías Ágiles y Herramientas Centradas en el Usuario

El proyecto articula de forma sinérgica cuatro marcos de trabajo ágiles y estratégicos:
1. **Design Thinking (Brown, 2009):** Metodología centrada en el ser humano estructurada en 5 etapas no lineales (**Empatizar, Definir, Idear, Prototipar y Testear**). Permite comprender profundamente las frustraciones de los clientes y trabajadores de I&O antes de escribir código.
2. **Business Model Canvas — BMC (Osterwalder & Pigneur, 2010):** Herramienta visual estratégica de 9 bloques que conecta la experiencia de usuario y los canales digitales con la propuesta de valor, los socios clave (proveedores, courier, pasarela, tiendas aliadas) y la sostenibilidad económica.
3. **Scrum (Schwaber & Sutherland, 2020):** Marco ágil iterativo e incremental basado en *Sprints*, roles definidos (*Product Owner*, *Scrum Master*, *Developers*) y artefactos (*Product Backlog* de Historias de Usuario, *Sprint Backlog* e *Incremento* verificable).
4. **Design Sprint (Knapp, Zeratsky, & Kowitz, 2016 — Google Ventures):** Proceso intensivo de **5 días** (*Lunes: Mapear, Martes: Bocetar, Miércoles: Decidir, Jueves: Prototipar, Viernes: Probar con 5 usuarios reales*) que comprime meses de debate en una validación empírica rápida de los flujos más riesgosos del sistema.

---

### 4.4. Métricas de Usabilidad
Las métricas de usabilidad permiten cuantificar objetiva y subjetivamente el desempeño de la interacción humano-computador (Sauro & Lewis, 2016):
* **Métricas de Efectividad:** *Tasa de Éxito de la Tarea (Task Completion Rate)* y *Número/Tasa de Errores cometidos por tarea*.
* **Métricas de Eficiencia:** *Tiempo en la Tarea (Time on Task)* y *Eficiencia Relativa Basada en el Tiempo*.
* **Métricas de Satisfacción Post-Tarea y Post-Prueba:**
  * **SEQ (*Single Ease Question*):** Pregunta única de 1 a 7 puntos aplicada inmediatamente después de cada tarea para evaluar su dificultad percibida.
  * **SUS (*System Usability Scale* — Brooke, 1996):** Cuestionario estandarizado de 10 ítems Likert (1 a 5) que arroja un puntaje global de **0 a 100** (donde $\ge 68$ es aceptable y $\ge 80.3$ corresponde al **Grado A - Excelente**).
* **Métricas de Accesibilidad Inclusiva:** Porcentaje de criterios de éxito aprobados según el estándar **W3C WCAG 2.1 Niveles A y AA** (contraste cromático, navegabilidad por teclado y compatibilidad con tecnologías de asistencia).

---

### 4.5. Experiencia de Usuario (UX)
La norma **ISO 9241-210:2019** define la **Experiencia de Usuario (UX)** como *"las percepciones y respuestas de una persona que resultan del uso y/o del uso anticipado de un sistema, producto o servicio"*.
* **Proceso y Dimensiones (Panal de UX de Peter Morville, 2004):** Un producto digital alcanza una UX integral cuando es simultáneamente **Útil**, **Usable**, **Deseable**, **Encontrable (*Findable*)**, **Accesible**, **Creíble** y **Valioso**.
* **Los 5 Planos de Jesse James Garrett (2011):** El diseño UX de I&O progresa desde lo abstracto hacia lo concreto a través de: (1) *Estrategia* (objetivos de negocio I&O y necesidades de usuario), (2) *Alcance* (requerimientos funcionales y reglas), (3) *Estructura* (arquitectura de información y flujos), (4) *Esqueleto* (wireframes y navegación) y (5) *Superficie* (guía de estilos visual y prototipo de alta fidelidad).
* **Ventajas:** Incrementa la conversión de ventas (+25%), reduce costos de soporte y capacitación, disminuye errores humanos en almacén/caja y fideliza al comprador.
* **Desventajas / Retos de Implementación:** Requiere inversión inicial de tiempo en investigación con usuarios y pruebas iterativas antes de codificar; sin embargo, según estudios de IEEE e IBM, cada dólar invertido en UX en fase de diseño ahorra entre 10 y 100 dólares en corrección de defectos post-lanzamiento (Pressman & Maxim, 2021).

---

### 4.6. Requerimientos de Usuario
Los requerimientos de usuario expresan las capacidades que el sistema debe ofrecer y las restricciones bajo las cuales debe operar desde la perspectiva del dominio del usuario (Sommerville, 2016). En metodologías ágiles centradas en IHC, se formalizan mediante:
* **Requerimientos Funcionales (RF):** Acciones e interacciones observables que el usuario puede realizar con el software.
* **Requerimientos No Funcionales (RNF):** Atributos de calidad (usabilidad, accesibilidad WCAG, rendimiento $< 2\text{ s}$, seguridad PCI-DSS/RBAC, confiabilidad).
* **Historias de Usuario (*User Stories* — Cohn, 2004):** Artefactos ágiles redactados bajo la plantilla `"Como <rol de usuario>, quiero <acción interactiva>, para <valor de negocio/UX>"`, acompañados de **Criterios de Aceptación en formato Gherkin (`Dado / Cuando / Entonces`)** que incluyen validaciones explícitas para usuarios con discapacidad.

---

### 4.7. Reglas del Negocio y Accesibilidad Universal
Las **reglas del negocio** son directivas formales (políticas, restricciones, derivaciones y eventos estímulo-respuesta) que gobiernan la operativa de la organización independientemente de la interfaz técnica (Ross, 2003). En el paradigma contemporáneo de la IHC ética e inclusiva, las reglas del negocio no solo deben proteger el inventario, los impuestos (SUNAT) o los préstamos comerciales (`RN-PRE-01`), sino que **deben incorporar obligatoriamente reglas de accesibilidad universal (`RN-ACC`)** que garanticen que ninguna persona con discapacidad visual, auditiva, motora o cognitiva sea excluida de comprar o trabajar en la plataforma.

---

## 📌 SECCIÓN V: HERRAMIENTAS DE INGENIERÍA

### 5.1. Comparación y Selección de Metodologías, Marcos de Trabajo y Estándares de Ingeniería (Vínculo C3.2)

Para fundamentar técnicamente ante el docente y el equipo de ingeniería (**Audiencia 2 de C3.2**) la elección metodológica del proyecto, se realizó la comparación de marcos de desarrollo y estándares internacionales:

| Dimensión Evaluada | Enfoque Tradicional (Cascada Puro) | Enfoque Ágil Puro sin DCU (XP / Kanban básico) | **Enfoque Híbrido Seleccionado: Design Thinking + Scrum + Design Sprint + DCU (ISO 9241-210)** |
|---|---|---|---|
| **Foco en el Usuario y Accesibilidad** | Bajo: el usuario solo ve el sistema al final del proyecto. | Medio: prioriza velocidad de código sobre investigación empática. | **Alto (Óptimo):** Empatiza con los 5 trabajadores y clientes (incluyendo personas con discapacidad) desde la semana 1. |
| **Validación de Prototipos UI/UX** | Documental y tardía; alto costo de retrabajo. | Incremental pero sin pruebas formales de usabilidad previas. | **Validación en 5 días con Design Sprint** antes de comprometer horas de programación definitiva. |
| **Adaptación a Reglas de I&O (`RN-PRE-01`, `RN-ACC`)** | Rígida ante descubrimientos operativos en campo. | Flexible, pero carece de artefactos UX estructurados. | **Total:** Traduce hallazgos de campo en Historias de Usuario, Impact Mapping y prototipos verificados con SUS/SEQ. |
| **Estándares de Ingeniería Integrados** | IEEE 830 clásico. | Historias simples sin norma de calidad visual. | **ISO 9241-11:2018 (Usabilidad), ISO/IEC 25010 (Calidad), W3C WCAG 2.1 Nivel AA (Accesibilidad) y PCI-DSS v4.0.** |

* **Justificación de la Selección:** Se seleccionó la combinación sinérgica de **Design Thinking** (para descubrir y definir el problema junto a los usuarios de I&O), **Design Sprint** (para prototipar y testear rápidamente las pantallas críticas en 5 días) y **Scrum** (para gestionar iterativamente el *Product Backlog* de requerimientos y la construcción del software), respaldados por los estándares **ISO 9241-11** y **WCAG 2.1 Nivel AA**.

---

### 5.2. Selección Fundamentada de Herramientas de Software y Hardware

| Categoría | Herramienta / Tecnología Seleccionada | Fundamentación Técnica y de Interacción en el Proyecto I&O |
|---|---|---|
| **Diseño UI/UX y Prototipado** | **Figma Professional** | Permite el diseño colaborativo en tiempo real de wireframes, guía de estilos (*Design Tokens*), componentes auto-layout responsivos, prototipos navegables interactivos y y verificación de los ratios de contraste WCAG 2.1 AA/AAA. |
| **Modelado Visual y Mapas UX** | **Miro / Mermaid.js / Draw.io** | Elaboración del Business Model Canvas (BMC), Mapas de Empatía, *User Personas*, *Impact Mapping* y *Customer Journey Map* con trazabilidad versionada en código. |
| **Tecnologías de Interfaz (Frontend / UI) y Stack Base** | **Vite + TypeScript, HTML5 Semántico, CSS3 puro (*Design Tokens* Espresso & Piedra en `tokens.css`), Bootstrap 5.3 y 8 puntos de entrada HTML** *(API objetivo: Node.js + Express · BD: Microsoft SQL Server; demo actual en `localStorage` + `BroadcastChannel`)* | **Vite + TypeScript** sobre 8 vistas HTML5 semánticas (`index.html`, `acceso.html`, `pos-vendedor.html`, `pos-cajero.html`, `almacen.html`, `marketing.html`, `admin.html`, `zona-preparacion.html`) y atributos **WAI-ARIA** asegura modularidad y compatibilidad con lectores de pantalla en la tienda (`AN01`). **Bootstrap 5.3** y **CSS3 puro** garantizan diseño *Responsive Mobile-First* fluido, operando en modo demostración con `localStorage` y `BroadcastChannel` mientras se prepara la conexión con **Node.js + Express** y **Microsoft SQL Server**. |
| **Visualización de Datos y Dashboards** | **Visualización HTML5/CSS3 Nativa (Barras proporcionales en `admin.css` con tokens Espresso `#261E1B`, Terracota `#C98A7B` y Éxito `#23684A`)** | Renderizado en `admin.html` de barras horizontales proporcionales en CSS puro (`.adm-bar-track` / `.adm-bar-fill`) con cifras tabulares directas (`.io-num`) para distribución omnicanal, campañas INDECOPI, valorización/riesgo ($\le 5$ unidades) y consignaciones/proveedores, sin librerías de gráficos externas, sin Okabe-Ito y sin Modo Daltonismo ni tramas en `admin.html` ni en `AN01`. |
| **Pruebas de Usabilidad y Accesibilidad** | **Google Forms (Cuestionarios SUS/SEQ), Lighthouse Accessibility Audit, WAVE y Lector NVDA** | Instrumentación rigurosa para medir tiempos de tarea, calcular el puntaje SUS/SEQ y auditar el 100% de conformidad con las pautas WCAG 2.1 Nivel AA. |
| **Control de Versiones y Automatización Documental** | **Git / GitHub + Python 3.12 (`python-docx`, `PyYAML`)** | Gestión independiente del repositorio del curso IHC (`dev-olver` y `dev-josue`) y compilación automatizada de los dos entregables oficiales UPN en formato Word APA 7. |
| **Hardware de Desarrollo y Pruebas** | **Workstation Core i7 / Ryzen 7 (16 GB RAM) y Smartphone Android/iOS** | Permite desarrollar, emular vistas móviles táctiles reales y validar la ergonomía de las interfaces de I&O en computadora y celular. |

---

## 📌 SECCIÓN VI: GENERACIÓN DE SOLUCIONES

### 6.1. Alternativas de Solución (Matriz Comparativa e Identificación con Design Thinking)

En la tercera fase de **Design Thinking (Idear)**, el equipo aplicó técnicas de *Brainwriting* y *Crazy 8s* para contrastar la situación actual y las opciones del mercado frente a la propuesta de diseño centrado en el usuario. Se evaluaron tres alternativas bajo siete criterios ponderados de 1 (deficiente) a 10 (óptimo; donde en Precio 10 representa menor costo total de propiedad y en Tiempo 10 representa menor plazo de puesta en marcha):

| Criterios de Selección y Evaluación IHC | Alternativa 01: Gestión Actual (Excel + Cuadernos + WhatsApp) | Alternativa 02: ERP / SaaS Comercial Enlatado | **Alternativa 03 (Seleccionada): Sistema Web Omnicanal a Medida con UX/UI Accesible WCAG 2.1 AA** |
|---|:---:|:---:|:---:|
| **1. Funcionalidad y Cobertura de los 7 Procesos de I&O** | 3 | 7 | **10** |
| **2. Usabilidad, Ergonomía Cognitiva y Accesibilidad WCAG 2.1 AA** | 2 | 5 | **10** |
| **3. Precio / Costo Total de Propiedad (10 = más económico a 3 años)** | 9 | 5 | **8** |
| **4. Valor Agregado (Constancia `RN-PRE-01`, Selector Daltonismo, Tracking)** | 2 | 4 | **10** |
| **5. Integración Omnicanal en Tiempo Real (Tienda + Web + Almacén)** | 1 | 6 | **10** |
| **6. Escalabilidad y Adaptabilidad Responsive (Mobile-First)** | 2 | 7 | **9** |
| **7. Tiempo de Implementación y Adopción por el Usuario (10 = más rápido)** | 10 | 7 | **8** |
| **PUNTAJE TOTAL (Máximo 70 puntos)** | **29 / 70** | **41 / 70** | **65 / 70** |

* **Sustentación de la Decisión con Design Thinking:** La **Alternativa 03** obtuvo **65 de 70 puntos**, superando ampliamente al ERP enlatado (41 pts) y al manejo manual en Excel/WhatsApp (29 pts). Desde el enfoque de Design Thinking (*Deseabilidad humana + Viabilidad de negocio + Factibilidad tecnológica*), es la única solución que resuelve los **5 hallazgos de usuario (`H01`–`H05`)**: sincroniza el stock por SKU en un solo clic, incorpora etiquetas multimodales para daltonismo y lectores de pantalla, y modela de forma nativa la emisión de la **Constancia Formal de Préstamo por el Almacenero (`RN-PRE-01`)**.

---

### 6.2. MVP — Producto Mínimo Viable (Presentado con Design Thinking — Vínculo C3.2)

Aplicando el enfoque de **Design Thinking** y la matriz de priorización **MoSCoW (*Must have, Should have, Could have, Won't have*)**, se definió el **Producto Mínimo Viable (MVP)**: el conjunto nuclear de interfaces interactivas que entrega el máximo valor inmediato a las 3 audiencias de I&O con el menor esfuerzo cognitivo y técnico inicial, permitiendo aprender y validar con usuarios reales:

| Módulo / Flujo del MVP | Fase Design Thinking de Origen | Problema / Hallazgo que Resuelve | Funcionalidades Clave e Interfaz Accesible Incluida en el MVP | Prioridad MoSCoW |
|---|---|---|---|---|
| **MVP-01: Catálogo E-commerce Inclusivo y Checkout en 3 Pasos** | *Empatizar / Idear / Prototipar* | `H01`, `H02`, `H05` | • Grilla responsive Mobile-First en `index.html` con filtro instantáneo por categoría, marca, talla y búsqueda.<br>• Selector de color accesible con **nombre textual permanente** y **patrón/trama SVG + contraste `#000000/#FFFF00` + lectura ampliada (`1.125rem`)** activables mediante el switch integrado *Daltonismo y Lectura Ampliada* (`RN-ACC-02`).<br>• Regla objetivo de disponibilidad binaria ("Disponible" / "No disponible") sin cantidades para `AN01` *(nota de auditoría en `frontend/`: el prototipo actual aún expone cifras en modal y tarjetas con switch activo, pendiente de ajuste sin tocar código en esta fase)*.<br>• Bolsa con reserva de 15 min, envío gratis $> \text{S/ } 150$ y consentimiento *opt-in* (Ley 29733), con disparador demo `cart-checkout` (formulario 3 pasos PCI-DSS de hasta 3 reintentos especificado para backend). | **MUST HAVE (Crítico)** |
| **MVP-02: Terminal POS de Venta Rápida en Tienda y Alternativas** | *Empatizar / Definir / Prototipar* | `H01`, `H04` | • Buscador rápido por código SKU o lector de barras (`Enter`) en `pos-vendedor.html` con respuesta $< 1\text{ s}$.<br>• Panel automático de **"Prendas y Tallas Alternativas"** cuando un SKU está agotado (`RN-VEN-02`).<br>• Flujo separado de mostrador (`pos-vendedor.html`: atajos `F2` Buscar, `F3` Escáner práctica, `F4` Enviar orden, `F8` Limpiar, `Esc`) y caja (`pos-cajero.html`: `F2` Siguiente pendiente, `F4` Cobro efectivo, `F6` Arqueo, `F7` Imprimir comprobante, `Esc`) con simulación por consola (`IO_POS`/`ioPos`/`posPago`). | **MUST HAVE (Crítico)** |
| **MVP-03: Módulo de Préstamos a Tiendas con Constancia Formal (`RN-PRE-01`)** | *Definir / Idear / Testear* | `H03` | • Flujo guiado *Poka-Yoke* en `almacen.html` (pestaña Préstamos) con conmutador explícito: **"¿Gerente disponible?"**.<br>• Si el gerente está ausente, habilita al Almacenero el botón de emisión de **Constancia Formal de Préstamo (`RN-PRE-01`)** con cálculo automático de fecha límite (7 días), formato A4 imprimible y liquidación en `pos-cajero.html`. | **MUST HAVE (Crítico)** |
| **MVP-04: Panel de Almacén, Alertas de Stock ($\le 5$) y Guías de Courier** | *Idear / Prototipar* | `H01`, `H04` | • Tablero visual en `almacen.html` (pestaña Despachos) de pedidos pagados listos para *picking/packing* con escaneo SKU.<br>• Generación e impresión A4 en 1 clic de la **Guía de Envío** con código de tracking y control de hasta 2 intentos de reparto (`RN-ENV-03`).<br>• Alertas de umbral $\le 5$ unidades (`RN-INV-03`) visibles en `admin.html` (Mesa de Control y Analítica) y badges de stock bajo en `pos-vendedor.html`; el feedback sonoro (`AudioContext`) ocurre al escanear/notificar en POS y Almacén. | **SHOULD HAVE (Importante)** |
| **MVP-05: Dashboard Gerencial Interactivo, Compras, Marketing y Planilla** | *Prototipar / Testear* | `H04`, `H05` | • Panel ejecutivo en `admin.html` (`Mesa de Control`, `Analítica` con barras CSS Espresso & Piedra y `Altas`) articulado con `marketing.html` (`CUN05`) y `almacen.html` (`CUN04`), incluyendo cálculo/desembolso de planilla mensual (datos semilla en demo) verificando liquidez bancaria (`CUN07`).<br>• Accesibilidad **WCAG 2.1 AA** aplicada **solo en la tienda del comprador (`index.html`, perfil `AN01`)** (escalado fluido `rem` hasta `200%`, contraste AA/AAA y codificación multimodal para daltonismo). Las vistas internas (`TN01`–`TN05`) y `acceso.html` no incorporan Modo Daltonismo, tramas ni anuncios inclusivos; usan etiquetas directas para rapidez operativa. | **SHOULD HAVE (Importante)** |

---

### 6.3. Cronograma del Proyecto (Semestre Académico 2026-2 — Equipo Exclusivo IHC)

El plan de trabajo del curso **Interacción Humano Computador** distribuye las **16 tareas técnicas y de investigación UX (`T01` a `T16`)** a lo largo de las 16 semanas del semestre 2026-2 exclusivamente entre los dos integrantes del proyecto (**Olver Daniel Andrade Chirinos** y **Josue Daniel Razuri Paredes**):

| ID | Fase Metodológica Ágil / UX | Tarea Técnica y Entregable del Proyecto IHC | Fecha Inicio | Fecha Fin | Responsable | Estado |
|:---:|---|---|:---:|:---:|:---:|:---:|
| **T01** | *Design Thinking: Empatizar* | Investigación de campo en I&O, entrevistas y levantamiento de 5 hallazgos de usuario (`C3.1`) | 24/08/2026 | 04/09/2026 | Andrade / Razuri | Completado |
| **T02** | *Design Thinking: Empatizar* | Revisión sistemática de 5 antecedentes APA 7 e impactos con enfoque ODS 10 (`C3.2`) | 07/09/2026 | 11/09/2026 | Andrade | Completado |
| **T03** | *Design Thinking: Definir* | Modelado del Business Model Canvas (BMC), 7 procesos y formulación del problema UX | 14/09/2026 | 25/09/2026 | Andrade | Completado |
| **T04** | *Marco Teórico IHC* | Desarrollo de Bases Teóricas (IHC, Usabilidad, Affordance, Modelo Conceptual, Scrum, Design Sprint) | 28/09/2026 | 02/10/2026 | Razuri | Completado |
| **T05** | *Herramientas de Ingeniería* | Comparación de metodologías, estándares (ISO 9241-11, WCAG 2.1 AA) y stack tecnológico | 05/10/2026 | 09/10/2026 | Razuri | Completado |
| **T06** | *Design Thinking: Idear* | Evaluación de alternativas de solución (65/70 pts) y definición del MVP centrado en el usuario | 12/10/2026 | 16/10/2026 | Andrade / Razuri | Completado |
| **T07** | *Scrum: Product Backlog* | Especificación de 10 RF priorizados (`C3.1`), 7 RNF, Historias de Usuario y criterios Gherkin | 19/10/2026 | 23/10/2026 | Andrade | Completado |
| **T08** | *Gobernanza y Accesibilidad* | Consolidación de las 42 reglas de negocio de I&O + 6 nuevas reglas de accesibilidad (`RN-ACC-01` a `06`) | 26/10/2026 | 30/10/2026 | Andrade | Completado |
| **T09** | *UX Research & Modeling* | Selección de métricas UX (SUS, SEQ) y creación de 6 User Personas, Scenarios, Impact Mapping y Journey Map | 02/11/2026 | 06/11/2026 | Razuri | Completado |
| **T10** | *UI Design System* | Diseño de Guía de Estilos Espresso & Piedra accesible en comprador `AN01` (contraste WCAG 2.1 AA/AAA, tipografía REM, foco `2px+2px` y patrones para daltonismo) | 09/11/2026 | 13/11/2026 | Razuri | Completado |
| **T11** | *Design Thinking: Prototipar* | Diseño de prototipos navegables de alta fidelidad y documentación de 4 decisiones de diseño justificadas (`C3.1`) | 16/11/2026 | 20/11/2026 | Razuri | Completado |
| **T12** | *Design Sprint (Días 1–4)* | Ejecución del Design Sprint: mapeo de reto crítico (Checkout web, POS y Constancia de Préstamo `RN-PRE-01`) | 23/11/2026 | 27/11/2026 | Razuri / Andrade | Completado |
| **T13** | *Design Sprint (Día 5: Testear)* | Pruebas de usabilidad con usuarios, Matriz de Hallazgos (`C3.3`) y 4 Resultados cuantitativos SUS/SEQ (`C3.1`) | 30/11/2026 | 02/12/2026 | Razuri | Completado |
| **T14** | *Arquitectura UI & Dashboards* | Especificación de implementación Vite + TypeScript (HTML5/CSS3 puro), Bootstrap 5.3 Responsive, Dashboards CSS operativos (`admin.html`) y WCAG 2.1 AA en comprador `AN01` (8 vistas HTML) | 03/12/2026 | 05/12/2026 | Razuri / Andrade | Completado |
| **T15** | *Comunicación RE3 (C3.1–C3.3)* | Adaptación a 3 audiencias, integración de 7 medios, Guion Pitch Elevator (1 min) y compilación Word | 07/12/2026 | 09/12/2026 | Andrade | Completado |
| **T16** | *Sustentación Final IHC* | Revisión de coherencia integral (Informe, Prototipo, Medición RE3 y Video Pitch) y defensa ante jurado | 10/12/2026 | 12/12/2026 | Andrade / Razuri | Completado |
