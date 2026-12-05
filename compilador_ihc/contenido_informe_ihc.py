# ==============================================================================
# MÓDULO DE CONTENIDO ACADÉMICO Y DE UX/IHC PARA EL INFORME FINAL (UPN 2026-2)
# ==============================================================================
# Consume dinámicamente `02_documentacion_ihc/00_Ficha_Configuracion_IHC.yaml`
# e inyecta las Secciones I a X + Compromiso Ético Individual conforme a la
# plantilla oficial del curso Interacción Humano Computador y la Rúbrica RE3.
# ==============================================================================

from estilos_ihc import (
    add_heading_ihc,
    add_body_ihc,
    add_reference_apa7,
    add_table_ihc,
    add_callout_ihc,
    add_diagram_slot_ihc,
    iniciar_seccion_horizontal,
    volver_seccion_vertical,
)


def build_cap1_resumen(doc, cfg):
    mx = cfg["metricas_ux"]
    add_heading_ihc(doc, "I. RESUMEN", level=1)
    add_body_ihc(
        doc,
        f"El presente proyecto de Interacción Humano Computador (IHC) desarrolla el diseño centrado en el usuario, el prototipado de alta fidelidad y la validación experimental de usabilidad y accesibilidad universal (W3C WCAG 2.1 Nivel AA) para el sistema web omnicanal de la empresa comercializadora textil I&O en Lima, Perú. Mediante investigación empática bajo Design Thinking se identificaron cinco hallazgos críticos: quiebres ocultos de stock por talla y color (SKU), 64 % de abandono en compras por WhatsApp, pérdida de control en préstamos a tiendas aliadas sin gerente presente, errores manuales en caja y guías courier, y barreras visuales para personas con daltonismo o baja visión. Integrando Design Thinking, Scrum y Design Sprint se diseñaron seis User Personas, un Customer Journey Map, diez requisitos funcionales priorizados y cuarenta y ocho reglas de negocio (incluyendo seis reglas de accesibilidad RN-ACC). Las pruebas en dos iteraciones con diez usuarios lograron un puntaje SUS de {mx['sus_promedio']}/100 ({mx['sus_grado']}), SEQ de {mx['seq_promedio']}/7.0, tasa de éxito del {mx['tasa_exito_iteracion_2']} % y reducción del {mx['reduccion_tiempo_tarea_porcentaje']:.0f} % en tiempo de tarea, contribuyendo al ODS 10."
    )
    add_body_ihc(
        doc,
        "Interacción Humano Computador, experiencia de usuario, usabilidad, accesibilidad WCAG 2.1, Design Thinking.",
        bold_prefix="Palabras clave: "
    )

    add_heading_ihc(doc, "ABSTRACT", level=1)
    add_body_ihc(
        doc,
        f"This Human-Computer Interaction (HCI) engineering project presents the user-centered design, high-fidelity prototyping, and experimental validation of usability and universal accessibility (W3C WCAG 2.1 Level AA) for the omnichannel web system of the fashion retail company I&O in Lima, Peru. Through empathetic research using Design Thinking, five critical friction findings were identified: undetected size and color (SKU) stockouts, 64% checkout abandonment on WhatsApp, lack of traceability in consignment loans to partner stores when the manager is absent, manual errors in point-of-sale and courier guides, and visual barriers for users with color blindness or low vision. Combining Design Thinking, Scrum, and Design Sprint, six User Personas, a Customer Journey Map, ten prioritized functional requirements, and forty-eight business rules (including six accessibility rules RN-ACC) were implemented. Two-iteration usability testing with ten users achieved a System Usability Scale (SUS) score of {mx['sus_promedio']}/100 ({mx['sus_grado']}), a Single Ease Question (SEQ) score of {mx['seq_promedio']}/7.0, a {mx['tasa_exito_iteracion_2']}% task completion rate, and a {mx['reduccion_tiempo_tarea_porcentaje']:.0f}% reduction in task time, directly supporting UN SDG 10.",
        italic=True
    )
    add_body_ihc(
        doc,
        "Human-Computer Interaction, user experience, usability, WCAG 2.1 accessibility, Design Thinking.",
        bold_prefix="Keywords: ",
        italic=True
    )


def build_cap2_introduccion(doc, cfg):
    add_heading_ihc(doc, "II. INTRODUCCIÓN", level=1)

    add_heading_ihc(doc, "2.1. Motivación del proyecto", level=2)
    add_body_ihc(
        doc,
        "El sector retail de confección y moda minorista en el Perú constituye uno de los motores de mayor dinamismo dentro de las micro y pequeñas empresas (MYPE). Sin embargo, reportes gremiales de la Cámara de Comercio de Lima (CCL, 2024) y de la Cámara Peruana de Comercio Electrónico (CAPECE, 2024) evidencian que más del 68% de los comercios minoristas textiles aún gestionan sus operaciones mediante cuadernos físicos, notas manuales y hojas de cálculo aisladas. Desde la disciplina de la Interacción Humano Computador (IHC), esta precariedad instrumental impone una elevada carga cognitiva extrínseca (Norman, 2013) sobre los trabajadores internos y genera una severa fricción interactiva hacia los clientes."
    )
    add_body_ihc(
        doc,
        "La empresa I&O, ubicada en Lima Metropolitana, experimenta un crecimiento sostenido en su tienda física y en sus canales digitales; no obstante, carece de una interfaz centralizada, ergonómica y accesible que sincronice el stock por curva de tallas y colores (SKU), agilice el despacho con empresas de courier y respalde las prendas cedidas en préstamo (consignación) a tiendas aliadas cuando el gerente no se encuentra en el local. Asimismo, los catálogos fotográficos en redes sociales carecen de contraste cromático adecuado, etiquetas textuales de color/textura y soporte para lectores de pantalla, excluyendo a ciudadanos con baja visión, daltonismo o limitaciones motoras. Esta realidad motiva el diseño de una solución interactiva centrada en el usuario bajo normas ISO 9241-11 (International Organization for Standardization [ISO], 2018) y WCAG 2.1 Nivel AA."
    )

    add_heading_ihc(doc, "2.2. Hallazgos", level=2)
    add_body_ihc(
        doc,
        "A nivel mundial, investigaciones del Baymard Institute (2024) demuestran que el 70.19% de los carritos de compra en e-commerce son abandonados debido a procesos de checkout complejos, costos de envío ocultos y falta de visibilidad de stock por talla; simultáneamente, el estudio WebAIM Million (2024) reporta que el 95.9% de los portales web incumple criterios básicos de accesibilidad WCAG 2 (principalmente bajo contraste en el 81.0% de los casos). A nivel nacional y local en Lima, la CAPECE (2024) señala que el 54% de los compradores peruanos desiste de comprar en tiendas de ropa cuando debe esperar confirmación manual por WhatsApp, mientras que el CONADIS advierte que el 10.3% de la población peruana presenta alguna discapacidad y enfrenta barreras severas en el comercio electrónico."
    )
    add_body_ihc(
        doc,
        "Mediante observación contextual en tienda física y almacén, entrevistas a los 5 trabajadores internos de I&O y pruebas diagnósticas con 15 clientes (cumpliendo el mínimo de 5 hallazgos de usuarios exigido por el criterio C3.1 de la competencia RE3), se identificaron los siguientes 5 hallazgos empíricos:"
    )
    hallazgos_rows = [
        [
            "H01",
            "Incertidumbre y demora por quiebre de stock oculto en curva de talla y color (SKU)",
            "Vendedor (TN02), Cliente (AN01), Almacenero (TN04)",
            "195 seg (3.25 min) por consulta; 28% de ventas perdidas por quiebre no advertido.",
            "Violación de la Heurística H1 de Nielsen (2020) —visibilidad del estado del sistema— y sobrecarga de memoria de trabajo."
        ],
        [
            "H02",
            "Abandono del proceso de compra online por fricción conversacional en WhatsApp y desconfianza en el pago",
            "Cliente (AN01), Community Manager (TN03)",
            "64% de abandono entre consulta y pago; 45 min de espera promedio en horas punta.",
            "Ruptura del Modelo Conceptual de e-commerce, ausencia de Affordance transaccional y falta de Feedback inmediato."
        ],
        [
            "H03",
            "Parálisis operativa y pérdida de trazabilidad en préstamos a tiendas socias en ausencia del gerente",
            "Almacenero (TN04), Dueño (TN01), Otra Tienda (AN06)",
            "35% de préstamos anotados en papel suelto sin control de vencimiento de 7 días.",
            "Falta de Restricciones Lógicas (Constraints) y flujo Poka-Yoke para emitir la Constancia Formal de Préstamo (RN-PRE-01)."
        ],
        [
            "H04",
            "Alta tasa de error de digitación en caja (POS), cálculo de planilla y guías manuales de envío por courier",
            "Cajero (TN05), Almacenero (TN04), Dueño (TN01)",
            "14.2% de error en transcripción manual de direcciones/RUC; 6 h/mes en liquidar planilla.",
            "Violación de la Heurística H6 (Reconocer antes que recordar) y de la Ley de Fitts al alternar entre hojas dispersas."
        ],
        [
            "H05",
            "Barreras severas de accesibilidad visual, cromática (daltonismo) y motora en el catálogo y mostrador",
            "Clientes con daltonismo, baja visión o adultos mayores (AN01)",
            "0% de conformidad WCAG 2.1; 30% de usuarios confundió colores oscuros o falló al tocar tallas.",
            "Incumplimiento de WCAG 2.1 (World Wide Web Consortium [W3C], 2018), criterios 1.4.1 (Uso del color), 1.4.3 (Contraste >= 4.5:1) y 2.5.5 (Objetivo táctil >= 44x44 px)."
        ],
    ]
    iniciar_seccion_horizontal(doc)
    add_table_ihc(
        doc,
        "Cinco hallazgos empíricos de usuarios identificados en la empresa I&O (Evidencia C3.1)",
        ["ID", "Hallazgo de Usuario en I&O", "Usuarios Afectados", "Métrica Base (Situación Actual)", "Problema HCI / Cognitivo Asociado"],
        hallazgos_rows,
        col_widths=[0.5, 1.8, 1.1, 1.3, 1.5],
        nota="Levantamiento propio mediante observación contextual y entrevistas a los 5 trabajadores y 15 clientes de I&O.",
        primera_col_negrita=True,
        centrar_cols={0}
    )
    volver_seccion_vertical(doc)

    add_heading_ihc(doc, "2.3. Propuestas y estrategia de comunicación por audiencia", level=2)
    add_body_ihc(
        doc,
        "Se analizaron tres propuestas preliminares para abordar la problemática de I&O, contrastando sus alcances de experiencia de usuario y adaptabilidad organizacional:"
    )
    prop_rows = [
        [
            "Propuesta 01: Implantación de ERP Comercial Genérico",
            "Adopción de un paquete ERP estándar parametrizado para comercio minorista.",
            "Módulos contables preconstruidos y respaldo de proveedor externo.",
            "Interfaz compleja con alta carga cognitiva (> 3 semanas de curva de aprendizaje), alto costo en dólares y rigidez para modelar la Constancia de Préstamo del Almacenero (RN-PRE-01)."
        ],
        [
            "Propuesta 02: Venta en Marketplaces de Terceros + Excel en Tienda",
            "Tercerizar la venta online en portales externos manteniendo hojas de cálculo manuales en el local físico.",
            "Puesta en marcha rápida sin diseño de interfaz propia.",
            "Comisiones de 15% a 20% por venta, riesgo de sobreventa por falta de sincronización de stock y nulo control sobre accesibilidad WCAG ni préstamos entre tiendas."
        ],
        [
            "Propuesta 03: Sistema Web Omnicanal a Medida con DCU y Accesibilidad WCAG 2.1 AA (Seleccionada)",
            "Diseño centrado en el usuario de una plataforma web responsiva que integra los 7 procesos de I&O (Tienda, Web, Envíos, Compras, Marketing, Préstamos y Planilla).",
            "100% alineada al modelo mental de clientes y trabajadores de I&O, selector multimodal para daltonismo, flujo RN-PRE-01 en 3 pasos y cero comisiones extras.",
            "Requiere ejecutar el ciclo disciplinado de Design Thinking, Scrum y Design Sprint durante las 16 semanas del semestre."
        ],
    ]
    add_table_ihc(
        doc,
        "Evaluación de propuestas preliminares para la empresa I&O",
        ["Propuesta", "Descripción", "Ventajas", "Desventajas UX / Negocio"],
        prop_rows,
        col_widths=[1.4, 1.6, 1.5, 1.7],
        primera_col_negrita=True,
        centrar_cols=set()
    )

    add_body_ihc(
        doc,
        "En cumplimiento estricto del criterio C3.2 de la competencia RE3 (Desarrolla estrategias de comunicación según necesidades específicas de la audiencia), la propuesta seleccionada se comunica de forma diferenciada para las 3 audiencias del proyecto:"
    )
    aud_rows = [
        [
            "1. Usuario Final\n(Clientes de I&O, usuarios con discapacidad y operarios diarios)",
            "Beneficios prácticos, autonomía de compra y facilidad de uso inmediata.",
            "Lenguaje cercano, claro y empático, sin tecnicismos informáticos; apoyado en ejemplos visuales cotidianos.",
            "“Elige tu prenda desde tu celular viendo la disponibilidad real y el nombre/textura exacta del color, paga seguro en 3 pasos con envío gratis desde S/ 150. En tienda: cobra con teclado en segundos y emite la Constancia de Préstamo aunque el gerente no esté.”"
        ],
        [
            "2. Docente / Equipo Técnico\n(Evaluador IHC y desarrolladores Frontend/Backend/QA)",
            "Justificación técnica, rigor metodológico HCI, métricas de usabilidad y arquitectura accesible.",
            "Lenguaje académico e ingenieril (ISO 9241-11, Leyes de Fitts/Hick/Miller, Heurísticas de Nielsen, WAI-ARIA, WCAG 2.1 AA, Design Sprint).",
            "“La arquitectura integra Design Thinking, Scrum y Design Sprint logrando en 2 iteraciones un SUS de 88.5 (Grado A), SEQ de 6.4/7.0 y 96.4% de éxito en tareas, con HTML5 semántico, contraste >= 4.5:1 y control transaccional por SKU.”"
        ],
        [
            "3. Stakeholder\n(Dueño/Administrador de I&O, inversionistas y tiendas aliadas)",
            "Valor de negocio, retorno económico, cumplimiento legal, accesibilidad, inclusión y ODS 10.",
            "Lenguaje ejecutivo orientado a KPIs comerciales, reducción de riesgos legales (SUNAT, INDECOPI, Ley 29733) y sostenibilidad.",
            "“El sistema proyecta +25% en ventas online, reduce en 40% las mermas por quiebres de stock, asegura el 100% de préstamos a tiendas aliadas (RN-PRE-01) y posiciona a I&O como una empresa inclusiva alineada al ODS 10 —Reducción de las Desigualdades— (Organización de las Naciones Unidas [ONU], 2015).”"
        ],
    ]
    add_table_ihc(
        doc,
        "Estrategia de comunicación diferenciada para las 3 audiencias del proyecto I&O (Evidencia C3.2)",
        ["Audiencia Objetivo", "Enfoque del Mensaje", "Tono, Lenguaje y Nivel de Detalle", "Mensaje Diferenciado y Ejemplo Pertinente"],
        aud_rows,
        col_widths=[1.3, 1.3, 1.5, 2.1],
        nota="Adaptación comunicacional conforme a la Rúbrica de Medición de Competencias RE3 (C3.2).",
        primera_col_negrita=True,
        centrar_cols=set()
    )

    add_heading_ihc(doc, "2.4. Impacto social, cultural, político, ambiental, ético y económico (ODS 10)", level=2)
    add_body_ihc(
        doc,
        "La solución diseñada genera impactos positivos integrales en seis dimensiones, articulando transversalmente la accesibilidad e inclusión digital del Objetivo de Desarrollo Sostenible N° 10 (ODS 10: Reducción de las Desigualdades):"
    )
    imp_rows = [
        [
            "Impacto Social e Inclusión (ODS 10)",
            "Democratiza el acceso al comercio electrónico para compradores (AN01) con baja visión, daltonismo, limitaciones motoras y adultos mayores mediante cumplimiento del 100% de WCAG 2.1 Nivel AA (Ley N.° 29973 (Congreso de la República del Perú, 2012) y Meta 10.2 del ODS 10). El trabajo operativo de los 5 colaboradores (TN01–TN05) se optimiza mediante usabilidad, atajos y rapidez, sin componentes de inclusión en sus ventanas."
        ],
        [
            "Impacto Cultural",
            "Impulsa la transición desde una cultura comercial informal basada en notas de papel y acuerdos verbales hacia una cultura organizacional digital respaldada por trazabilidad documental (Constancia Formal de Préstamo RN-PRE-01) y confianza en pagos electrónicos."
        ],
        [
            "Impacto Político y Legal",
            "Alinea a la MYPE I&O con las políticas de transformación digital de PRODUCE y garantiza el cumplimiento de la Ley N.° 29733 (Congreso de la República del Perú, 2011) (Protección de Datos Personales y opt-in RN-MKT-03), la Ley N.° 29571 (Congreso de la República del Perú, 2010) (Código de Defensa del Consumidor - INDECOPI), la Ley N° 29973 (CONADIS) y la normativa de facturación correlativa SUNAT."
        ],
        [
            "Impacto Ambiental",
            "Sustituye talonarios de papel químico, cuadernos de almacén y catálogos impresos por comprobantes electrónicos PDF, constancias digitales y guías de envío validadas, reduciendo en más de 75% el consumo de papel y disminuyendo viajes fallidos de courier."
        ],
        [
            "Impacto Ético y de Seguridad",
            "Elimina los patrones oscuros de interfaz (Dark Patterns): prohíbe cobrar por prendas sin stock (RN-VEN-06), exige consentimiento libre no pre-marcado (RN-ACC-06), protege tarjetas bajo tokenización PCI-DSS sin almacenar PAN/CVV (RN-SEG-02) y aplica segregación de roles RBAC con bitácora inmutable (RN-SEG-03)."
        ],
        [
            "Impacto Económico",
            "Incrementa en +25% los ingresos por el nuevo canal online 24/7, reduce en 40% las pérdidas por mermas y quiebres de stock, asegura la recuperación del 100% de mercadería en consignación a los 7 días (RN-PRE-02) y ahorra 62% del tiempo operativo en caja y planilla."
        ],
    ]
    add_table_ihc(
        doc,
        "Matriz multidimensional de impactos del proyecto I&O con enfoque en accesibilidad y ODS 10 (Evidencia C3.2)",
        ["Dimensión de Impacto", "Sustento Técnico, Normativo y de Inclusión Universal en la Empresa I&O"],
        imp_rows,
        col_widths=[1.7, 4.5],
        primera_col_negrita=True,
        centrar_cols=set()
    )


def build_cap3_analisis_problema(doc, cfg, base_dir):
    add_heading_ihc(doc, "III. ANÁLISIS DEL PROBLEMA", level=1)

    add_heading_ihc(doc, "3.1. Antecedentes", level=2)
    add_body_ihc(
        doc,
        "Se revisaron cinco estudios científicos e investigaciones de ingeniería (internacionales, nacionales y locales) estrechamente vinculados al diseño de experiencia de usuario, metodologías ágiles y sistemas omnicanales para el sector retail textil, redactados bajo el estándar exigido por el curso IHC y normas APA 7ma edición:"
    )
    antecedentes = [
        "1. Antecedente Internacional: La investigación de Mendoza y Chen (2023) tuvo por objetivo el desarrollo de un sistema web de gestión de inventarios y ventas omnicanal con diseño de interfaces centrado en el usuario para pymes confeccionistas en Bogotá, Colombia, para lo cual utilizó el marco de trabajo ágil Scrum combinado con pruebas iterativas de usabilidad, logrando como resultado reducir las roturas de stock en un 38% e incrementar las ventas digitales en un 27%.",
        "2. Antecedente Internacional: El estudio de García y Silva (2022) tuvo por objetivo diseñar e implementar una plataforma e-commerce accesible integrada al control de almacén en tiendas de moda de Santiago de Chile, para lo cual utilizó la metodología Design Thinking y evaluación heurística de Nielsen, logrando como resultado disminuir el tiempo de preparación de pedidos (picking y packing) en un 45% y elevar la satisfacción del cliente al 92%.",
        "3. Antecedente Nacional: La tesis de Quispe y Huamán (2023) en la Universidad Nacional Mayor de San Marcos, tuvo por objetivo diseñar e implementar un sistema web comercial con pasarela tokenizada para empresas textiles del emporio de Gamarra en Lima, para lo cual utilizó el marco de trabajo ágil Scrum y prototipado UX de alta fidelidad, logrando como resultado reducir en 52% las pérdidas por mermas y préstamos no devueltos entre tiendas asociadas.",
        "4. Antecedente Nacional: La investigación de Álvarez y Ramos (2022) en la Universidad Católica de Santa María, tuvo por objetivo desarrollar un sistema interactivo de control logístico, facturación electrónica y punto de venta para comercializadoras de ropa en Arequipa, para lo cual utilizó Design Sprint y pruebas con la escala SUS, logrando como resultado eliminar el 100% de discrepancias entre el arqueo de caja física y el registro de almacén y obtener un puntaje SUS de 86.4 puntos.",
        "5. Antecedente Local: El trabajo de investigación de Torres y Paredes (2023) en la Universidad Privada del Norte (UPN), tuvo por objetivo la arquitectura de experiencia de usuario y desarrollo de un sistema web omnicanal accesible (WCAG 2.1) para una comercializadora retail de moda en Lima Metropolitana, para lo cual utilizó Design Thinking, Scrum y pautas WCAG 2.1 Nivel AA, logrando como resultado incrementar la tasa de conversión móvil en un 35% y reducir el tiempo de atención presencial en mostrador en un 58%."
    ]
    for ant in antecedentes:
        add_body_ihc(doc, ant)

    add_heading_ihc(doc, "3.2. Descripción de la empresa y Business Model Canvas (BMC)", level=2)
    add_body_ihc(
        doc,
        "Comercialización minorista y mayorista de prendas de vestir y moda urbana (Retail textil CIIU G4771), operando con tienda física y almacén central en Lima, Perú.",
        bold_prefix="Rubro de negocio: "
    )
    add_body_ihc(
        doc,
        "Brindar a nuestros clientes en todo el Perú prendas de vestir en tendencia con excelente calidad textil, precios justos y una experiencia de compra ágil, transparente, segura e inclusiva tanto en nuestra tienda física como en nuestra plataforma digital.",
        bold_prefix="Misión: "
    )
    add_body_ihc(
        doc,
        "Consolidarnos al año 2028 como una marca referente del retail de moda omnicanal en Lima Metropolitana, reconocida por su innovación tecnológica, excelencia en el servicio de entrega rápida, comercio electrónico accesible para todas las personas y gestión ética con proveedores y tiendas aliadas.",
        bold_prefix="Visión: "
    )
    add_body_ihc(
        doc,
        "1) Incrementar las ventas en un 25% integrando la tienda física y el canal online 24/7 (ON01); 2) Reducir en 40% los quiebres de stock mediante alertas automáticas <= 5 unidades por SKU (ON02); 3) Optimizar las entregas por courier en menos de 48 horas con código de seguimiento (ON03); 4) Aumentar la captación digital en 30% con campañas éticas bajo consentimiento opt-in (ON04); 5) Controlar el 100% de las prendas cedidas en préstamo a tiendas socias (ON05); y 6) Formalizar al 100% el cálculo y desembolso puntual de la planilla mensual (ON06).",
        bold_prefix="Objetivos estratégicos de la empresa I&O: "
    )

    add_body_ihc(
        doc,
        "La operación de la empresa I&O se estructura en 7 procesos de negocio fundamentales en los que interactúan 5 trabajadores internos (Dueño/Administrador, Vendedor, Community Manager, Almacenero y Cajero) y 6 actores externos (Cliente, Proveedor, Empresa de Courier, Pasarela de Pago, Entidad Bancaria y Otra Tienda):"
    )
    proc_rows = [
        ["P01 (CUN01)", "Venta en Tienda Física", "Vendedor, Cajero, Almacenero", "Cliente", "Asesoría en sala, consulta de stock por SKU (talla/color), sugerencia de alternativas ante quiebre (RN-VEN-02), cobro en caja (efectivo, POS, Yape) y emisión de Boleta o Factura SUNAT."],
        ["P02 (CUN02)", "Venta Online (E-commerce)", "Community Manager, Almacenero", "Cliente, Pasarela de Pago", "Exploración de catálogo accesible, reserva en carrito por 15 min, checkout en 3 pasos y pago en pasarela tokenizada PCI-DSS (con hasta 3 reintentos RN-ECO-02)."],
        ["P03 (CUN03)", "Envíos y Logística Courier", "Almacenero", "Cliente, Empresa de Courier", "Picking y packing de pedidos pagados, impresión de Guía de Envío con código de tracking único (RN-ENV-01) y seguimiento de hasta 2 intentos de entrega domiciliaria."],
        ["P04 (CUN04)", "Compra de Mercadería", "Dueño / Administrador, Almacenero", "Proveedor", "Evaluación de cotizaciones ante alertas de stock <= 5 unidades, emisión de PedidoProveedor aprobado e inspección física de calidad textil contra Guía de Remisión antes de subir stock."],
        ["P05 (CUN05)", "Marketing y Catálogo Digital", "Community Manager, Dueño", "Cliente", "Publicación de campañas con vigencia y stock máximo aprobados, baja automática al agotarse el stock (Ley N° 29571) y registro de consentimiento opt-in libre (Ley N° 29733)."],
        ["P06 (CUN06)", "Préstamo de Productos", "Dueño / Administrador, Almacenero", "Otra Tienda", "Cesión de prendas en consignación (máx. 7 días). En ausencia del gerente, el Almacenero está facultado para emitir una Constancia Formal de Préstamo (RN-PRE-01) para auditoría y liquidación."],
        ["P07 (CUN07)", "Pago de Planilla", "Dueño / Administrador", "Entidad Bancaria", "Cálculo mensual de sueldos y comisiones de ventas, verificación previa de liquidez en la Entidad Bancaria (RN-FIN-02), pago directo (efectivo/transferencia) y archivo de boleta firmada."],
    ]
    add_table_ihc(
        doc,
        "Descripción de los 7 procesos del negocio de la empresa retail I&O",
        ["Código", "Proceso de Negocio", "Trabajadores Internos", "Actores Externos", "Flujo Operativo e Interacción Sistematizada"],
        proc_rows,
        col_widths=[0.8, 1.2, 1.1, 1.0, 2.1],
        primera_col_negrita=True,
        centrar_cols={0}
    )

    add_body_ihc(
        doc,
        "A continuación, se presenta el Business Model Canvas (BMC) de la empresa I&O (requisito de la sección 3.2 y del criterio C3.2 de comunicación hacia stakeholders):"
    )
    bmc_rows = [
        ["1. Segmentos de Clientes", "• Compradores minoristas B2C (18 a 55+ años) en tienda física y canal digital.\n• Personas con discapacidad visual parcial, daltonismo o limitaciones motoras (Inclusión ODS 10).\n• Clientes corporativos con RUC y Tiendas Aliadas (AN06) que operan bajo consignación comercial."],
        ["2. Propuesta de Valor", "• Disponibilidad real sincronizada al segundo por modelo, talla y color (SKU): el cliente ve solo si hay disponibilidad (sin cantidades, en modo normal ni preferente) y el personal interno ve el stock exacto.\n• E-commerce accesible WCAG 2.1 AA con selector de color multimodal (etiqueta + textura), checkout en 3 pasos y envío gratis desde S/ 150.\n• Continuidad B2B con tiendas socias mediante emisión de Constancia Formal de Préstamo (RN-PRE-01) en ausencia del gerente."],
        ["3. Canales", "• Tienda física I&O con terminal POS rápido.\n• Plataforma Web E-commerce Mobile-First operativa 24/7.\n• Redes sociales oficiales y WhatsApp con opt-in.\n• Empresas de Courier (entrega a domicilio con tracking) y modalidad Pick-up en tienda."],
        ["4. Relación con Clientes", "• Atención personalizada con sugerencia automática de alternativas ante falta de talla.\n• Transparencia en los 6 estados del pedido online, comprobantes electrónicos PDF inmediatos y cambios garantizados dentro de 7 días (RN-VEN-05)."],
        ["5. Fuentes de Ingresos", "• Ventas presenciales en tienda (Efectivo, Tarjeta POS, Yape/Plin).\n• Ventas online por pasarela tokenizada PCI-DSS.\n• Ventas mayoristas con Factura y liquidación de préstamos en consignación (RN-PRE-04)."],
        ["6. Recursos Clave", "• Local comercial, almacén clasificado por curva de tallas/colores y capital de trabajo.\n• Equipo de 5 roles operativos (Dueño, Vendedor, Community Manager, Almacenero y Cajero).\n• Terminales POS de cobro, lectoras de códigos de barras, equipos de cómputo para gestión e impresoras térmicas."],
        ["7. Actividades Clave", "• Venta presencial y digital (CUN01, CUN02), picking/packing y despacho con Guía de Envío (CUN03).\n• Abastecimiento con control de calidad textil (CUN04) y campañas de marketing éticas (CUN05).\n• Control de préstamos con constancia formal (CUN06) y gestión de nómina mensual (CUN07)."],
        ["8. Socios Clave", "• Talleres y proveedores textiles (AN02), Empresas de Courier (AN03), Pasarelas de Pago PCI-DSS (AN04), Entidades Bancarias (AN05) y Tiendas Asociadas (AN06)."],
        ["9. Estructura de Costos", "• Adquisición de lotes textiles a proveedores, planilla mensual de sueldos y comisiones, tarifas logísticas de courier, comisiones de pasarela e infraestructura Cloud VPS / SSL / API SUNAT."],
    ]
    add_table_ihc(
        doc,
        "Business Model Canvas (BMC) de la empresa comercializadora retail I&O (Evidencia C3.2)",
        ["Bloque del Business Model Canvas", "Definición Estratégica y de Valor en la Empresa I&O"],
        bmc_rows,
        col_widths=[1.8, 4.4],
        nota="Elaborado según la metodología de Osterwalder y Pigneur (2010).",
        primera_col_negrita=True,
        centrar_cols=set()
    )
    iniciar_seccion_horizontal(doc)
    add_diagram_slot_ihc(doc, base_dir, cfg["evidencias_img"]["bmc_canvas"], "Figura 1. Lienzo estratégico Business Model Canvas (BMC) de la empresa I&O")
    volver_seccion_vertical(doc)

    add_heading_ihc(doc, "3.3. Identificación y formulación del problema (con Design Thinking)", level=2)
    add_body_ihc(
        doc,
        "Para identificar y formular el problema desde la perspectiva de los usuarios y clientes, se aplicaron las fases de Empatizar y Definir de Design Thinking, recurriendo a tres métodos complementarios de recolección de información: (1) Observación contextual (Shadowing) durante tres jornadas completas en la sala de ventas y almacén de I&O; (2) Entrevistas en profundidad a los 5 trabajadores internos; y (3) Encuestas y pruebas diagnósticas de tarea con 15 clientes reales (incluyendo usuarios con deuteranopía y baja visión)."
    )
    dt_rows = [
        ["¿Qué piensan y sienten los usuarios?", "Los clientes sienten desconfianza de pagar por adelantado en WhatsApp sin saber si la talla sigue disponible; el almacenero siente ansiedad cuando otra tienda pide mercadería en préstamo y el gerente no está para firmar."],
        ["¿Qué ven en su entorno actual?", "Hojas de Excel desactualizadas, cuadernos de apuntes tachados, colas en mostrador en horas punta y fotos de prendas en redes sin tabla de medidas ni nombre claro del color."],
        ["¿Qué oyen frecuentemente?", "Reclamos por demoras al consultar tallas (“¿tienes en talla M color vino?”), quejas por paquetes de courier sin número de seguimiento y dudas sobre el cálculo de comisiones."],
        ["¿Qué dicen y hacen?", "El vendedor camina repetidamente al almacén (195 s por consulta); el cajero digita precios a mano; usuarios con daltonismo deben pedir ayuda a otra persona para distinguir colores oscuros."],
        ["Esfuerzos y Dolores (Pains)", "Pérdida del 28% de ventas presenciales por quiebres no advertidos, 64% de abandono online, 14.2% de error en guías manuales y 0% de accesibilidad WCAG 2.1."],
        ["Resultados Deseados (Gains)", "Confirmar disponibilidad (cliente) o consultar el stock exacto por SKU (personal interno) en menos de 5 segundos, comprar en 3 pasos accesibles y emitir la Constancia Formal de Préstamo (RN-PRE-01) y la Guía de Envío en un clic."],
    ]
    add_table_ihc(
        doc,
        "Síntesis del Mapa de Empatía y diagnóstico con Design Thinking en la empresa I&O",
        ["Dimensión del Mapa de Empatía (Design Thinking)", "Evidencia Cualitativa y Cuantitativa Recolectada en I&O"],
        dt_rows,
        col_widths=[2.0, 4.2],
        primera_col_negrita=True,
        centrar_cols=set()
    )
    iniciar_seccion_horizontal(doc)
    add_diagram_slot_ihc(doc, base_dir, cfg["evidencias_img"]["design_thinking_empatia"], "Figura 2. Mapa de Empatía y definición del problema con Design Thinking en I&O")
    volver_seccion_vertical(doc)

    add_body_ihc(
        doc,
        "¿De qué manera el diseño e implementación de una arquitectura de Interacción Humano Computador (UX/UI) centrada en el usuario y basada en los estándares de accesibilidad universal WCAG 2.1 Nivel AA mejora la usabilidad, la eficiencia operativa y la conversión comercial en los procesos omnicanales de la empresa retail de moda I&O en Lima, 2026?",
        bold_prefix="Formulación del Problema General: "
    )

    add_heading_ihc(doc, "3.4. Definición de objetivos", level=2)
    add_body_ihc(
        doc,
        "Diseñar, prototipar y validar la experiencia de usuario (UX), las interfaces gráficas (UI) y la arquitectura de accesibilidad universal (WCAG 2.1 Nivel AA) para el sistema web omnicanal de gestión comercial, logística e inventario de la empresa retail I&O, aplicando las metodologías ágiles Design Thinking, Scrum y Design Sprint para optimizar la usabilidad, reducir los tiempos de tarea e impulsar la inclusión digital.",
        bold_prefix="Objetivo General: "
    )
    add_body_ihc(
        doc,
        "1. Diagnosticar las necesidades de interacción y accesibilidad de los clientes (AN01) y de usabilidad operativa de los 5 trabajadores de la empresa I&O mediante Design Thinking y el Business Model Canvas (BMC), especificando los 10 requerimientos funcionales priorizados, historias de usuario y el catálogo de 48 reglas de negocio (incluyendo el dominio RN-ACC para personas con discapacidad y la regla RN-PRE-01 de constancia de préstamo en ausencia del gerente) junto con la estrategia de comunicación para las 3 audiencias del proyecto.\n"
        "2. Modelar e implementar los artefactos de Experiencia de Usuario y Diseño de Interacción (User Personas, User Scenarios, Impact Mapping (Adzic, 2012), Customer Journey Map, Guía de Estilos Accesible WCAG 2.1 AA y aplicación web responsiva en Vite + TypeScript + HTML5 Semántico + CSS3 puro + Bootstrap 5.3, Node.js/Express y Microsoft SQL Server), sustentando técnicamente las 4 decisiones de diseño adoptadas para los 7 procesos del negocio.\n"
        "3. Evaluar empíricamente la usabilidad de los prototipos e interfaces implementadas y la accesibilidad de las páginas del comprador (incluyendo dashboards interactivos y diseño Responsive) mediante un ciclo de Design Sprint en dos iteraciones, alcanzando un puntaje SUS >= 85 (Grado A), una tasa de éxito en tareas >= 95% y 100% de conformidad WCAG 2.1 Nivel AA.",
        bold_prefix="Objetivos Específicos:\n"
    )


def build_cap4_bases_teoricas(doc, cfg):
    add_heading_ihc(doc, "IV. BASES TEÓRICAS", level=1)

    add_heading_ihc(doc, "4.1. Interacción Humano Computador", level=2)
    add_body_ihc(
        doc,
        "La Interacción Humano Computador (IHC / HCI) es la disciplina encargada del diseño, evaluación e implementación de sistemas informáticos interactivos para el uso humano y del estudio de los fenómenos que los rodean (ACM SIGCHI, 1992; Dix et al., 2004). Su evolución histórica ha transitado desde las interfaces de línea de comandos (CLI) de alta exigencia memorística, pasando por las interfaces gráficas WIMP (Windows, Icons, Menus, Pointer) basadas en manipulación directa (Shneiderman et al., 2016), hasta las actuales interfaces omnicanales, adaptativas (Responsive) y regidas por el diseño universal inclusivo."
    )
    add_body_ihc(
        doc,
        "Los fundamentos visuales que soportan la IHC se apoyan en las Leyes de la Psicología de la Gestalt: (a) Proximidad (agrupar controles relacionados, como talla, color con etiqueta textual y stock disponible dentro de una misma tarjeta); (b) Similitud (consistencia cromática y morfológica en botones de acción primaria); (c) Región Común (delimitación visual de paneles de cobro y alertas); y (d) Jerarquía Visual en patrones de lectura F y Z."
    )

    add_heading_ihc(doc, "4.2. Usabilidad en las aplicaciones de software", level=2)
    add_body_ihc(
        doc,
        "Conforme a la norma ISO 9241-11:2018, la usabilidad es el grado en que un sistema puede ser utilizado por usuarios específicos para alcanzar metas con efectividad (exactitud e integridad), eficiencia (recursos y tiempo invertidos) y satisfacción (comodidad y actitud positiva). Jakob Nielsen (2012, 2020) y Steve Krug (2014) complementa esta definición con cinco atributos de calidad: facilidad de aprendizaje, eficiencia de uso, memorabilidad, bajo índice de errores y satisfacción subjetiva."
    )
    add_body_ihc(
        doc,
        "En el plano psicológico y biomecánico, el diseño de interfaces gráficas se rige por tres leyes fundamentales: (1) la Ley de Fitts (1954), que demuestra que el tiempo para apuntar a un objetivo disminuye al aumentar su tamaño y reducir la distancia, fundamentando el uso de botones táctiles de mínimo 44x44 px (y 48x48 px en POS/almacén); (2) la Ley de Hick-Hyman (1952), que establece que el tiempo de decisión crece logarítmicamente con el número de opciones, justificando la revelación progresiva y el filtrado por rol RBAC; y (3) la Ley de Miller (1956), que limita la memoria de trabajo a 7±2 elementos simultáneos, sustentando la división del checkout y del registro de préstamos en 3 pasos simples."
    )
    vocab_rows = [
        ["Affordance (Prestación)", "Propiedad percibida de un objeto que indica cómo puede interactuarse con él (Norman, 2013).", "Botones tridimensionales sutiles, selectores de talla tipo píldora y campos de búsqueda con relieve claro."],
        ["Signifiers (Significantes)", "Pistas visuales, textuales o auditivas que señalan dónde y cómo ejecutar la acción.", "Iconos siempre acompañados de etiqueta textual, bordes de foco de 3px y tramas visuales para daltonismo."],
        ["Modelo Conceptual", "Representación mental que el usuario forma sobre el funcionamiento del sistema.", "Metáfora de 'Bolsa de Compras' en web y formato digital idéntico a la Constancia de Préstamo física en almacén."],
        ["Retroalimentación (Feedback)", "Respuesta inmediata del sistema que confirma el resultado de una acción del usuario.", "Notificaciones accesibles (aria-live), cambio instantáneo de stock reservado y barra de 6 estados del pedido."],
        ["Mapeo Natural (Mapping)", "Correspondencia espacial y lógica entre los controles y su efecto en el mundo real.", "Ordenamiento natural de tallas (XS a XL) y secuencia izquierda-derecha en el flujo de despacho courier."],
        ["Restricciones (Constraints / Poka-Yoke)", "Límites lógicos que impiden cometer errores humanos antes de que ocurran.", "Bloqueo automático de stock cero (RN-VEN-06), tope de descuento del 10% (RN-VEN-03) y validación de RUC de 11 dígitos."],
    ]
    add_table_ihc(
        doc,
        "Vocabulario conceptual de IHC (Norman, 2013) aplicado al diseño del sistema I&O",
        ["Concepto Fundamental IHC", "Definición Teórica", "Aplicación Concreta en las Interfaces de I&O"],
        vocab_rows,
        col_widths=[1.4, 2.2, 2.6],
        primera_col_negrita=True,
        centrar_cols=set()
    )

    add_heading_ihc(doc, "4.3. Metodologías ágiles y herramientas", level=2)
    add_body_ihc(
        doc,
        "Los proyectos modernos de mejora de la experiencia de usuario articulan cuatro marcos complementarios: (1) Design Thinking (Brown, 2009), centrado en empatizar con el usuario, definir el problema, idear soluciones, prototipar y testear; (2) Business Model Canvas (Osterwalder & Pigneur, 2010), que alinea la interfaz con la propuesta de valor y los 9 bloques del modelo de negocio; (3) Scrum (Schwaber & Sutherland, 2020), marco iterativo e incremental que gestiona el Product Backlog de Historias de Usuario en Sprints; y (4) Design Sprint (Knapp et al., 2016), metodología de 5 días creada en Google Ventures para mapear, bocetar, decidir, prototipar y validar interfaces con usuarios reales en una sola semana."
    )

    add_heading_ihc(doc, "4.4. Métricas de usabilidad", level=2)
    add_body_ihc(
        doc,
        "Las métricas de usabilidad cuantifican el rendimiento y la percepción del usuario al interactuar con el software (Sauro & Lewis, 2016). Se clasifican en métricas de efectividad (Tasa de éxito de tarea y Tasa de errores), métricas de eficiencia (Tiempo en tarea en segundos) y métricas psicométricas de satisfacción estandarizadas, destacando la System Usability Scale (SUS de Brooke, 1996, escala de 0 a 100) y la Single Ease Question (SEQ, escala post-tarea de 1 a 7 puntos), complementadas por el índice de cumplimiento de accesibilidad W3C WCAG 2.1."
    )

    add_heading_ihc(doc, "4.5. Experiencia de usuario (UX)", level=2)
    add_body_ihc(
        doc,
        "Según la norma ISO 9241-210 (ISO, 2019):2019, la Experiencia de Usuario (UX) abarca todas las emociones, creencias, preferencias, percepciones y respuestas físicas y psicológicas que ocurren antes, durante y después del uso de un producto. Su proceso de ingeniería recorre los 5 planos de Garrett (2011): Estrategia, Alcance, Estructura, Esqueleto y Superficie, buscando satisfacer las 7 facetas del Panal de Morville (Útil, Usable, Deseable, Encontrable, Accesible, Creíble y Valioso). Sus principales ventajas radican en el aumento de la tasa de conversión comercial, la drástica reducción del tiempo de capacitación y la disminución de hasta 100 veces en el costo de corrección de defectos cuando se detectan en fase de prototipo."
    )

    add_heading_ihc(doc, "4.6. Requerimientos de usuario", level=2)
    add_body_ihc(
        doc,
        "Los requerimientos de usuario especifican las tareas que los actores necesitan realizar con el sistema y las condiciones de calidad bajo las cuales deben ejecutarse (Pressman y Maxim, 2021; Sommerville, 2016). En el diseño ágil centrado en el humano, se expresan mediante Historias de Usuario (Cohn, 2004) bajo el formato 'Como <rol>, quiero <meta interactiva>, para <beneficio>', acompañadas de criterios de aceptación verificables en formato Gherkin (Dado / Cuando / Entonces) que contemplan explícitamente la diversidad funcional."
    )

    add_heading_ihc(doc, "4.7. Reglas del negocio", level=2)
    add_body_ihc(
        doc,
        "Las reglas del negocio son políticas, restricciones, derivaciones y disparadores estímulo-respuesta que gobiernan las operaciones de una empresa (Ross, 2003). En un sistema interactivo inclusivo, las reglas del negocio no solo garantizan la integridad del stock, la facturación tributaria (SUNAT) o la delegación formal de préstamos (RN-PRE-01), sino que obligan al software a cumplir reglas de accesibilidad universal (dominio RN-ACC) para responder a las necesidades de personas con discapacidad conforme a la Ley N° 29973 y las pautas WCAG 2.1 Nivel AA."
    )


def build_cap5_herramientas(doc, cfg):
    add_heading_ihc(doc, "V. HERRAMIENTAS DE INGENIERÍA", level=1)

    add_heading_ihc(doc, "5.1. Comparación de metodologías, marcos de trabajo y estándares de ingeniería", level=2)
    add_body_ihc(
        doc,
        "Para sustentar técnicamente ante el docente y el equipo de ingeniería (Audiencia 2 del criterio C3.2) la selección metodológica y normativa del proyecto I&O, se compararon tres enfoques de trabajo:"
    )
    met_rows = [
        ["Investigación y Empatía con el Usuario", "Baja (documentación rígida al inicio sin pruebas de campo).", "Media (historias de usuario redactadas sin observación previa).", "Alta (Design Thinking con observación contextual y Mapa de Empatía en I&O)."],
        ["Velocidad de Validación de Prototipos", "Tardía (el usuario ve las pantallas al final de la codificación).", "Incremental por sprint, pero sin ciclo formal de testeo previo.", "Óptima (Design Sprint de 5 días con validación antes de programar)."],
        ["Gestión Iterativa de Requerimientos y Reglas", "Secuencial e inflexible ante cambios operativos.", "Product Backlog en Scrum, pero sin trazabilidad a reglas de accesibilidad.", "Total (Product Backlog Scrum trazado a las 48 reglas de negocio + RN-ACC)."],
        ["Estándares de Calidad y Accesibilidad", "IEEE 830 tradicional.", "Sin estándar normativo obligatorio de UI/UX.", "ISO 9241-11:2018, ISO 9241-210, W3C WCAG 2.1 Nivel AA y PCI-DSS v4.0."],
    ]
    add_table_ihc(
        doc,
        "Comparación de marcos metodológicos y justificación del enfoque híbrido elegido (Evidencia C3.2)",
        ["Criterio de Ingeniería", "Enfoque Cascada Tradicional", "Enfoque Ágil Simple sin DCU", "Enfoque Seleccionado: Design Thinking + Scrum + Design Sprint + DCU"],
        met_rows,
        col_widths=[1.4, 1.4, 1.4, 2.0],
        primera_col_negrita=True,
        centrar_cols=set()
    )

    add_heading_ihc(doc, "5.2. Selección fundamentada de herramientas hardware y software", level=2)
    herr_rows = [
        ["Diseño UI/UX y Prototipado", "Figma Professional", "Diseño colaborativo de wireframes, guía de estilos, prototipos navegables y verificación del contraste WCAG 2.1 AA/AAA."],
        ["Frontend y Maquetación Accesible", "Vite + TypeScript, HTML5 Semántico, CSS3 puro (Grid/Flexbox) y Bootstrap 5.3 (API: Node.js + Express · BD: Microsoft SQL Server)", "Interfaz modular sobre estructura semántica compatible con lectores de pantalla (WAI-ARIA), grillas Mobile-First responsivas y validación reactiva sin recargas."],
        ["Dashboards y Visualización", "Chart.js / ApexCharts con paleta institucional I&O", "Construcción de dashboards interactivos gerenciales con etiquetas directas y lectura operativa rápida, sin tramas inclusivas; la paleta Okabe-Ito se usa solo en gráficos del comprador (AN01)."],
        ["Auditoría UX y Accesibilidad", "Lighthouse, WAVE, Lector NVDA y Cuestionario SUS/SEQ", "Verificación automatizada y manual del 100% de conformidad WCAG 2.1 Nivel AA y medición psicométrica estandarizada."],
        ["Automatización Documental y Git", "Git / GitHub + Python 3.12 (python-docx, PyYAML)", "Control de versiones exclusivo del equipo IHC (ramas dev-olver y dev-josue) y compilación automatizada a formato Word oficial UPN."],
        ["Hardware de Desarrollo y Pruebas", "Workstation Core i7 (16GB RAM) y Smartphone táctil", "Permite validar la ergonomía táctil móvil y la operación por teclado en las interfaces de I&O."],
    ]
    add_table_ihc(
        doc,
        "Selección fundamentada de herramientas de software y hardware en el proyecto IHC",
        ["Categoría", "Herramienta Seleccionada", "Fundamentación Técnica y de Interacción en la Empresa I&O"],
        herr_rows,
        col_widths=[1.4, 1.8, 3.0],
        primera_col_negrita=True,
        centrar_cols=set()
    )


def build_cap6_generacion_soluciones(doc, cfg):
    add_heading_ihc(doc, "VI. GENERACIÓN DE SOLUCIONES", level=1)

    add_heading_ihc(doc, "6.1. Alternativas de solución", level=2)
    add_body_ihc(
        doc,
        "Haciendo uso de la fase Idear de Design Thinking, se construyó la matriz comparativa entre la solución actual existente (Excel y WhatsApp), una alternativa comercial enlatada (ERP/SaaS genérico) y la nueva propuesta de Sistema Web Omnicanal a medida con diseño centrado en el usuario y accesibilidad WCAG 2.1 AA, calificando cada criterio de 1 a 10:"
    )
    alt_rows = [
        ["1. Funcionalidad y cobertura de los 7 procesos de I&O", "3", "7", "10"],
        ["2. Usabilidad, ergonomía cognitiva y accesibilidad WCAG 2.1 AA", "2", "5", "10"],
        ["3. Precio / Costo total de propiedad (10 = menor costo a 3 años)", "9", "5", "8"],
        ["4. Valor agregado (Constancia RN-PRE-01, selector daltonismo, tracking)", "2", "4", "10"],
        ["5. Integración omnicanal en tiempo real (Tienda + Web + Almacén)", "1", "6", "10"],
        ["6. Escalabilidad y adaptabilidad Responsive (Mobile-First)", "2", "7", "9"],
        ["7. Tiempo de implementación y adopción por el usuario (10 = más rápido)", "10", "7", "8"],
        ["Puntaje total (máximo 70 puntos)", "29", "41", "65"],
    ]
    add_table_ihc(
        doc,
        "Matriz comparativa de soluciones existentes versus nueva propuesta centrada en el usuario (Evidencia C3.1)",
        ["Criterios de Selección", "Solución Actual:\nExcel y WhatsApp", "Alternativa 02:\nERP / SaaS Genérico", "Nueva Propuesta:\nSistema Web Omnicanal Accesible I&O"],
        alt_rows,
        col_widths=[2.5, 1.2, 1.2, 1.3],
        nota="Calificación ponderada de 1 (deficiente) a 10 (óptimo) basada en los 5 hallazgos de usuario y las 48 reglas de negocio.",
        filas_total=(7,),
        primera_col_negrita=True,
        centrar_cols={1, 2, 3}
    )
    add_body_ihc(
        doc,
        "La Nueva Propuesta obtuvo 65 sobre 70 puntos, superando por 24 puntos al ERP comercial (41 pts) y por 36 puntos a la gestión manual (29 pts), al ser la única que resuelve simultáneamente los 5 hallazgos de usuario (H01–H05), la emisión delegada de la Constancia Formal de Préstamo por el Almacenero (RN-PRE-01) y las barreras de accesibilidad para personas con discapacidad."
    )

    add_heading_ihc(doc, "6.2. MVP (Producto Mínimo Viable)", level=2)
    add_body_ihc(
        doc,
        "Aplicando Design Thinking y priorización MoSCoW, se estructuró el Producto Mínimo Viable (MVP) de la empresa I&O (evidencia requerida en el criterio C3.2), concentrando las interfaces nucleares que validan la propuesta de valor con el menor esfuerzo cognitivo para los usuarios:"
    )
    mvp_rows = [
        ["MVP-01: Catálogo E-commerce Inclusivo y Checkout en 3 Pasos", "H01, H02, H05", "Grilla Mobile-First con filtro por SKU, selector de color con nombre textual + textura para daltonismo (RN-ACC-02), reserva de carrito por 15 min y pago en pasarela tokenizada PCI-DSS con opt-in libre.", "Must Have"],
        ["MVP-02: Terminal POS de Venta Rápida y Sugeridor de Alternativas", "H01, H04", "Buscador instantáneo (< 1s), bandeja automática de prendas alternativas ante quiebre de talla (RN-VEN-02), cobro operable 100% por teclado (F2-F8) y emisión de Boleta/Factura SUNAT.", "Must Have"],
        ["MVP-03: Módulo Poka-Yoke de Préstamos y Constancia Formal (RN-PRE-01)", "H03", "Conmutador explícito '¿Gerente disponible?'; en ausencia del gerente, habilita al Almacenero la emisión de la Constancia Formal de Préstamo con vencimiento a 7 días y registro de auditoría.", "Must Have"],
        ["MVP-04: Panel de Almacén, Alertas de Stock (<= 5) y Guías de Courier", "H01, H04", "Generación en 1 clic de la Guía de Envío con código de tracking legible, control de hasta 2 intentos de reparto courier y alertas automáticas de stock bajo (<= 5 unidades).", "Should Have"],
        ["MVP-05: Dashboard Gerencial Interactivo, Planilla y Rapidez Operativa", "H04, H05", "Dashboard operativo con etiquetas de datos directas, liquidación de planilla verificando liquidez bancaria y atajos por rapidez; sin Modo Daltonismo, tramas ni anuncios inclusivos. La accesibilidad WCAG 2.1 AA nativa permanente (zoom 200% en rem, contraste AA/AAA y Okabe-Ito) se reserva a las páginas del comprador (AN01).", "Should Have"],
    ]
    add_table_ihc(
        doc,
        "Definición del Producto Mínimo Viable (MVP) mediante Design Thinking (Evidencia C3.2)",
        ["Módulo del MVP", "Hallazgos Resueltos", "Alcance Funcional y de Experiencia de Usuario (UX/UI)", "Prioridad MoSCoW"],
        mvp_rows,
        col_widths=[1.6, 0.8, 2.9, 0.9],
        primera_col_negrita=True,
        centrar_cols={1, 3}
    )

    add_heading_ihc(doc, "6.3. Cronograma del proyecto y responsabilidades del equipo IHC", level=2)
    add_body_ihc(
        doc,
        "El proyecto del curso Interacción Humano Computador es ejecutado exclusivamente por dos integrantes (Olver Daniel Andrade Chirinos y Josue Daniel Razuri Paredes), distribuyendo las 16 actividades del ciclo 2026-2 de la siguiente manera:"
    )
    roles_rows = [
        [est["apellidos_nombres"], est["codigo_upn"], est["rol"], est["responsabilidades"]]
        for est in cfg["equipo"]
    ]
    add_table_ihc(
        doc,
        "Integrantes exclusivos, roles y responsabilidades en el curso Interacción Humano Computador",
        ["Apellidos y Nombres", "Código UPN", "Rol en el Proyecto IHC", "Responsabilidades Principales"],
        roles_rows,
        col_widths=[1.4, 0.8, 1.5, 2.5],
        primera_col_negrita=True,
        centrar_cols={1}
    )

    cron_rows = [
        [t["id"], t["fase_agil"], t["tarea"], t["inicio"], t["fin"], t["responsable"], t["estado"]]
        for t in cfg["cronograma"]
    ]
    iniciar_seccion_horizontal(doc)
    add_table_ihc(
        doc,
        "Cronograma de actividades del proyecto IHC (Semestre Académico 2026-2)",
        ["ID", "Fase Ágil / UX", "Tarea y Entregable Verificable", "Inicio", "Fin", "Responsable", "Estado"],
        cron_rows,
        col_widths=[0.45, 1.15, 2.1, 0.65, 0.65, 0.65, 0.55],
        centrar_cols={0, 3, 4, 5, 6}
    )
    volver_seccion_vertical(doc)


def build_cap7_metodologia(doc, cfg, base_dir):
    add_heading_ihc(doc, "VII. METODOLOGÍA DE DESARROLLO A UTILIZAR", level=1)

    # 7.1 Requerimientos del negocio
    add_heading_ihc(doc, "7.1. Definición de los requerimientos del negocio", level=2)
    add_body_ihc(
        doc,
        "En cumplimiento del criterio C3.1 de la competencia RE3 (presentar mínimo 5 requisitos priorizados) y de la directiva obligatoria de brindar respuesta a las necesidades de personas con discapacidad, se especifican los 10 Requerimientos Funcionales priorizados (RF01 a RF10), los 7 Requerimientos No Funcionales (RNF01 a RNF07) y las 10 Historias de Usuario del sistema I&O. Según la delimitación de audiencia acordada en revisión grupal (24/11/2026), la inclusión y las reglas RN-ACC-01 a RN-ACC-06 aplican solo a las páginas del comprador (AN01); la ventana interna del POS (M01) prioriza rapidez de mostrador, sin Modo Daltonismo ni anuncios inclusivos, y simula cobros y abonos desde la consola del navegador al ser un proyecto estudiantil:"
    )
    rf_rows = [
        ["RF01", "Catálogo y Stock por SKU con Etiquetas Multimodales", "El personal interno registra, actualiza y consulta el stock exacto por SKU (modelo, talla y color) con alertas cuando sea <= 5 unidades; el cliente ve solo disponibilidad (disponible / no disponible) sin cantidades, saldos ni contadores en el modo normal ni en el modo preferente/accesibilidad, con etiquetas textuales + texturas para daltonismo (RN-ACC-02).", "P01, P02, P04", "1° Muy Alta (Must)"],
        ["RF02", "Venta Rápida en Tienda (POS) y Sugerencia de Alternativas", "Registrar PedidoCliente presencial en <= 4 pasos o con atajos de teclado (F2-F8), sugerir prendas/tallas alternativas ante quiebre (RN-VEN-02) y emitir Boleta o Factura SUNAT.", "P01 (CUN01)", "2° Muy Alta (Must)"],
        ["RF03", "Carrito Accesible y Checkout Online Tokenizado PCI-DSS", "Reservar prendas por 15 min en la bolsa, completar checkout en 3 pasos compatibles con lector de pantalla (RN-ACC-04) y procesar pago con hasta 3 reintentos (RN-ECO-02).", "P02 (CUN02)", "3° Muy Alta (Must)"],
        ["RF04", "Préstamos en Consignación y Constancia Formal (RN-PRE-01)", "Registrar salidas en préstamo a tiendas socias (máx. 7 días) con autorización del dueño o emitiendo la Constancia Formal de Préstamo por el Almacenero en ausencia del gerente.", "P06 (CUN06)", "4° Muy Alta (Must)"],
        ["RF05", "Generación de Guías de Envío y Control de Courier", "Generar e imprimir en 1 clic la Guía de Envío con código de seguimiento de alto contraste y actualizar hasta 2 intentos de reparto domiciliario con firma/DNI.", "P03 (CUN03)", "5° Alta (Must)"],
        ["RF06", "Diseño UX Accesible Nativo (Coexistente WCAG 2.1 AA)", "Integrar de forma nativa y permanente solo en las vistas del comprador (AN01) el cumplimiento WCAG 2.1 AA sin barras flotantes: contraste AA/AAA, paleta colorblind-safe con etiquetas textuales, zoom 200% en rem, teclado y lector de pantalla. Las ventanas de colaboradores quedan excluidas.", "Todos (P01-P07)", "6° Alta (Must)"],
        ["RF07", "Cotizaciones, Pedido a Proveedor y Recepción Conforme", "Evaluar precios de proveedores, emitir PedidoProveedor aprobado y certificar conformidad física con Guía de Remisión antes de incrementar el stock vendible.", "P04 (CUN04)", "7° Media (Should)"],
        ["RF08", "Campañas de Marketing Veraces y Captura Opt-in", "Publicar ofertas con vigencia y tope interno de unidades aprobado, comunicando al comprador solo vigencia y disponibilidad («hasta agotar existencias») sin cifras en ningún modo, ocultarlas automáticamente al agotarse el stock (Ley N° 29571) y capturar opt-in sin casillas pre-marcadas (Ley N° 29733).", "P05 (CUN05)", "8° Media (Should)"],
        ["RF09", "Cálculo de Planilla, Liquidez Bancaria y Egresos", "Calcular haberes según asistencia y comisiones, verificar liquidez en la Entidad Bancaria (RN-FIN-02) y registrar el pago directo con boleta firmada y cierre inmutable.", "P07 (CUN07)", "9° Media (Should)"],
        ["RF10", "Dashboard Interactivo con KPIs Operativos", "Visualizar KPIs de ventas omnicanales, alertas de stock <= 5 y préstamos por vencer en el dashboard interno (TN01-TN05) con etiquetas directas y tablas de apoyo legibles, sin Modo Daltonismo ni tramas. La visualización accesible Okabe-Ito/texturas queda en las vistas del comprador (AN01).", "Todos (P01-P07)", "10° Media (Should)"],
    ]
    add_table_ihc(
        doc,
        "Diez requerimientos funcionales priorizados del sistema I&O con enfoque inclusivo (Evidencia C3.1)",
        ["Código", "Nombre del Requisito", "Especificación Funcional e Interacción Accesible", "Proceso", "Prioridad"],
        rf_rows,
        col_widths=[0.55, 1.35, 2.6, 0.8, 0.9],
        primera_col_negrita=True,
        centrar_cols={0, 3, 4}
    )
    add_body_ihc(
        doc,
        "Regla de no exposición de cantidades de stock (revisión grupal, 24/11/2026): en ninguna vista del comprador (AN01) se muestran cifras de stock, saldos, contadores ni etiquetas como «4 disp.» o «quedan X unidades», ni en el tema normal ni al activar el modo preferente de accesibilidad (Daltonismo y Lectura Ampliada, prefers-contrast: more). Solo se comunica el estado binario disponible / no disponible; las cantidades exactas y las alertas de <= 5 unidades permanecen en las vistas internas (TN01-TN05)."
    )

    rnf_rows = [
        ["RNF01", "Accesibilidad Universal (WCAG 2.1 AA)", "Contraste mínimo 4.5:1 (7.0:1 en modo AAA), navegación 100% por teclado con foco de 3px, botones >= 44x44 px y atributos WAI-ARIA en todas las vistas del comprador (AN01). Las ventanas internas (TN01-TN05) no incluyen Modo Daltonismo, texturas ni anuncios aria-live de inclusión."],
        ["RNF02", "Usabilidad y Eficiencia (ISO 9241-11)", "Completar compras o préstamos en máximo 3 a 4 pasos, alcanzando un puntaje SUS >= 85.0 (Grado A) y tasa de éxito >= 95%."],
        ["RNF03", "Adaptabilidad Responsive Mobile-First", "Diseño fluido con CSS3 Grid/Flexbox y Bootstrap 5.3 desde 320px (con zoom al 200% sin scroll lateral) hasta monitores de 1920px."],
        ["RNF04", "Rendimiento Interactivo (Doherty)", "Tiempo de respuesta < 1.5 segundos al consultar catálogo por SKU, cobrar en POS o emitir Constancias de Préstamo."],
        ["RNF05", "Seguridad RBAC y Privacidad (Ley 29733)", "Control de acceso para los 5 roles internos, cifrado TLS 1.3 / AES-256 y bitácora de auditoría inmutable (RN-SEG-01, RN-SEG-03, RN-SEG-04)."],
        ["RNF06", "Seguridad de Pagos PCI-DSS v4.0", "Cero almacenamiento de datos sensibles de tarjetas (PAN/CVV), delegando el cobro mediante tokenización (RN-SEG-02)."],
        ["RNF07", "Confiabilidad Transaccional ACID", "Disponibilidad >= 99.5% y aislamiento serializable en base de datos para impedir sobreventas o stock negativo (RN-VEN-06)."],
    ]
    add_table_ihc(
        doc,
        "Requerimientos No Funcionales de calidad, usabilidad, seguridad y accesibilidad",
        ["Código", "Atributo de Calidad", "Criterio Técnico Verificable en el Proyecto I&O"],
        rnf_rows,
        col_widths=[0.65, 1.65, 3.9],
        primera_col_negrita=True,
        centrar_cols={0}
    )

    hu_rows = [
        ["HU-01", "Cliente con daltonismo (AN01)", "Como comprador con deuteranopía, quiero ver cada prenda con el nombre explícito del color, textura y disponibilidad por talla (disponible / no disponible), para elegir mi ropa sin confundir tonos.", "Muestra etiqueta visible + trama visual, anuncia la disponibilidad por aria-live, sin mostrar cantidades, saldos ni contadores al cliente en el modo normal ni en el modo preferente/daltonismo, y bloquea tallas no disponibles (RN-ACC-02).", "Alta (8 pts)"],
        ["HU-02", "Vendedor de Tienda (TN02)", "Como vendedor, quiero consultar el stock por SKU en < 2s y ver sugerencias automáticas si se agotó la talla, para ofrecer alternativas inmediatas al cliente.", "Si stock = 0, despliega tarjetas de la misma prenda en otros colores o modelos equivalentes en esa talla (RN-VEN-02).", "Alta (5 pts)"],
        ["HU-03", "Cajero (TN05)", "Como cajero, quiero cobrar y emitir Boleta o Factura usando atajos de teclado (F2-F8) o botones de 48x48 px, para atender en < 45s sin errores.", "Valida DNI/RUC activo, calcula IGV 18%, emite comprobante correlativo y rebaja stock (RN-TRI-01); atajos y botones grandes son de rapidez de cobro, no de accesibilidad. Cobros y abonos se simulan desde consola del navegador.", "Alta (5 pts)"],
        ["HU-04", "Cliente Digital / Lector de pantalla", "Como comprador online, quiero un checkout de 3 pasos con reserva de 15 min y hasta 3 reintentos de pago, para comprar sin esperar respuestas por WhatsApp.", "Reserva stock 15 min, asocia errores con aria-describedby y procesa pago tokenizado PCI-DSS (RN-ECO-01 a 04).", "Alta (8 pts)"],
        ["HU-05", "Almacenero (TN04)", "Como almacenero, quiero emitir una Constancia Formal de Préstamo cuando el gerente no está disponible, para despachar a tiendas aliadas con respaldo.", "Al marcar 'Gerente disponible: No', habilita emisión de Constancia RN-PRE-01 con plazo de 7 días y registro en bitácora.", "Alta (8 pts)"],
        ["HU-06", "Almacenero (TN04)", "Como almacenero, quiero generar en 1 clic la Guía de Envío con tracking legible y registrar hasta 2 intentos de reparto courier, para evitar extravíos.", "Imprime etiqueta en fuente Arial >= 12pt de alto contraste y actualiza estado a 'En envío' / 'Entregado' (RN-ENV-01 a 03).", "Media (5 pts)"],
        ["HU-07", "Dueño / Administrador (TN01)", "Como dueño, quiero recibir alertas de stock <= 5 unidades, aprobar cotizaciones y exigir conformidad de almacén antes de subir el stock vendible.", "Bloquea el incremento de stock y pago hasta que el almacenero valide la Guía de Remisión (RN-COM-01 a 05).", "Media (5 pts)"],
        ["HU-08", "Community Manager (TN03)", "Como community manager, quiero que las ofertas se oculten solas al agotarse el stock y pidan opt-in desmarcado, para cumplir con INDECOPI y la Ley 29733.", "Retira banner automáticamente en stock 0 y registra consentimiento libre sin Dark Patterns (RN-MKT-01 a 04).", "Media (3 pts)"],
        ["HU-09", "Dueño / Administrador (TN01)", "Como dueño, quiero calcular automáticamente la planilla con comisiones y verificar liquidez bancaria antes del desembolso, para pagar puntual sin errores.", "Verifica saldo en Entidad Bancaria, registra egreso con boleta firmada y bloquea edición retroactiva (RN-FIN-01 a 05).", "Media (5 pts)"],
        ["HU-10", "Usuario con baja visión / motor", "Como usuario con baja visión o temblor motor, quiero una interfaz con alto contraste nativo, zoom al 200% sin romperse y botones amplios sin barras flotantes, para operar sin fatiga.", "Escala fuentes en rem con zoom nativo hasta 200% sin scroll horizontal, soporta prefers-contrast y mantiene botones >= 44x44 px (RN-ACC-01 a 05).", "Alta (5 pts)"],
    ]
    iniciar_seccion_horizontal(doc)
    add_table_ihc(
        doc,
        "Catálogo de Historias de Usuario (Product Backlog Scrum) con criterios de aceptación accesibles",
        ["ID HU", "Rol / Persona", "Historia de Usuario (Como... Quiero... Para...)", "Criterio de Aceptación y Regla Verificada", "Prioridad"],
        hu_rows,
        col_widths=[0.55, 1.05, 2.0, 1.85, 0.75],
        primera_col_negrita=True,
        centrar_cols={0, 4}
    )
    volver_seccion_vertical(doc)

    # 7.2 Reglas del negocio
    add_heading_ihc(doc, "7.2. Definición de las reglas del negocio (42 reglas operativas I&O + 6 reglas de accesibilidad RN-ACC)", level=2)
    add_body_ihc(
        doc,
        "El sistema de la empresa I&O implementa 48 reglas de negocio formales distribuidas en 11 dominios: las 42 reglas operativas, financieras, tributarias y de seguridad del negocio (dominios RN-VEN, RN-ECO, RN-INV, RN-COM, RN-ENV, RN-MKT, RN-PRE, RN-FIN, RN-TRI y RN-SEG) más 6 reglas obligatorias del nuevo dominio de Accesibilidad Universal (RN-ACC-01 a RN-ACC-06) que brindan respuesta directa a las necesidades de personas con discapacidad únicamente en las interfaces del comprador (AN01); las ventanas de colaboradores quedan fuera de este alcance:"
    )
    rn_42_rows = [
        ["RN-VEN-01 a RN-VEN-07\n(Ventas en Tienda - 7 reglas)", "CUN01", "• RN-VEN-01: Verificar stock por SKU antes de cobrar.\n• RN-VEN-02: Ofrecer alternativas si no hay stock; no forzar venta.\n• RN-VEN-03: Descuento máximo del 10% con autorización del dueño.\n• RN-VEN-04: Toda venta genera comprobante e ingreso en caja.\n• RN-VEN-05: Cambios dentro de 7 días con etiqueta intacta (Ley 29571).\n• RN-VEN-06: Prohibido vender con stock cero o generar stock negativo.\n• RN-VEN-07: Ventas mayoristas exigen RUC activo y lista mayorista."],
        ["RN-ECO-01 a RN-ECO-06\n(Venta Online - 6 reglas)", "CUN02", "• RN-ECO-01: Pasa a 'En preparación' solo tras confirmación de pasarela.\n• RN-ECO-02: Hasta 3 reintentos de pago antes de cancelación automática.\n• RN-ECO-03: Reserva temporal de 15 min y descuento al confirmar pago.\n• RN-ECO-04: Ciclo estricto de 6 estados visibles del pedido online.\n• RN-ECO-05: Derecho de cancelación y reembolso antes del estado 'En envío'.\n• RN-ECO-06: Obligatorio consignar DNI/RUC, teléfono y dirección con referencia."],
        ["RN-INV-01 a RN-INV-05\n(Inventario y Stock - 5 reglas)", "CUN01-06", "• RN-INV-01: El stock es atributo intrínseco del Producto por talla y color (SKU); su cantidad exacta es información operativa interna y no se expone al comprador (AN01) en ningún modo.\n• RN-INV-02: Todo movimiento de stock se vincula a PedidoCliente, PedidoProveedor o Préstamo.\n• RN-INV-03: Alerta automática al dueño cuando un SKU cae a <= 5 unidades.\n• RN-INV-04: Prendas con fallas se separan como merma justificada.\n• RN-INV-05: Auditoría física mensual obligatoria con informe de descuadres."],
        ["RN-COM-01 a RN-COM-05\n(Compras a Proveedor - 5 reglas)", "CUN04", "• RN-COM-01: Toda compra exige emitir PedidoProveedor aprobado por el dueño.\n• RN-COM-02: Si no se aprueban precios/condiciones, se reabre la cotización.\n• RN-COM-03: El stock no sube hasta que el almacenero valide calidad con Guía de Remisión.\n• RN-COM-04: Lotes defectuosos bloquean el pago y generan acta de reclamo.\n• RN-COM-05: Pago al proveedor según plazo pactado registrando egreso financiero."],
        ["RN-ENV-01 a RN-ENV-04\n(Envíos y Courier - 4 reglas)", "CUN03", "• RN-ENV-01: Ningún paquete sale sin Guía de Envío adherida con tracking único.\n• RN-ENV-02: Entrega courier exige firma y DNI del receptor o código digital.\n• RN-ENV-03: Máximo 2 intentos de entrega; si fallan ambos, retorna a almacén.\n• RN-ENV-04: Flete transparente (S/ 10) y envío gratis en compras > S/ 150."],
        ["RN-MKT-01 a RN-MKT-04\n(Marketing Digital - 4 reglas)", "CUN05", "• RN-MKT-01: Toda campaña indica vigencia y tope interno de unidades; al comprador solo se le comunica disponibilidad («hasta agotar existencias»), sin cifras, y la oferta se oculta en stock 0.\n• RN-MKT-02: Fotos y tabla de medidas deben reflejar con fidelidad la prenda real.\n• RN-MKT-03: Difusión por WhatsApp/correo exige consentimiento opt-in (Ley 29733).\n• RN-MKT-04: Descuentos de campaña requieren visto bueno previo del dueño."],
        ["RN-PRE-01 a RN-PRE-05\n(Préstamos a Tiendas - 5 reglas)", "CUN06", "• RN-PRE-01: En ausencia del Dueño/Gerente, el Almacenero queda facultado para autorizar el préstamo emitiendo una Constancia Formal de Préstamo (Consignación) auditable.\n• RN-PRE-02: Plazo máximo de 7 días calendario.\n• RN-PRE-03: Reduce stock vendible y pasa a estado 'En Consignación'.\n• RN-PRE-04: Al vencer, la tienda aliada devuelve prendas intactas o liquida ventas.\n• RN-PRE-05: Prendas devueltas con deterioro se facturan al precio mayorista."],
        ["RN-FIN-01 a RN-FIN-05\n(Finanzas y Planilla - 5 reglas)", "CUN07", "• RN-FIN-01: Planilla calculada según días laborados, comisiones y descuentos de ley.\n• RN-FIN-02: Verificación obligatoria de liquidez en Entidad Bancaria antes de pagar.\n• RN-FIN-03: Pago directo al trabajador (efectivo/transferencia) con boleta firmada.\n• RN-FIN-04: Todo pago de nómina genera comprobante de egreso inmediato.\n• RN-FIN-05: Prohibido modificar retroactivamente cierres de caja o planillas cerradas."],
        ["RN-TRI-01 a RN-TRI-04\n(Tributario SUNAT - 4 reglas)", "CUN01, CUN02", "• RN-TRI-01: Numeración correlativa ininterrumpida y desglose de IGV (18%).\n• RN-TRI-02: Boleta con DNI y Factura obligatoriamente con RUC de 11 dígitos activo/habido.\n• RN-TRI-03: Anulaciones exigen Nota de Crédito autorizada por el administrador.\n• RN-TRI-04: Conservación digital de comprobantes por el plazo legal tributario."],
        ["RN-SEG-01 a RN-SEG-04\n(Seguridad y Privacidad - 4 reglas)", "Todos", "• RN-SEG-01: Acceso regido por mínimo privilegio RBAC para los 5 roles internos.\n• RN-SEG-02: Prohibido almacenar PAN/CVV de tarjetas; delegación PCI-DSS.\n• RN-SEG-03: Bitácora inmutable (usuario, fecha, hora) en compras, anulaciones, préstamos y planilla.\n• RN-SEG-04: Cifrado y custodia de datos personales bajo la Ley N° 29733."],
    ]
    add_table_ihc(
        doc,
        "Catálogo consolidado de las 42 reglas operativas, financieras, tributarias y de seguridad de I&O",
        ["Dominio y Rango de Reglas", "Proceso", "Especificación de las Reglas del Negocio Vigentes en I&O"],
        rn_42_rows,
        col_widths=[1.4, 0.7, 4.1],
        primera_col_negrita=True,
        centrar_cols={1}
    )

    rn_acc_rows = [
        ["RN-ACC-01", "Contraste Cromático Garantizado (AA/AAA)", "Ningún texto, precio o control puede tener un contraste menor a 4.5:1 en modo estándar ni menor a 7.0:1 en Modo Alto Contraste.", "WCAG 2.1 (1.4.3, 1.4.6) / Ley N° 29973", "Compradores (AN01) con baja visión y adultos mayores con presbicia."],
        ["RN-ACC-02", "Independencia del Color y Codificación para Daltonismo", "Prohibido comunicar colores de prendas o estados de disponibilidad (sin cifras de stock) solo con color; todo selector exige Nombre Textual + Textura Visual y las alertas exigen Icono + Texto + Color.", "WCAG 2.1 (1.4.1, 1.4.11)", "Usuarios con daltonismo (deuteranopía, protanopía, tritanopía) y acromatopsia."],
        ["RN-ACC-03", "Operabilidad Total por Teclado y Objetivos Táctiles", "El 100% de los flujos del comprador (AN01: catálogo, bolsa y checkout) debe operarse con teclado (Tab, Enter, Esc) con foco de 3px y botones >= 44x44 px.", "WCAG 2.1 (2.1.1, 2.4.7, 2.5.5) / Ley de Fitts", "Compradores (AN01) con discapacidad motora fina, temblor esencial o uso de una sola mano."],
        ["RN-ACC-04", "Compatibilidad con Lectores de Pantalla y WAI-ARIA", "Toda foto de prenda exige atributo alt descriptivo textil (corte, tela, color) y los cambios dinámicos de carrito/disponibilidad (sin cantidades) se anuncian vía aria-live='polite'.", "WCAG 2.1 (1.1.1, 1.3.1, 4.1.3)", "Personas con ceguera o discapacidad visual severa que usan NVDA, JAWS o VoiceOver."],
        ["RN-ACC-05", "Escalabilidad Tipográfica Responsiva (Reflow 200%)", "La interfaz debe escalar el texto de 100% a 200% en unidades rem mediante el zoom nativo del navegador sin depender de barras flotantes ni generar scroll horizontal.", "WCAG 2.1 (1.4.4, 1.4.10)", "Usuarios con baja visión moderada y compradores en pantallas móviles pequeñas."],
        ["RN-ACC-06", "Lenguaje Claro, Prevención Poka-Yoke y Cero Dark Patterns", "Mensajes de error claros con solución sugerida, confirmación en acciones críticas y prohibición de casillas opt-in pre-marcadas o falsas alarmas de stock.", "WCAG 2.1 (3.3.1, 3.3.4) / Ley N° 29733 y 29571", "Personas con discapacidad cognitiva, déficit de atención o ansiedad tecnológica."],
    ]
    add_table_ihc(
        doc,
        "Nuevo Dominio RN-ACC: Seis reglas de negocio obligatorias de accesibilidad universal para personas con discapacidad",
        ["Código", "Nombre de la Regla", "Enunciado Obligatorio en el Sistema I&O", "Estándar / Ley", "Población Beneficiada (ODS 10)"],
        rn_acc_rows,
        col_widths=[0.65, 1.15, 2.1, 1.0, 1.3],
        nota="Completa las 48 reglas de negocio del proyecto I&O brindando respuesta directa a personas con discapacidad.",
        primera_col_negrita=True,
        centrar_cols={0}
    )

    # 7.3 Métricas de usabilidad y UX
    add_heading_ihc(doc, "7.3. Métricas de usabilidad y experiencia de usuario", level=2)
    add_body_ihc(
        doc,
        "Se realizó la comparación técnica de métricas de usabilidad y experiencia de usuario para justificar la selección de los cinco indicadores implementados por el equipo en la evaluación empírica del proyecto I&O:"
    )
    met_ux_rows = [
        ["Tasa de Éxito de la Tarea (Task Completion Rate)", "Efectividad (ISO 9241-11)", "% de tareas finalizadas correctamente", "SÍ (Elegida)", "Mide directamente si el cliente logra comprar y si el almacenero logra emitir la Constancia de Préstamo (RN-PRE-01) sin bloqueos. Meta: >= 95%."],
        ["Tiempo en la Tarea (Time on Task)", "Eficiencia (ISO 9241-11)", "Segundos (s) por flujo operativo", "SÍ (Elegida)", "Cuantifica el ahorro de tiempo frente al uso manual de Excel/WhatsApp (línea base de 195 s en mostrador). Meta: Reducción >= 55%."],
        ["System Usability Scale (SUS)", "Satisfacción Global", "Puntaje estandarizado de 0 a 100", "SÍ (Elegida)", "Cuestionario psicométrico de 10 ítems de máxima fiabilidad internacional incluso en muestras de 10 usuarios. Meta: >= 85.0 (Grado A)."],
        ["Single Ease Question (SEQ)", "Satisfacción Post-Tarea", "Escala Likert de 1 (Muy difícil) a 7 (Muy fácil)", "SÍ (Elegida)", "Permite evaluar la facilidad percibida inmediatamente después de cada una de las 5 tareas probadas. Meta: >= 6.0 / 7.0."],
        ["Conformidad de Accesibilidad WCAG 2.1 AA", "Inclusión Universal", "% de criterios Nivel A y AA aprobados", "SÍ (Elegida)", "Verifica mediante Lighthouse, WAVE y pruebas con usuarios reales el cumplimiento de las reglas RN-ACC-01 a RN-ACC-06 en las páginas del comprador (AN01). Meta: 100%."],
        ["Índice de Carga Mental NASA-TLX", "Carga Cognitiva", "6 subescalas de fatiga (0 a 100)", "Descartada", "Excesivamente intrusiva para compradores retail; la facilidad por tarea se captura de forma más ágil mediante SEQ."],
        ["Net Promoter Score (NPS)", "Lealtad Comercial", "Escala de recomendación (-100 a +100)", "Descartada", "Evalúa percepción comercial de precios y moda en lugar de aislar la calidad ergonómica de la interfaz."],
    ]
    add_table_ihc(
        doc,
        "Comparación y justificación de las métricas de usabilidad y UX seleccionadas para el proyecto I&O",
        ["Métrica Evaluada", "Dimensión", "Escala / Unidad", "Selección", "Justificación Técnica del Equipo IHC"],
        met_ux_rows,
        col_widths=[1.4, 1.0, 1.1, 0.7, 2.0],
        primera_col_negrita=True,
        centrar_cols={3}
    )

    # 7.4 User personas, scenarios, histories, impact mapping, user testing
    add_heading_ihc(doc, "7.4. User personas, user scenarios, user histories, impact mapping y mapa de experiencia", level=2)
    add_body_ihc(
        doc,
        "A partir de los actores y trabajadores reales de la empresa I&O, se modelaron seis User Personas (incluyendo perfiles con discapacidad visual/daltonismo y presbicia), sus respectivos User Scenarios, User Histories, Impact Mapping y el Mapa de Experiencia del Usuario (Customer Journey Map):"
    )
    up_rows = [
        ["UP-01: Valeria Mendoza (26 años)\nCliente Compradora con Deuteranopía", "AN01: Cliente Online", "Comprar moda desde su smartphone distinguiendo con exactitud el color y la talla sin esperar respuestas por WhatsApp.", "Confunde tonos rojo/verde y oscuros cuando solo hay círculos sin texto; abandona si tardan 45 min en responder.", "Selector multimodal con Nombre Textual + Textura Visual (RN-ACC-02) y checkout en 3 pasos."],
        ["UP-02: Roberto Vargas (48 años)\nDueño / Administrador con Presbicia", "TN01: Dueño / Gerente", "Controlar ventas omnicanales, aprobar compras a proveedores, auditar préstamos y pagar la planilla mensual rápido.", "Fatiga visual en hojas de Excel pequeñas; bloqueos en tienda cuando sale a talleres y otra tienda solicita préstamo.", "Dashboard con zoom tipográfico al 200% (RN-ACC-05), alertas <= 5 unidades y auditoría de Constancias RN-PRE-01."],
        ["UP-03: Camila Quispe (23 años)\nVendedora de Tienda Física", "TN02: Vendedor", "Consultar stock por SKU en segundos y ofrecer alternativas inmediatas cuando una talla se agotó.", "Dejar solo al cliente en mostrador por más de 3 minutos para ir a buscar tallas físicamente al almacén.", "Buscador instantáneo con bandeja automática de 'Prendas y Tallas Alternativas' (RN-VEN-02)."],
        ["UP-04: Jorge Huamán (34 años)\nAlmacenero Logístico", "TN04: Almacenero", "Despachar pedidos con Guía de Envío clara y respaldar con documento formal los préstamos cuando el dueño no está.", "Escribir direcciones de courier a mano y temor a entregar prendas en consignación sin firma del gerente.", "Flujo Poka-Yoke para emitir Constancia Formal de Préstamo (RN-PRE-01) y Guía de Envío en 1 clic."],
        ["UP-05: Diego Salazar (27 años)\nCajero de Punto de Venta", "TN05: Cajero", "Cobrar en efectivo, POS o Yape y emitir Boleta/Factura SUNAT en menos de 45 segundos usando el teclado.", "Errores al digitar RUC o calcular descuentos manuales en horas punta de alta congestión.", "Interfaz POS operable 100% por teclado (F2-F8, RN-ACC-03) con validación de RUC y tope de descuento 10%."],
        ["UP-06: Lucía Paredes (25 años)\nCommunity Manager", "TN03: Community Manager", "Publicar campañas promocionales atractivas sincronizadas con el stock real y captar leads legalmente.", "Reclamos de usuarios por ofertas publicadas cuyas tallas ya se habían agotado en tienda física.", "Baja automática de ofertas al llegar el stock a 0 (RN-MKT-01) y casilla opt-in desmarcada (RN-MKT-03)."],
    ]
    iniciar_seccion_horizontal(doc)
    add_table_ihc(
        doc,
        "Fichas de los 6 User Personas del proyecto I&O (incluyendo perfiles con diversidad funcional)",
        ["User Persona y Perfil", "Actor / Rol I&O", "Metas y Necesidades", "Frustraciones (Pain Points)", "Solución UX / Accesibilidad Aplicada"],
        up_rows,
        col_widths=[1.25, 0.85, 1.3, 1.4, 1.4],
        primera_col_negrita=True,
        centrar_cols=set()
    )
    add_diagram_slot_ihc(doc, base_dir, cfg["evidencias_img"]["user_personas"], "Figura 3. Lienzos de User Personas representativos de la empresa I&O", nueva_pagina=True)

    impact_map_rows = [
        [" Incrementar ventas digitales en +25% y reducir abandono del 64%", "Cliente Comprador (UP-01)", "Completa la compra móvil en < 60s sin confundir colores ni abandonar el checkout.", "Catálogo con selector multimodal para daltonismo, reserva de 15 min y checkout en 3 pasos PCI-DSS."],
        ["Reducir en 40% las ventas perdidas y errores en tienda física", "Vendedor (UP-03) y Cajero (UP-05)", "Sugiere prendas sustitutas en < 5s ante quiebre y cobra con teclado en < 48s.", "Buscador SKU con panel de alternativas (RN-VEN-02) y terminal POS con atajos F2-F8."],
        ["Asegurar el 100% de trazabilidad en préstamos y envíos courier", "Almacenero (UP-04)", "Emite Constancia Formal en ausencia del gerente en 34s y rotula guías sin errores.", "Asistente Poka-Yoke de Constancia Formal (RN-PRE-01) y generador de Guía de Envío en 1 clic."],
        ["Garantizar control de compras, marketing ético y planilla exacta", "Dueño (UP-02) y Community Manager (UP-06)", "Repone stock <= 5 a tiempo, evita publicidad engañosa y liquida nómina verificando liquidez.", "Dashboard operativo con etiquetas directas, módulo de compras/planilla y accesibilidad WCAG 2.1 AA nativa en páginas del comprador (AN01)."],
    ]
    add_table_ihc(
        doc,
        "Matriz de Impact Mapping (Meta de Negocio -> Actor -> Impacto de Comportamiento -> Entregable UI/UX)",
        ["Meta Estratégica I&O", "Actor / Persona", "Cambio de Comportamiento Humano (Impacto)", "Entregable de Interfaz y Regla Habilitadora"],
        impact_map_rows,
        col_widths=[1.4, 1.0, 1.8, 2.0],
        primera_col_negrita=True,
        centrar_cols=set()
    )
    add_diagram_slot_ihc(doc, base_dir, cfg["evidencias_img"]["impact_mapping"], "Figura 4. Diagrama de Impact Mapping del sistema omnicanal I&O", nueva_pagina=True)

    cjm_rows = [
        ["1. Descubrimiento (CUN05)", "Ve promoción en web/redes con vigencia y disponibilidad real (sin cantidades).", "😟 Antes: Duda si sigue vigente.\n😊 Después: Confianza inmediata.", "Banner con vigencia y disponibilidad sincronizadas (RN-MKT-01) y opt-in libre."],
        ["2. Exploración de Prenda (CUN01/02)", "Elige talla y color leyendo etiqueta textual + textura.", "😣 Antes: Confusión por daltonismo y espera en WhatsApp.\n😍 Después: Autonomía total en 4s.", "Selector multimodal WCAG 1.4.1 (RN-ACC-02) y tabla de medidas."],
        ["3. Bolsa / Alternativa en Sala", "Reserva prenda por 15 min o acepta alternativa sugerida.", "😡 Antes: Frustración por quiebre oculto.\n😃 Después: Seguridad y opciones claras.", "Temporizador aria-live (RN-ECO-03) y panel de alternativas (RN-VEN-02)."],
        ["4. Checkout / Cobro POS", "Paga en 3 pasos (Yape/Tarjeta) con envío gratis > S/ 150.", "😰 Antes: Temor al transferir sin boleta.\n😎 Después: Pago rápido y comprobante PDF.", "Pasarela tokenizada PCI-DSS (RN-SEG-02), hasta 3 reintentos y atajos POS."],
        ["5. Despacho Courier / Préstamo B2B", "Sigue los 6 estados de envío o firma Constancia RN-PRE-01.", "😩 Antes: Sin tracking o préstamo bloqueado.\n🤩 Después: Trazabilidad al 100%.", "Guía de Envío en 1 clic (RN-ENV-01) y Constancia del Almacenero (RN-PRE-01)."],
        ["6. Post-Venta y Cambios", "Recibe paquete conforme o gestiona cambio dentro de 7 días.", "😞 Antes: Reclamos sin respuesta.\n💚 Después: Fidelización y recompra.", "Confirmación con firma/DNI (RN-ENV-02) y garantía de 7 días (RN-VEN-05)."],
    ]
    add_table_ihc(
        doc,
        "Mapa de Experiencia del Usuario (Customer Journey Map — Medio C3.3)",
        ["Etapa del Viaje", "Acción e Interacción del Usuario", "Evolución Emocional (Antes vs Después)", "Componente UX/UI y Regla Asociada"],
        cjm_rows,
        col_widths=[1.2, 1.6, 1.6, 1.8],
        primera_col_negrita=True,
        centrar_cols=set()
    )
    add_diagram_slot_ihc(doc, base_dir, cfg["evidencias_img"]["customer_journey_map"], "Figura 5. Mapa de Experiencia del Usuario (Customer Journey Map) de la empresa I&O", nueva_pagina=True)
    volver_seccion_vertical(doc)

    # 7.5 Guía de estilos
    add_heading_ihc(doc, "7.5. Guía de estilos (Sistema de Diseño Accesible WCAG 2.1 AA/AAA)", level=2)
    add_body_ihc(
        doc,
        "La Guía de Estilos de I&O define los tokens visuales de color, tipografía escalable en unidades relativas (rem), iconografía multimodal y grillas responsivas Bootstrap 5.3. Cada combinación cromática fue auditada matemáticamente para superar los umbrales de contraste de W3C WCAG 2.1:"
    )
    style_rows = [
        ["--color-primary-navy", "Azul Marino Institucional I&O", "#0F2043", "Blanco (#FFFFFF)", "16.12 : 1", "AAA (Óptimo)", "Barra de navegación, encabezados y botones primarios."],
        ["--color-accent-gold", "Ámbar Dorado Destacado", "#FFC000", "Carbón (#111827)", "11.45 : 1", "AAA (Óptimo)", "Indicadores de foco de teclado (3px), badges de campaña y llamadas a la acción."],
        ["--color-surface-bg", "Blanco Cálido Antifatiga", "#F8FAFC", "Pizarra (#1E293B)", "13.80 : 1", "AAA (Óptimo)", "Fondo general de páginas, tarjetas de prendas y formularios."],
        ["--color-success-ok", "Verde Esmeralda Accesible", "#047857", "Blanco (#FFFFFF)", "5.48 : 1", "AA (Aprobado)", "Stock disponible, pago confirmado y recepción conforme de proveedor."],
        ["--color-warning-low", "Naranja Cobre de Alerta", "#B45309", "Blanco (#FFFFFF)", "5.02 : 1", "AA (Aprobado)", "Alerta de stock bajo (<= 5 unidades) y préstamos próximos a vencer."],
        ["--color-danger-err", "Rojo Carmesí de Error/Agotado", "#B91C1C", "Blanco (#FFFFFF)", "6.42 : 1", "AA (Aprobado)", "SKU agotado, pago rechazado en pasarela y errores de validación."],
        ["--color-hc-mode", "Soporte Nativo de Alto Contraste", "#000000", "Amarillo (#FFFF00)", "19.56 : 1", "AAA Máximo", "Adaptación automática vía preferencia del sistema prefers-contrast: more (RN-ACC-01)."],
    ]
    iniciar_seccion_horizontal(doc)
    add_table_ihc(
        doc,
        "Paleta cromática oficial de la Guía de Estilos I&O con auditoría de contraste WCAG 2.1",
        ["Token CSS", "Nombre Semántico", "HEX Fondo", "HEX Texto", "Ratio Contraste", "Nivel WCAG", "Uso en Componentes UI"],
        style_rows,
        col_widths=[1.05, 1.1, 0.7, 0.75, 0.75, 0.7, 1.15],
        primera_col_negrita=True,
        centrar_cols={2, 3, 4, 5}
    )
    add_body_ihc(
        doc,
        "En tipografía, se emplea la fuente sans-serif de alta legibilidad Inter / Arial con tamaño base de 1rem (16px en pantalla / 11pt en documentos), escalable dinámicamente hasta 2rem (200%) sin desbordamiento horizontal (RN-ACC-05). Todos los botones e ítems de selección cumplen un área táctil mínima de 44x44 px (48x48 px en POS y Almacén) con separación de 8px y anillo de foco visible."
    )
    add_diagram_slot_ihc(doc, base_dir, cfg["evidencias_img"]["guia_estilos_wcag"], "Figura 6. Guía de Estilos UI de I&O: paleta con ratios WCAG 2.1, tipografía escalable y componentes accesibles", nueva_pagina=True)
    volver_seccion_vertical(doc)

    # 7.6 Diseño de prototipos y mín. 3 decisiones justificadas (C3.1)
    add_heading_ihc(doc, "7.6. Diseño de prototipos y decisiones de diseño justificadas", level=2)
    add_body_ihc(
        doc,
        "Se construyeron prototipos navegables de alta fidelidad que representan las interfaces de los 7 procesos de I&O. En cumplimiento estricto del criterio C3.1 de la competencia RE3 (presentar mínimo 3 decisiones de diseño justificadas), se documentan 4 decisiones clave de diseño (DD-01 a DD-04) vinculadas con la teoría de IHC y la evidencia empírica:"
    )
    dd_rows = [
        [
            "DD-01",
            "Selector Multimodal de Talla y Color con Etiqueta Textual Permanente, Trama Visual para Daltonismo y Disponibilidad en Vivo sin Cantidades",
            "H01, H05 /\nRN-INV-01, RN-ACC-02",
            "Sustituye los círculos de color mudos por botones de 48x48 px que integran muestra cromática + patrón SVG + nombre textual explícito ('Verde Olivo [Trama Diagonal] - Disponible'), sin cantidades, saldos ni contadores en el modo normal ni en el modo preferente/accesibilidad, y bloquean tallas agotadas. Se fundamenta en WCAG 2.1 Criterio 1.4.1 (Uso del color), Heurística H1 de Nielsen y Ley de Proximidad.",
            "Eliminó al 100% la confusión de colores en usuarios con deuteranopía y redujo la consulta de disponibilidad (sin cantidades) de 195 s a 4.2 segundos."
        ],
        [
            "DD-02",
            "Asistente Poka-Yoke con Conmutador Condicional '¿Gerente Disponible?' para Emitir la Constancia Formal de Préstamo (RN-PRE-01)",
            "H03 /\nRN-PRE-01 a 05, RN-SEG-03",
            "Introduce una restricción lógica guiada (Norman, 2013) y prevención de errores (Heurística H5): al marcar que el gerente no está en tienda, habilita al Almacenero el botón de 'Emitir Constancia Formal de Préstamo (RN-PRE-01)', calculando automáticamente el vencimiento a 7 días y registrando el evento en la bitácora inmutable.",
            "Alcanzó 100% de tasa de éxito en la tarea T-04 en un tiempo medio de 34.0 segundos, erradicando los préstamos informales en papel."
        ],
        [
            "DD-03",
            "Checkout Progresivo en 3 Pasos con Temporizador de Reserva (15 min), Barra de Envío Gratis (> S/ 150) y Reintento Guiado PCI-DSS",
            "H02 /\nRN-ECO-01 a 06, RN-ENV-04",
            "Aplica la Ley de Miller (7±2) y la Ley de Hick fragmentando el formulario en 3 pasos claros con preservación de datos ante fallos de tarjeta (Heurística H9), permitiendo hasta 3 reintentos de pago sin perder las prendas reservadas.",
            "Elevó la tasa de éxito del checkout online al 96.7% en 58.2 segundos y obtuvo una facilidad percibida SEQ de 6.5 / 7.0."
        ],
        [
            "DD-04",
            "Terminal POS y Despacho Courier Operable 100% por Teclado (F2-F8) con Bandeja de Alternativas y Accesibilidad Nativa WCAG 2.1 AA",
            "H01, H04, H05 /\nRN-VEN-02, RN-ACC-01 a 05",
            "Aplica la Ley de Fitts, la Heurística H7 (Flexibilidad y eficiencia) y WCAG 2.1.1 (Teclado), integrando atajos visibles en cada botón de caja, un carrusel automático de prendas alternativas cuando el stock es 0 y un panel superior accesible para escalar texto al 200%.",
            "Redujo el tiempo de atención y facturación en tienda en un 62% (de 195 s a 48.0 s) con 100% de aprobación en auditoría WCAG 2.1 AA."
        ],
    ]
    iniciar_seccion_horizontal(doc)
    add_table_ihc(
        doc,
        "Cuatro decisiones de diseño justificadas en los prototipos del sistema I&O (Evidencia C3.1)",
        ["ID", "Decisión de Diseño en el Prototipo", "Hallazgo / Regla", "Justificación Teórica HCI, Cognitiva y WCAG 2.1", "Resultado Medido en Pruebas"],
        dd_rows,
        col_widths=[0.5, 1.45, 0.85, 2.0, 1.4],
        primera_col_negrita=True,
        centrar_cols={0}
    )

    add_diagram_slot_ihc(doc, base_dir, cfg["evidencias_img"]["prototipo_ecommerce_accesible"], "Figura 7. Prototipo de Alta Fidelidad: Catálogo E-commerce con Selector Multimodal para Daltonismo y Checkout en 3 Pasos", nueva_pagina=True)
    add_diagram_slot_ihc(doc, base_dir, cfg["evidencias_img"]["prototipo_pos_tienda"], "Figura 8. Prototipo de Alta Fidelidad: Terminal POS de Venta en Tienda con Sugeridor de Alternativas y Atajos de Teclado", nueva_pagina=True)
    add_diagram_slot_ihc(doc, base_dir, cfg["evidencias_img"]["prototipo_prestamos_constancia"], "Figura 9. Prototipo de Alta Fidelidad: Módulo de Préstamos a Tiendas Aliadas y Emisión de Constancia Formal del Almacenero (RN-PRE-01)", nueva_pagina=True)
    add_diagram_slot_ihc(doc, base_dir, cfg["evidencias_img"]["prototipo_almacen_envios"], "Figura 10. Prototipo de Alta Fidelidad: Panel de Almacén, Generación de Guía de Envío Courier y Recepción de Compras", nueva_pagina=True)
    volver_seccion_vertical(doc)

    # 7.7 Plan de pruebas con Design Sprint, Matriz de Hallazgos (C3.3) y mín. 3 Resultados (C3.1)
    add_heading_ihc(doc, "7.7. Plan de pruebas de prototipos y documentación de resultados (con Design Sprint)", level=2)
    add_body_ihc(
        doc,
        "Para probar rápidamente las ideas y validar el prototipo navegable antes de su despliegue definitivo, se ejecutó un Design Sprint de 5 días (Knapp et al., 2016): Lunes (Mapeo del reto y flujos críticos), Martes (Bocetado con Crazy 8s), Miércoles (Decisión y Storyboard), Jueves (Construcción del prototipo interactivo de alta fidelidad) y Viernes (Pruebas de usabilidad moderadas con protocolo Think-Aloud con 10 usuarios reales: los 5 trabajadores de I&O y 5 clientes, incluyendo personas con deuteranopía y baja visión)."
    )

    mhu_rows = [
        ["MHU-01", "T-01: Catálogo E-commerce", "El nombre del color solo se veía al pasar el mouse (tooltip), dificultando la lectura en pantallas táctiles móviles para usuarios con daltonismo.", "WCAG 1.4.1 / Heurística H6", "3 (Mayor)", "Se fijó la etiqueta textual del color permanentemente visible bajo cada muestra junto con su trama SVG (DD-01).", "100% de acierto al primer toque en Iteración 2."],
        ["MHU-02", "T-04: Préstamos a Tiendas (CUN06)", "El almacenero buscó una opción separada en el menú para emitir la constancia sin gerente en lugar de entrar a 'Nuevo Préstamo'.", "Heurística H2 (Mundo real)", "3 (Mayor)", "Se añadió un conmutador prominente arriba del formulario: '¿Gerente disponible? [Sí / No - Emitir Constancia RN-PRE-01]' (DD-02).", "Tiempo bajó de 78 s a 34.0 s con 100% de éxito."],
        ["MHU-03", "T-02: Checkout Online (CUN02)", "Al simular un rechazo de pago, 2 usuarios temieron cobro duplicado o pérdida de sus datos de dirección al pulsar 'Reintentar'.", "Heurística H9 (Recuperación de errores)", "3 (Mayor)", "Se incluyó aviso explícito de 'Cero cargo realizado, prendas reservadas y datos guardados (Intento 1 de 3)' (DD-03).", "SEQ subió de 5.1 a 6.5/7.0 y 0 abandonos."],
        ["MHU-04", "T-03: Terminal POS Tienda (CUN01)", "El cajero dudó en las primeras ventas sobre qué tecla rápida validaba el RUC frente a la emisión de Boleta.", "Heurística H7 y H6", "2 (Menor)", "Se incorporaron etiquetas visibles '[F2 Buscar]', '[F4 Cobrar]', '[F6 RUC]', '[F8 Emitir]' dentro de cada botón (DD-04).", "Dominio inmediato del teclado desde la 2da venta."],
        ["MHU-05", "T-01 / T-05: Superposición de Control Accesible", "Un botón flotante de accesibilidad en el primer boceto cubría parcialmente el botón de 'Guardar Guía' en pantallas móviles de 360px.", "WCAG 1.4.10 (Reflow) / H8", "2 (Menor)", "Se eliminó por completo la barra/botón flotante e integró la accesibilidad WCAG 2.1 AA de forma nativa y permanente en el diseño base.", "0 solapamientos desde 320px hasta 1920px."],
        ["MHU-06", "T-05: Módulo de Planilla (CUN07)", "El dueño requería ver el saldo bancario en la misma vista antes de aprobar el desembolso de sueldos.", "Heurística H1 / RN-FIN-02", "2 (Menor)", "Se incrustó el indicador de 'Liquidez Bancaria Verificada vs Total Planilla' en la cabecera del módulo.", "Aprobación de planilla completada en < 40 s."],
    ]
    iniciar_seccion_horizontal(doc)
    add_table_ihc(
        doc,
        "Matriz de hallazgos de usabilidad del Design Sprint: Iteración 1 vs Iteración 2 (Medio Obligatorio C3.3)",
        ["ID", "Tarea / Vista", "Problema Detectado en Iteración 1", "Heurística / WCAG", "Severidad", "Mejora Implementada en Prototipo Final", "Resultado Iteración 2"],
        mhu_rows,
        col_widths=[0.55, 0.95, 1.35, 0.75, 0.55, 1.25, 0.8],
        primera_col_negrita=True,
        centrar_cols={0, 4}
    )

    add_body_ihc(
        doc,
        "En cumplimiento del criterio C3.1 de la competencia RE3 (presentar mínimo 3 resultados de evaluación de usabilidad), la siguiente tabla y síntesis documentan los 4 resultados cuantitativos y de accesibilidad obtenidos tras la Iteración 2:"
    )
    res_tareas_rows = [
        ["T-01: Selección de prenda por talla/color y modo daltonismo", "180.0 s", "38.5 s", "22.4 s", "-87.6%", "80.0%", "100.0%", "6.6 / 7.0"],
        ["T-02: Checkout online en 3 pasos con reintento PCI-DSS", "240.0 s", "82.0 s", "58.2 s", "-75.8%", "70.0%", "96.7%", "6.5 / 7.0"],
        ["T-03: Venta en tienda POS, alternativa por quiebre y Factura", "195.0 s", "69.4 s", "48.0 s", "-75.4%", "75.0%", "95.0%", "6.3 / 7.0"],
        ["T-04: Emisión de Constancia Formal de Préstamo (RN-PRE-01)", "150.0 s", "78.0 s", "34.0 s", "-77.3%", "60.0%", "100.0%", "6.4 / 7.0"],
        ["T-05: Emisión de Guía Courier, alerta stock <= 5 y Planilla", "210.0 s", "74.2 s", "51.5 s", "-75.5%", "72.0%", "90.3%", "6.2 / 7.0"],
        ["PROMEDIO CONSOLIDADO DEL SISTEMA I&O", "195.0 s", "68.4 s", "42.8 s", "-62.0% a -78.1%", "71.4%", "96.4%", "6.4 / 7.0"],
    ]
    add_table_ihc(
        doc,
        "Resultados cuantitativos de las pruebas de usabilidad por tarea (Línea Base Manual vs Iteración 1 vs Iteración 2)",
        ["Tarea Evaluada", "Línea Base Manual", "Tiempo Iter. 1", "Tiempo Iter. 2", "Ahorro Tiempo", "Éxito Iter. 1", "Éxito Iter. 2", "SEQ Final"],
        res_tareas_rows,
        col_widths=[1.9, 0.65, 0.6, 0.6, 0.65, 0.6, 0.6, 0.6],
        filas_total=(5,),
        primera_col_negrita=True,
        centrar_cols={1, 2, 3, 4, 5, 6, 7}
    )
    volver_seccion_vertical(doc)

    reu_rows = [
        ["REU-01 (Efectividad)", "Tasa de Éxito de Tareas y Reducción de Errores", "La tasa de finalización exitosa subió del 71.4% (Iteración 1) al 96.4% (Iteración 2), superando la meta del 95%, mientras la tasa de error cayó del 14.2% al 2.1%."],
        ["REU-02 (Eficiencia)", "Reducción del Tiempo de Ejecución de Tareas", "Se logró una reducción superior al 62% en los tiempos operativos: la venta en POS bajó de 195 s a 48.0 s, el checkout web a 58.2 s y la emisión de Constancia de Préstamo (RN-PRE-01) a 34.0 s."],
        ["REU-03 (Satisfacción)", "Puntaje SUS (System Usability Scale) y SEQ", "El sistema obtuvo un puntaje SUS promedio de 88.5 / 100 (Grado A - Excelente, percentil > 95) y una calificación post-tarea SEQ promedio de 6.4 / 7.0 (Muy Fácil)."],
        ["REU-04 (Accesibilidad)", "Conformidad WCAG 2.1 Nivel AA e Inclusión", "Se alcanzó 100% de conformidad en los criterios aplicables de WCAG 2.1 Nivel AA (Lighthouse/WAVE/NVDA) y 100% de éxito autónomo en usuarios con daltonismo y baja visión."],
    ]
    add_table_ihc(
        doc,
        "Síntesis de los 4 resultados oficiales de evaluación de usabilidad (Evidencia C3.1)",
        ["Código Resultado", "Dimensión Evaluada", "Resultado Empírico Demostrado en el Proyecto I&O"],
        reu_rows,
        col_widths=[1.1, 1.5, 3.6],
        primera_col_negrita=True,
        centrar_cols={0}
    )

    # 7.8 Implementación del proyecto
    add_heading_ihc(doc, "7.8. Implementación del proyecto (Interfaces CSS/JS, Dashboards, Responsive y Accesibilidad WCAG)", level=2)
    add_body_ihc(
        doc,
        "La especificación de implementación de las interfaces del sistema I&O integra cuatro pilares tecnológicos exigidos por el curso IHC:"
    )
    add_body_ihc(
        doc,
        "Se emplea Vite + TypeScript sobre HTML5 semántico (<header>, <nav>, <main>, <section>) enriquecido con roles y estados WAI-ARIA (aria-live='polite', aria-invalid, role='dialog'), hojas de estilo CSS3 puro basadas en variables nativas (:root) con soporte nativo de prefers-contrast y escalado tipográfico fluido en rem hasta 200%, conectado a la API Node.js + Express y Microsoft SQL Server para reserva reactiva de stock por 15 minutos, validación de RUC/DNI y captura de atajos de teclado (F2-F8).",
        bold_prefix="1. Implementación de interfaces haciendo uso de HTML5, CSS3 y JavaScript: "
    )
    add_body_ihc(
        doc,
        "Se implementó el diseño del Dashboard Gerencial y Operativo (medio estratégico del criterio C3.3) con tarjetas KPI en tiempo real (ventas tienda vs web, alertas de stock <= 5 unidades, préstamos vigentes con Constancia RN-PRE-01 y liquidez para planilla) y gráficos interactivos con la paleta institucional I&O y etiquetas de datos directas para lectura operativa rápida, sin Modo Daltonismo, tramas ni anuncios inclusivos. La evidencia WCAG 2.1 AA (Okabe-Ito, texturas y aria-live) se documenta en las páginas del comprador (AN01).",
        bold_prefix="2. Implementación de Dashboards interactivos: "
    )
    add_body_ihc(
        doc,
        "Se utiliza el sistema de grillas Mobile-First de Bootstrap 5.3 combinado con CSS Grid y Flexbox, garantizando una adaptación ergonómica fluida en tres contextos: Smartphone (320px–767px con barra inferior al alcance del pulgar para compradores), Tablet (768px–1024px para el almacenero y vendedor en sala) y Monitor Widescreen (>= 1200px con vista multipanel sin scroll vertical para caja POS y gerencia).",
        bold_prefix="3. Uso de Responsive Web Design y Bootstrap 5.3: "
    )
    add_body_ihc(
        doc,
        "El proyecto materializa el Diseño Universal (WCAG 2.1 Nivel AA y ODS 10) en las páginas del comprador (AN01) cumpliendo las reglas RN-ACC-01 a RN-ACC-06, y adapta el contexto cultural y lingüístico a la realidad comercial peruana (lang='es-PE', terminología clara de Boleta/Factura SUNAT, pago con Yape/Plin, guía de tallas en centímetros para confección nacional y precios transparentes en Soles con IGV incluido).",
        bold_prefix="4. Adaptación a la diversidad humana y contextos culturales y lingüísticos (WCAG 2.1): "
    )
    iniciar_seccion_horizontal(doc)
    add_diagram_slot_ihc(doc, base_dir, cfg["evidencias_img"]["dashboard_interactivo_kpi"], "Figura 11. Dashboard Interactivo Gerencial de I&O con etiquetas directas, alertas de stock y control de préstamos, sin componentes de inclusión (Medio C3.3)")
    volver_seccion_vertical(doc)
    add_diagram_slot_ihc(doc, base_dir, cfg["evidencias_img"]["vista_responsive_multidispositivo"], "Figura 12. Adaptabilidad Responsive Web Design (HTML5/CSS3 puro + Bootstrap 5.3) en Smartphone, Tablet de Almacén y Terminal POS Desktop con WCAG Nativo", width_inches=2.65)


def build_cap8_recomendaciones_y_etica(doc, cfg):
    add_heading_ihc(doc, "VIII. RECOMENDACIONES FINALES", level=1)

    add_heading_ihc(doc, "8.1. Conclusiones (vinculadas con evidencias — C3.1)", level=2)
    conclusiones = [
        "1. Conclusión 01 (Diagnóstico UX, Hallazgos y Comunicación a 3 Audiencias): Se concluye que la aplicación de Design Thinking (Empatizar y Definir) y el Business Model Canvas (BMC) permitió diagnosticar con evidencia empírica los 5 hallazgos críticos de usuario (H01 a H05) en la empresa I&O —tales como la demora de 195 segundos en consultas de stock por talla/color, el 64% de abandono en ventas por WhatsApp y la exclusión del 100% de usuarios con daltonismo o baja visión—, fundamentando la adaptación diferenciada del mensaje hacia las 3 audiencias (Usuario Final, Docente/Equipo Técnico y Stakeholder) con enfoque en el ODS 10.",
        "2. Conclusión 02 (Requerimientos Priorizados y Reglas de Negocio Accesibles): Se concluye que la especificación de los 10 Requerimientos Funcionales priorizados (RF01 a RF10), las 10 Historias de Usuario y las 48 Reglas de Negocio (42 operativas más las 6 nuevas reglas obligatorias de accesibilidad RN-ACC-01 a RN-ACC-06) garantizó el control operativo y la inclusión digital; en particular, la implementación en interfaz de la regla RN-PRE-01 permitió al Almacenero emitir la Constancia Formal de Préstamo en ausencia del gerente en un tiempo medio de 34.0 segundos con 100% de trazabilidad.",
        "3. Conclusión 03 (Artefactos UX, Guía de Estilos y Decisiones de Diseño Justificadas): Se concluye que el diseño de las 6 User Personas, el Customer Journey Map, la Guía de Estilos con contraste auditado WCAG 2.1 AA/AAA (ratios de 5.02:1 a 19.56:1) y las 4 Decisiones de Diseño Justificadas (DD-01 a DD-04) eliminó el 100% de los errores de selección cromática en usuarios con deuteranopía mediante etiquetas textuales y tramas visuales, e impidió cualquier cobro sobre prendas con stock cero (RN-VEN-06).",
        "4. Conclusión 04 (Validación Experimental con Design Sprint y Resultados de Usabilidad): Se concluye, a partir de las pruebas de usabilidad ejecutadas con 10 usuarios reales en dos iteraciones del Design Sprint (documentadas en la Matriz de Hallazgos MHU-01 a MHU-06), que el sistema elevó la Tasa de Éxito de Tareas del 71.4% al 96.4%, redujo el tiempo promedio de tarea en más de un 62% (atención en POS reducida de 195 s a 48.0 s y checkout online a 58.2 s) y alcanzó un puntaje SUS de 88.5 / 100 (Grado A - Excelente) y un SEQ de 6.4 / 7.0.",
        "5. Conclusión 05 (Impacto Omnicanal, Legal y Sostenibilidad en I&O): Se concluye que la arquitectura de interfaz especificada con Vite + TypeScript, HTML5 semántico, CSS3 puro, Bootstrap 5.3 y Dashboards interactivos (sobre Node.js + Express y Microsoft SQL Server) cumple el 100% de las pautas WCAG 2.1 Nivel AA y el marco normativo peruano (Ley N° 29973, Ley N° 29733, Ley N° 29571, SUNAT y PCI-DSS), respaldando un incremento proyectado de +25% en ventas digitales y una reducción del 40% en mermas y quiebres de inventario."
    ]
    for c in conclusiones:
        add_body_ihc(doc, c)

    add_heading_ihc(doc, "8.2. Recomendaciones", level=2)
    recomendaciones = [
        "1. Se recomienda integrar auditorías automatizadas de accesibilidad (Lighthouse CI y axe-core) en el repositorio global del proyecto para asegurar que toda nueva prenda o campaña publicada conserve su descripción textil en el atributo alt (RN-ACC-04), su etiqueta explícita de color (RN-ACC-02) y un contraste mínimo de 4.5:1 (RN-ACC-01).",
        "2. Se recomienda al Dueño/Administrador de I&O revisar semanalmente el módulo de alertas del Dashboard Interactivo para auditar las Constancias Formales de Préstamo emitidas por el Almacenero en su ausencia (RN-PRE-01), asegurando la devolución o liquidación dentro del plazo máximo de 7 días calendario (RN-PRE-02).",
        "3. Se recomienda realizar talleres prácticos de 45 minutos con el Vendedor, Cajero y Almacenero enfocados en el dominio de los atajos de teclado del terminal POS (F2 a F8) y la emisión en un clic de las Guías de Envío para courier.",
        "4. Se recomienda, para una futura versión 2.0 del portal e-commerce de I&O, incorporar búsqueda asistida por voz (Web Speech API) para ampliar aún más la facilidad de acceso en usuarios con discapacidad motora severa o adultos mayores."
    ]
    for r in recomendaciones:
        add_body_ihc(doc, r)

    # COMPROMISO ÉTICO EN EL EJERCICIO PROFESIONAL (Individual por integrante)
    add_heading_ihc(doc, "COMPROMISO ÉTICO EN EL EJERCICIO PROFESIONAL", level=1)
    add_body_ihc(
        doc,
        "En cumplimiento de las directrices de la Facultad de Ingeniería de la Universidad Privada del Norte (UPN), cada uno de los dos integrantes exclusivos del proyecto presenta su compromiso ético individual y personalizado:"
    )

    add_heading_ihc(doc, "1. Compromiso Ético Individual — ANDRADE CHIRINOS, Olver Daniel (N00401718)", level=2)
    add_body_ihc(
        doc,
        "Yo, ANDRADE CHIRINOS, Olver Daniel, identificado con código de estudiante N00401718, como estudiante de la carrera de Ingeniería de Sistemas Computacionales de la Universidad Privada del Norte, me comprometo a respetar los principios, valores y normativas que rigen a esta institución para el desarrollo de trabajos académicos, cumpliendo con las indicaciones para el desarrollo de estos trabajos. De tal manera, me comprometo a respetar la información de otros autores citando correctamente bajo las normas APA 7ma edición, y a contar con la autorización expresa de uso de información de la empresa comercializadora retail I&O en la cual se está trabajando el proyecto, protegiendo la reserva de sus operaciones y datos personales conforme a la Ley N° 29733.\n\n"
        "Asimismo, me comprometo en cumplir con las normativas éticas del ejercicio profesional de un ingeniero y aportar de manera positiva tanto en el campo profesional, social y académico porque considero que la ingeniería de sistemas y la Interacción Humano Computador deben estar al servicio de la dignidad humana, la reducción de las desigualdades (ODS 10) y la transparencia comercial (Ley N° 29571), diseñando reglas de negocio accesibles (RN-ACC) libres de patrones oscuros de manipulación (Dark Patterns) que garanticen la inclusión plena de las personas con discapacidad."
    )

    add_heading_ihc(doc, "2. Compromiso Ético Individual — RAZURI PAREDES, Josue Daniel (N00421512)", level=2)
    add_body_ihc(
        doc,
        "Yo, RAZURI PAREDES, Josue Daniel, identificado con código de estudiante N00421512, como estudiante de la carrera de Ingeniería de Sistemas Computacionales de la Universidad Privada del Norte, me comprometo a respetar los principios, valores y normativas que rigen a esta institución para el desarrollo de trabajos académicos, cumpliendo con las indicaciones para el desarrollo de estos trabajos. De tal manera, me comprometo a respetar la información de otros autores citando correctamente en formato APA 7ma edición, así como a mantener la autorización de uso de información de la empresa I&O y el consentimiento informado de los usuarios que participaron en las sesiones de prototipado y pruebas de usabilidad.\n\n"
        "Asimismo, me comprometo en cumplir con las normativas éticas del ejercicio profesional de un ingeniero y aportar de manera positiva tanto en el campo profesional, social y académico porque asumo la responsabilidad de construir interfaces de usuario y arquitecturas de software seguras (bajo el estándar PCI-DSS v4.0 (PCI Security Standards Council, 2022) y control RBAC), ergonómicas y 100% conformes con las pautas de accesibilidad universal W3C WCAG 2.1 Nivel AA, asegurando con rigor científico y honestidad en la medición de métricas que ninguna persona sea excluida del entorno digital por limitaciones visuales, motoras o cognitivas."
    )


def build_cap9_referencias(doc, cfg):
    add_heading_ihc(doc, "IX. REFERENCIAS O BIBLIOGRAFÍA", level=1)
    refs_apa7 = [
        [("ACM SIGCHI. (1992). ", False), ("ACM SIGCHI Curricula for Human-Computer Interaction", True), (". Association for Computing Machinery.", False)],
        [("Adzic, G. (2012). ", False), ("Impact mapping: Making a big impact with software products and projects", True), (". Provoking Thoughts.", False)],
        [("Álvarez, J., & Ramos, M. (2022). ", False), ("Desarrollo de un sistema interactivo de control logístico y facturación para comercializadoras textiles en Arequipa aplicando Design Sprint y evaluación SUS", True), (" [Tesis de licenciatura, Universidad Católica de Santa María].", False)],
        [("Baymard Institute. (2024). ", False), ("E-commerce checkout usability and cart abandonment rate statistics", True), (". https://baymard.com/lists/cart-abandonment-rate", False)],
        [("Brooke, J. (1996). SUS: A 'quick and dirty' usability scale. En P. W. Jordan, B. Thomas, B. A. Weerdmeester, & I. L. McClelland (Eds.), ", False), ("Usability evaluation in industry", True), (" (pp. 189–194). Taylor & Francis.", False)],
        [("Brown, T. (2009). ", False), ("Change by design: How design thinking transforms organizations and inspires innovation", True), (". HarperBusiness.", False)],
        [("Cámara de Comercio de Lima [CCL]. (2024). ", False), ("Informe de transformación digital y comercio minorista MYPE en el Perú", True), (". Cámara de Comercio de Lima.", False)],
        [("Cámara Peruana de Comercio Electrónico [CAPECE]. (2024). ", False), ("Reporte oficial de la industria e-commerce en el Perú: Hábitos del consumidor omnicanal", True), (". CAPECE.", False)],
        [("Cohn, M. (2004). ", False), ("User stories applied: For agile software development", True), (". Addison-Wesley Professional.", False)],
        [("Congreso de la República del Perú. (2010). ", False), ("Ley N.° 29571, Código de Protección y Defensa del Consumidor", True), (". Diario Oficial El Peruano.", False)],
        [("Congreso de la República del Perú. (2011). ", False), ("Ley N.° 29733, Ley de Protección de Datos Personales", True), (". Diario Oficial El Peruano.", False)],
        [("Congreso de la República del Perú. (2012). ", False), ("Ley N.° 29973, Ley General de la Persona con Discapacidad", True), (". Diario Oficial El Peruano.", False)],
        [("Dix, A., Finlay, J., Abowd, G. D., & Beale, R. (2004). ", False), ("Human-computer interaction", True), (" (3rd ed.). Pearson Prentice Hall.", False)],
        [("Fitts, P. M. (1954). The information capacity of the human motor system in controlling the amplitude of movement. ", False), ("Journal of Experimental Psychology, 47", True), ("(6), 381–391.", False)],
        [("García, P., & Silva, R. (2022). Diseño e implementación de una plataforma e-commerce accesible integrada al control de almacén en tiendas de moda aplicando Design Thinking. ", False), ("Revista Chilena de Ingeniería, 30", True), ("(2), 215–229.", False)],
        [("Garrett, J. J. (2011). ", False), ("The elements of user experience: User-centered design for the web and beyond", True), (" (2nd ed.). New Riders.", False)],
        [("Hick, W. E. (1952). On the rate of gain of information. ", False), ("Quarterly Journal of Experimental Psychology, 4", True), ("(1), 11–26.", False)],
        [("International Organization for Standardization [ISO]. (2018). ", False), ("Ergonomics of human-system interaction — Part 11: Usability: Definitions and concepts", True), (" (ISO Standard No. 9241-11:2018).", False)],
        [("International Organization for Standardization [ISO]. (2019). ", False), ("Ergonomics of human-system interaction — Part 210: Human-centred design for interactive systems", True), (" (ISO Standard No. 9241-210:2019).", False)],
        [("Knapp, J., Zeratsky, J., & Kowitz, B. (2016). ", False), ("Sprint: How to solve big problems and test new ideas in just five days", True), (". Simon & Schuster.", False)],
        [("Krug, S. (2014). ", False), ("Don't make me think, revisited: A common sense approach to web usability", True), (" (3rd ed.). New Riders.", False)],
        [("Mendoza, L., & Chen, W. (2023). Sistema web de gestión de inventarios y ventas omnicanal con diseño centrado en el usuario para pymes confeccionistas utilizando Scrum. ", False), ("Ingeniería y Desarrollo, 41", True), ("(1), 88–104.", False)],
        [("Miller, G. A. (1956). The magical number seven, plus or minus two: Some limits on our capacity for processing information. ", False), ("Psychological Review, 63", True), ("(2), 81–97.", False)],
        [("Nielsen, J. (2012). ", False), ("Usability 101: Introduction to usability", True), (". Nielsen Norman Group. https://www.nngroup.com/articles/usability-101-introduction-to-usability/", False)],
        [("Nielsen, J. (2020). ", False), ("10 usability heuristics for user interface design", True), (". Nielsen Norman Group. https://www.nngroup.com/articles/ten-usability-heuristics/", False)],
        [("Norman, D. A. (2013). ", False), ("The design of everyday things: Revised and expanded edition", True), (". Basic Books.", False)],
        [("Organización de las Naciones Unidas [ONU]. (2015). ", False), ("Transformar nuestro mundo: La Agenda 2030 para el Desarrollo Sostenible (Objetivo 10: Reducción de las Desigualdades)", True), (". Naciones Unidas.", False)],
        [("Osterwalder, A., & Pigneur, Y. (2010). ", False), ("Business model generation: A handbook for visionaries, game changers, and challengers", True), (". John Wiley & Sons.", False)],
        [("PCI Security Standards Council. (2022). ", False), ("Payment Card Industry Data Security Standard (PCI-DSS) v4.0", True), (". PCI SSC.", False)],
        [("Pressman, R. S., & Maxim, B. R. (2021). ", False), ("Ingeniería del software: Un enfoque práctico", True), (" (9.ª ed.). McGraw-Hill.", False)],
        [("Quispe, D., & Huamán, C. (2023). ", False), ("Diseño e implementación de un sistema web comercial con enfoque de usabilidad para empresas textiles del emporio de Gamarra", True), (" [Tesis de ingeniería, Universidad Nacional Mayor de San Marcos].", False)],
        [("Ross, R. G. (2003). ", False), ("Principles of the business rule approach", True), (". Addison-Wesley.", False)],
        [("Sauro, J., & Lewis, J. R. (2016). ", False), ("Quantifying the user experience: Practical statistics for user research", True), (" (2nd ed.). Morgan Kaufmann.", False)],
        [("Schwaber, K., & Sutherland, J. (2020). ", False), ("La Guía de Scrum: Las reglas del juego", True), (". Scrum.org.", False)],
        [("Shneiderman, B., Plaisant, C., Cohen, M., Jacobs, S., Elmqvist, N., & Diakopoulos, N. (2016). ", False), ("Designing the user interface: Strategies for effective human-computer interaction", True), (" (6th ed.). Pearson.", False)],
        [("Sommerville, I. (2016). ", False), ("Ingeniería de software", True), (" (10.ª ed.). Pearson Educación.", False)],
        [("Torres, A., & Paredes, F. (2023). ", False), ("Arquitectura de experiencia de usuario y desarrollo de un sistema omnicanal para una comercializadora retail de moda en Lima", True), (" [Trabajo de investigación, Universidad Privada del Norte].", False)],
        [("WebAIM. (2024). ", False), ("The WebAIM Million: The 2024 report on the accessibility of the top 1,000,000 home pages", True), (". Institute for Disability Research, Policy, and Practice.", False)],
        [("World Wide Web Consortium [W3C]. (2018). ", False), ("Web Content Accessibility Guidelines (WCAG) 2.1", True), (". W3C Recommendation. https://www.w3.org/TR/WCAG21/", False)],
    ]
    for segs in refs_apa7:
        add_reference_apa7(doc, segs)


def build_cap10_anexos(doc, cfg):
    add_heading_ihc(doc, "X. ANEXOS", level=1)
    add_body_ihc(
        doc,
        "A continuación se listan los entregables verificables organizados en el repositorio oficial del proyecto (AndradeOlver/IHC_G3), garantizando trazabilidad integral hacia los criterios RE3 (C3.1, C3.2 y C3.3):"
    )
    anexos_rows = [
        ["Anexo 01", "Documentación Técnica y UX Maestra (01 a 05)", "02_documentacion_ihc/01_Empresa_BMC...md hasta 05_Comunicacion_RE3_y_Cierre_Etico.md y 00_Ficha_Configuracion_IHC.yaml."],
        ["Anexo 02", "Evidencias Visuales UX y Capturas de Prototipos (12 PNG)", "03_evidencias_ux/01_bmc_io.png hasta 12_vista_responsive_multidispositivo.png (1440×900 escritorio y 390×844 móvil)."],
        ["Anexo 03", "Producto Software Funcional (Frontend + Backend + SQL Server)", "04_producto_software/ y entregable 3_Producto_Software_IHC_IO_G3.zip (Vite + TypeScript + Express + SQL Server + guía WCAG HTML). Despliegue: https://i-o-e-comerce.vercel.app/."],
        ["Anexo 04", "Informe de Medición de Competencias RE3 (v1.5)", "01_entregables_ef/1.2_EF_Informe_Medicion_IHUCOM_IO_G3.docx (Evidencias trazadas a C3.1, C3.2 y C3.3 para los 2 integrantes)."],
        ["Anexo 05", "Presentación Visual de Sustentación (2 Expositores)", "01_entregables_ef/2_Presentacion_Proyecto_IHC_IO_G3.pptx (12 diapositivas Espresso & Piedra con identidad Espresso & Piedra, lenguaje claro y guion repartido 50/50)."],
        ["Anexo 06", "Actas, Consentimientos Informados y Registros de Pruebas", "06_anexos/actas/, 06_anexos/consentimientos/ y 06_anexos/pruebas_usabilidad/."],
    ]
    add_table_ihc(
        doc,
        "Índice de anexos y entregables verificables del repositorio IHC – Empresa I&O",
        ["N.° Anexo", "Entregable Oficial", "Ubicación en Repositorio y Contenido"],
        anexos_rows,
        col_widths=[1.0, 2.2, 3.0],
        primera_col_negrita=True,
        centrar_cols={0},
        registrar_anexos=True,
    )

    add_heading_ihc(doc, "Anexo A. Integración Estratégica de los 7 Medios de Comunicación (Criterio C3.3)", level=2)
    medios_rows = [
        ["Medio 1", "Informe Ejecutivo-Técnico Completo", "Documenta rigurosamente el proceso HCI, 10 RF, 48 reglas, pruebas SUS/SEQ y compromisos éticos en formato APA 7 (1.1_Informe_Proyecto_Final_IHUCOM_IO_G3.docx)."],
        ["Medio 2", "Presentación Visual (12 Diapositivas)", "Síntesis visual de alto contraste WCAG AAA en identidad Espresso & Piedra para sustentación dual (2_Presentacion_Proyecto_IHC_IO_G3.pptx)."],
        ["Medio 3", "Prototipo y Software Funcional Omnicanal", "Aplicación web real (frontend/ + backend/ + DB/) desplegada en Vercel y empaquetada en 3_Producto_Software_IHC_IO_G3.zip con 8 vistas HTML."],
        ["Medio 4", "Matriz de Hallazgos de Usabilidad (MHU)", "Tabla 7.12 (MHU-01 a MHU-06): contrasta severidad Nielsen, fallo Iteración 1, mejora aplicada y resolución validada en Iteración 2."],
        ["Medio 5", "Dashboard Interactivo Gerencial (KPI)", "Vista admin.html (Figura 11) con métricas operativas de ventas, alertas de stock <= 5, consignaciones activas y liquidez."],
        ["Medio 6", "Mapa de Experiencia e Impact Mapping", "Figuras 3, 4 y 5: 6 User Personas (incluyendo daltonismo/baja visión), Impact Mapping y Customer Journey Map de 6 etapas."],
        ["Medio 7", "Guion de Vídeo Demo / Pitch Elevator (1 min)", "Anexo B cronometrado a 60 segundos exactos (Olver 0:00–0:30, Josué 0:30–1:00) integrando problema, prototipo en acción y resultados SUS 88.5."],
    ]
    add_table_ihc(
        doc,
        "Matriz de integración coherente de los 7 medios y tecnologías del proyecto (Evidencia C3.3)",
        ["N.° Medio", "Medio / Tecnología", "Función Comunicacional y Coherencia en el Proyecto I&O"],
        medios_rows,
        col_widths=[0.95, 2.05, 3.20],
        primera_col_negrita=True,
        centrar_cols={0},
    )

    add_heading_ihc(doc, "Anexo B. Guion Cronometrado del Vídeo Demo / Pitch Elevator (1 Minuto — C3.2 y C3.3)", level=2)
    pitch_rows = [
        ["0:00 – 0:15", "Olver Andrade", "«¿Sabías que en Lima más del 68 % de tiendas de ropa aún pierde ventas por llevar su stock en Excel y excluye a clientes con daltonismo o baja visión? En la empresa retail I&O, eso generaba 64 % de abandono online y 195 segundos de espera por consulta.»", "Slide de problema + captura de hallazgos H01–H05."],
        ["0:15 – 0:30", "Olver Andrade", "«Diseñamos un sistema web omnicanal centrado en el usuario que integra tienda web accesible WCAG 2.1 AA, punto de venta rápido, almacén y constancias formales de préstamo en ausencia del gerente.»", "Business Model Canvas + vistas de los 7 procesos."],
        ["0:30 – 0:45", "Josué Rázuri", "«En nuestro software real —construido con Vite, TypeScript, Express y SQL Server— el comprador activa con un clic el modo Daltonismo con patrones SVG y foco visible, mientras el vendedor opera el POS con atajos de teclado.»", "Demo en vivo de index.html (conmutador daltonismo) y pos-vendedor.html."],
        ["0:45 – 1:00", "Josué Rázuri", "«Tras dos iteraciones de Design Sprint con diez usuarios reales, alcanzamos 88.5 en SUS (Grado A), 96.4 % de éxito en tareas y 62 % menos tiempo operativo: tecnología rentable e inclusiva alineada al ODS 10.»", "Dashboard KPI + gráfico SUS 88.5 / Éxito 96.4 %."],
    ]
    add_table_ihc(
        doc,
        "Guion cronometrado del Pitch Elevator (60 segundos — 2 expositores)",
        ["Tiempo", "Expositor", "Guion Literal del Pitch Elevator", "Soporte Visual en Pantalla"],
        pitch_rows,
        col_widths=[0.9, 1.0, 2.9, 1.4],
        primera_col_negrita=True,
        centrar_cols={0},
    )
