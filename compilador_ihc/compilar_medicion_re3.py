# ==============================================================================
# MOTOR COMPILADOR DEL INFORME DE MEDICIÓN DE COMPETENCIAS RE3 – IHC (v1.5)
# ==============================================================================
# Uso:
#   python compilador_ihc/compilar_medicion_re3.py
#
# Qué hace:
# 1. Lee `Informacion_IHC/00_Ficha_Configuracion_IHC.yaml`.
# 2. Abre la plantilla oficial `Plantillas_IHC/EF_Informe_Medicion_IHUCOM.docx`
#    (Competencia RE3: Comunicación, Versión 1.5, Diciembre del 2026).
# 3. Completa el grupo y la tabla de integrantes exclusivamente con los 2 autores:
#    - ANDRADE CHIRINOS, Olver Daniel (N00401718)
#    - RAZURI PAREDES, Josue Daniel (N00421512)
# 4. Completa las tablas oficiales de mapeo de evidencias para los criterios
#    C3.1, C3.2 y C3.3 e inyecta el Anexo Ejecutivo de Evidencias Directas RE3.
# 5. Genera `Informe_Medicion_Competencias_RE3_IHC_IO.docx` en la raíz del proyecto.
# ==============================================================================

import os
import sys
import yaml
import docx
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ALIGN_VERTICAL

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from estilos_ihc import (
    reiniciar_numeracion_tablas,
    add_heading_ihc,
    add_body_ihc,
    add_table_ihc,
)

YAML_PATH = os.path.join(BASE_DIR, "Informacion_IHC", "00_Ficha_Configuracion_IHC.yaml")
TEMPLATE_PATH = os.path.join(BASE_DIR, "Plantillas_IHC", "EF_Informe_Medicion_IHUCOM.docx")
OUTPUT_PATH = os.path.join(BASE_DIR, "Informe_Medicion_Competencias_RE3_IHC_IO.docx")


def set_paragraph_text(paragraph, new_text, bold=True, size_pt=12):
    for r in paragraph.runs:
        r.text = ""
    run = paragraph.add_run(new_text)
    run.font.name = "Arial"
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.color.rgb = RGBColor(0, 0, 0)


def fill_cell(cell, text, bold=False, size_pt=9.5, align=WD_ALIGN_PARAGRAPH.LEFT):
    p = cell.paragraphs[0]
    for r in list(p.runs):
        r._r.getparent().remove(r._r)
    p.alignment = align
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.05
    run = p.add_run(str(text))
    run.font.name = "Arial"
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.color.rgb = RGBColor(0, 0, 0)
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER


def compilar_medicion_re3(output_path=OUTPUT_PATH):
    if not os.path.exists(YAML_PATH):
        raise FileNotFoundError(f"No se encontró la ficha YAML en: {YAML_PATH}")
    if not os.path.exists(TEMPLATE_PATH):
        raise FileNotFoundError(f"No se encontró la plantilla de medición en: {TEMPLATE_PATH}")

    with open(YAML_PATH, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)

    doc = docx.Document(TEMPLATE_PATH)
    reiniciar_numeracion_tablas()

    # 1. Actualizar Grupo en la portada (Párrafo 15: 'Grupo x')
    set_paragraph_text(doc.paragraphs[15], cfg["proyecto"]["grupo_medicion"], bold=True, size_pt=12)
    doc.paragraphs[15].alignment = WD_ALIGN_PARAGRAPH.CENTER

    # 2. Completar Tabla 0: Integrantes del proyecto (EXCLUSIVAMENTE Olver y Josue)
    t_integrantes = doc.tables[0]
    equipo = cfg["equipo"]
    for idx in range(1, len(t_integrantes.rows)):
        row = t_integrantes.rows[idx]
        if idx <= len(equipo):
            est = equipo[idx - 1]
            fill_cell(row.cells[0], str(idx), bold=True, size_pt=10, align=WD_ALIGN_PARAGRAPH.CENTER)
            fill_cell(
                row.cells[1],
                f"{est['apellidos_nombres']} — Código: {est['codigo_upn']} ({est['participacion']} participación)",
                bold=True,
                size_pt=10,
                align=WD_ALIGN_PARAGRAPH.LEFT,
            )
        else:
            fill_cell(row.cells[0], str(idx), bold=False, size_pt=9.5, align=WD_ALIGN_PARAGRAPH.CENTER)
            fill_cell(row.cells[1], "— (Sin integrante adicional; equipo exclusivo de 2 miembros)", bold=False, size_pt=9, align=WD_ALIGN_PARAGRAPH.LEFT)

    # 3. Completar Tabla 1 (C3.1: Expresión oral y escrita para comunicar conceptos complejos)
    c31_map = {
        2: "Sección II (Págs. 4–7)",
        3: "Pág. 4 — Sec. 2.1 (Brecha digital MYPE textil 68% y carga cognitiva en I&O)",
        4: "Págs. 4–5 — Sec. 2.2 y Tabla 2.1 (5 Hallazgos empíricos de usuario H01 a H05)",
        5: "Sección III (Págs. 8–12)",
        6: "Págs. 10–11 — Sec. 3.3 y Tabla 3.3 (Diagnóstico con Design Thinking: Empatizar y Definir)",
        7: "Págs. 11–12 — Sec. 3.4 (Objetivo general y 4 objetivos específicos HCI/UX)",
        8: "Secciones IV y VI (Págs. 13–18)",
        9: "Págs. 16–17 — Sec. 6.1 y Tabla 6.1 (Matriz comparativa: 65/70 pts con Design Thinking)",
        10: "Sección VII (Págs. 19–31)",
        11: "Págs. 19–21 — Sec. 7.1 y Tablas 7.1–7.3 (10 RF priorizados, 7 RNF y 10 Historias de Usuario)",
        12: "Págs. 23–24 — Sec. 7.3 y Tabla 7.6 (Comparativa y selección de SUS, SEQ, Éxito, Tiempo y WCAG)",
        13: "Págs. 24–26 — Sec. 7.4 y Tablas 7.7–7.9 (6 User Personas incl. daltonismo, Impact Mapping y Journey Map)",
        14: "Págs. 26–27 — Sec. 7.5 y Tabla 7.10 (Guía de Estilos con contraste WCAG 2.1 AA/AAA de 5.02:1 a 19.56:1)",
        15: "Págs. 27–28 — Sec. 7.6 y Tabla 7.11 (Prototipos de los 7 procesos + 4 Decisiones Justificadas DD-01 a DD-04)",
        16: "Págs. 29–30 — Sec. 7.7 y Tablas 7.12–7.14 (Design Sprint 5 días, Matriz MHU-01..06 y 4 Resultados REU-01..04: SUS 88.5)",
        17: "Pág. 32 — Sec. 8.1 (5 Conclusiones vinculadas directamente con evidencias cuantitativas)",
    }
    t_c31 = doc.tables[1]
    for r_idx, val_pag in c31_map.items():
        if r_idx < len(t_c31.rows):
            fill_cell(t_c31.rows[r_idx].cells[1], val_pag, bold=False, size_pt=9)

    # Tabla 2 (Expresión oral C3.1)
    t_oral1 = doc.tables[2]
    fill_cell(
        t_oral1.rows[0].cells[0],
        "EXPRESIÓN ORAL: Exposición del proyecto final (Coherencia demostrada entre Informe, Prototipo Navegable, Matriz de Hallazgos y Resultados SUS 88.5 / Tasa de Éxito 96.4% por Olver Andrade y Josue Razuri).",
        bold=True,
        size_pt=9.5,
    )

    # 4. Completar Tabla 3 (C3.2: Estrategias de comunicación según las 3 audiencias)
    c32_map = {
        2: "Págs. 5–6 — Sec. 2.3 y Tablas 2.2–2.3 (Propuestas + Matriz de mensajes diferenciados para las 3 audiencias: Usuario final, Docente/Equipo técnico y Stakeholder)",
        3: "Págs. 6–7 — Sec. 2.4 y Tabla 2.4 (Impactos Social, Cultural, Político/Legal, Ambiental, Ético y Económico + Accesibilidad e Inclusión ODS 10)",
        4: "Págs. 8–10 — Sec. 3.2 y Tablas 3.1–3.2 (Misión, Visión, 7 Procesos del Negocio y Business Model Canvas BMC de 9 bloques)",
        5: "Págs. 15–16 — Sec. V y Tablas 5.1–5.2 (Justificación técnica de metodologías ágiles, normas ISO 9241-11 / WCAG 2.1 AA y stack de ingeniería)",
        6: "Págs. 19–31 — Sec. VII (Aplicación integrada de Design Thinking, Scrum, Design Sprint y 48 reglas de negocio + RN-ACC)",
        7: "Págs. 30–31 — Sec. 7.8 y Figuras 11–12 (Implementación HTML5/CSS3/JS, Dashboards Okabe-Ito, Bootstrap 5.3 Responsive y WCAG 2.1 AA)",
        8: "Pág. 17 — Sec. 6.2 y Tabla 6.2 (Producto Mínimo Viable MVP estructurado con Design Thinking y priorización MoSCoW)",
    }
    t_c32 = doc.tables[3]
    for r_idx, val_pag in c32_map.items():
        if r_idx < len(t_c32.rows):
            fill_cell(t_c32.rows[r_idx].cells[1], val_pag, bold=False, size_pt=9)

    # Tabla 4 (Soporte de adaptación del mensaje C3.2)
    t_oral2 = doc.tables[4]
    fill_cell(
        t_oral2.rows[0].cells[0],
        "Soporte de la adaptación del mensaje → Pitch Elevator cronometrado (1 min — Anexo B del Informe Final) y Presentación Visual de la sustentación (12 diapositivas orientadas a Usuario Final, Docente/Equipo Técnico y Stakeholder con enfoque ODS 10).",
        bold=True,
        size_pt=9.5,
    )

    # 5. Completar Tabla 5 (C3.3: Integración estratégica de diferentes medios y tecnologías)
    c33_map = {
        2: "Págs. 23–24 y 29–30 — Sec. 7.3 y 7.7.4 (Cuadro comparativo de métricas UX y gráficos de resultados SUS 88.5 / SEQ 6.4)",
        3: "Págs. 24–26 — Sec. 7.4 y Figuras 3–5 (6 User Personas, User Scenarios, Impact Mapping y Mapa de Experiencia / Customer Journey Map)",
        4: "Págs. 27–28 — Sec. 7.6 y Figuras 7–10 (Prototipo navegable de alta fidelidad: E-commerce, POS, Constancia RN-PRE-01 y Almacén)",
        5: "Págs. 29–30 — Sec. 7.7 y Tabla 7.12 (Matriz de hallazgos de usabilidad MHU-01 a MHU-06 antes/después del Design Sprint)",
        6: "Págs. 30–31 — Sec. 7.8 y Figuras 11–12 (Dashboard interactivo gerencial, interfaz responsive Bootstrap 5.3 y barra flotante WCAG 2.1 AA)",
    }
    t_c33 = doc.tables[5]
    for r_idx, val_pag in c33_map.items():
        if r_idx < len(t_c33.rows):
            fill_cell(t_c33.rows[r_idx].cells[1], val_pag, bold=False, size_pt=9)

    # Tabla 6 (Lista de medios de C3.3 — documentamos los 7 medios integrados)
    t_medios = doc.tables[6]
    medios_textos = [
        "1. Informe ejecutivo-técnico completo (Informe_Proyecto_Final_IHC_IO.docx — Secciones I a X en formato APA 7).",
        "2. Presentación visual de sustentación (12 diapositivas con contraste AAA >= 11:1 adaptadas a las 3 audiencias).",
        "3. Prototipo navegable/funcional de alta fidelidad (E-commerce accesible, POS, Constancia Formal RN-PRE-01 y Guía Courier).",
        "4. Matriz de hallazgos de usabilidad (MHU-01 a MHU-06 con severidad de Nielsen y verificación en Iteración 2 — Sec. 7.7).",
        "5. Vídeo demo (Pitch Elevator de 1 min cronometrado con subtítulos accesibles) + 6. Dashboard interactivo (Okabe-Ito) + 7. Mapa de experiencia (Customer Journey Map).",
    ]
    for idx, txt in enumerate(medios_textos):
        if idx < len(t_medios.rows):
            fill_cell(t_medios.rows[idx].cells[0], txt, bold=False, size_pt=9.5)

    # 6. Añadir Anexo Ejecutivo de Evidencias Directas RE3 al final del documento
    add_heading_ihc(doc, "I. SÍNTESIS EJECUTIVA DE EVIDENCIAS VERIFICABLES PARA LA MEDICIÓN RE3", level=1)
    add_body_ihc(
        doc,
        "Con el fin de facilitar la verificación directa por parte del docente evaluador del curso Interacción Humano Computador, a continuación se consolidan las evidencias cuantitativas y cualitativas que respaldan el cumplimiento al 100% de los criterios C3.1, C3.2 y C3.3 en el proyecto de la empresa retail I&O:"
    )

    add_heading_ihc(doc, "1.1. Resumen de Evidencias del Criterio C3.1 (Dominio Oral y Escrito)", level=2)
    c31_res_rows = [
        ["Mínimo 5 hallazgos de usuarios", "5 Hallazgos (H01 a H05)\n[Tabla 2.1 - Sec. 2.2]", "H01: 195 s por consulta de talla/color y 28% de ventas perdidas.\nH02: 64% de abandono en compras por WhatsApp.\nH03: 35% de préstamos a tiendas socias sin constancia en ausencia del gerente.\nH04: 14.2% de error manual en caja, guías de courier y planilla.\nH05: 0% de accesibilidad WCAG 2.1 para daltonismo y baja visión."],
        ["Mínimo 5 requisitos priorizados", "10 RF Priorizados (RF01 a RF10)\n[Tabla 7.1 - Sec. 7.1]", "RF01 (Stock por SKU y etiquetas daltonismo), RF02 (POS rápido y alternativas), RF03 (Carrito 15 min y Checkout PCI-DSS), RF04 (Préstamos y Constancia Formal RN-PRE-01), RF05 (Guías Courier), RF06 (Barra Flotante WCAG 2.1 AA), RF07 a RF10 (Compras, Marketing opt-in, Planilla y Dashboard)."],
        ["Mínimo 3 decisiones de diseño justificadas", "4 Decisiones (DD-01 a DD-04)\n[Tabla 7.11 - Sec. 7.6]", "DD-01: Selector multimodal con etiqueta textual + trama para daltonismo (WCAG 1.4.1).\nDD-02: Flujo Poka-Yoke con conmutador '¿Gerente disponible?' para emitir Constancia RN-PRE-01 (Heurística H5).\nDD-03: Checkout en 3 pasos con reserva de 15 min y 3 reintentos (Ley de Miller/Hick).\nDD-04: POS operable por teclado (F2-F8) y botones de 48x48 px (Ley de Fitts)."],
        ["Mínimo 3 resultados de evaluación de usabilidad", "4 Resultados (REU-01 a REU-04)\n[Tablas 7.13 y 7.14 - Sec. 7.7]", "REU-01: Tasa de éxito subió de 71.4% a 96.4% (error bajó a 2.1%).\nREU-02: Reducción del 62% en tiempo de tarea (POS en 48 s, Constancia RN-PRE-01 en 34 s, Checkout en 58.2 s).\nREU-03: Puntaje SUS = 88.5 / 100 (Grado A - Excelente) y SEQ = 6.4 / 7.0.\nREU-04: 100% de conformidad WCAG 2.1 Nivel AA y 100% de éxito en usuarios con daltonismo."],
        ["Mínimo 3 conclusiones vinculadas con evidencias", "5 Conclusiones (C-01 a C-05)\n[Sec. 8.1]", "Las 5 conclusiones enlazan los objetivos con las evidencias empíricas (H01–H05, RN-PRE-01, RN-ACC-01..06, SUS 88.5, Éxito 96.4%, -62% tiempo y +25% ventas online)."],
    ]
    add_table_ihc(
        doc,
        "Verificación directa de los 5 indicadores obligatorios del Criterio C3.1",
        ["Indicador Exigido por C3.1", "Cumplimiento en I&O", "Síntesis de la Evidencia Empírica Documentada"],
        c31_res_rows,
        col_widths=[1.5, 1.3, 3.4],
        primera_col_negrita=True,
        centrar_cols={1}
    )

    add_heading_ihc(doc, "1.2. Resumen de Evidencias del Criterio C3.2 (Adaptación a 3 Audiencias y Pitch 1 min)", level=2)
    c32_res_rows = [
        ["Audiencia 1: Usuario Final\n(Clientes, personas con discapacidad y operarios)", "Beneficios prácticos, autonomía y facilidad de uso", "Lenguaje claro y cotidiano: compra móvil en < 1 min viendo nombre y textura del color (sin confusión por daltonismo), envío gratis > S/ 150, cobro en POS con teclado y emisión de Constancia de Préstamo en 34 s cuando el gerente no está."],
        ["Audiencia 2: Docente / Equipo Técnico\n(Evaluador IHC y desarrolladores)", "Justificación técnica, proceso HCI, estándares y métricas", "Lenguaje académico-ingenieril: integración de Design Thinking + Scrum + Design Sprint, Leyes de Fitts/Hick/Miller, 10 Heurísticas de Nielsen, HTML5 + WAI-ARIA, contraste >= 4.5:1 y validación con SUS (88.5) y SEQ (6.4)."],
        ["Audiencia 3: Stakeholder\n(Dueño de I&O, inversionistas y tiendas socias)", "Valor de negocio, retorno, legalidad, accesibilidad y ODS 10", "Lenguaje ejecutivo: +25% en ventas digitales, -40% en quiebres/mermas, 100% de control en consignaciones (RN-PRE-01), cumplimiento de Ley 29733, Ley 29571, Ley 29973, SUNAT y PCI-DSS, e inclusión alineada al ODS 10."],
    ]
    add_table_ihc(
        doc,
        "Matriz de adaptación comunicacional para las 3 audiencias (Evidencia C3.2)",
        ["Audiencia", "Foco Estratégico", "Mensaje Adaptado y Ejemplos Pertinentes en I&O"],
        c32_res_rows,
        col_widths=[1.5, 1.3, 3.4],
        primera_col_negrita=True,
        centrar_cols=set()
    )

    add_body_ihc(
        doc,
        "[00:00–00:12 | Olver Andrade]: “¿Sabían que en el sector retail textil peruano el 64% de las ventas digitales se pierde por demoras en WhatsApp y falta de stock real? En la empresa de moda I&O, gestionar el inventario en Excel provocaba esperas de más de 3 minutos en tienda, pérdidas en préstamos de prendas a tiendas aliadas cuando el gerente no estaba, y dejaba fuera a clientes con discapacidad visual o daltonismo.”\n"
        "[00:12–00:30 | Josue Razuri]: “Para resolverlo, aplicamos Design Thinking, Scrum y un Design Sprint de 5 días, creando el Sistema Web Omnicanal Accesible I&O bajo el estándar WCAG 2.1 Nivel AA. Incorporamos un selector multimodal con etiquetas y texturas para personas con daltonismo, un checkout seguro en 3 pasos, un terminal POS por teclado y el flujo Poka-Yoke RN-PRE-01, que permite al almacenero emitir una Constancia Formal de Préstamo en solo 34 segundos.”\n"
        "[00:30–00:46 | Josue Razuri]: “Al evaluar el prototipo en dos iteraciones con usuarios reales y trabajadores de I&O, elevamos la tasa de éxito de tareas al 96.4%, redujimos el tiempo de atención en un 62% y alcanzamos un puntaje SUS de 88.5 sobre 100, Grado A Excelente, con 100% de conformidad en accesibilidad WCAG 2.1 AA.”\n"
        "[00:46–01:00 | Olver Andrade]: “Para I&O, esto significa +25% en ventas online, -40% en quiebres de stock, cumplimiento legal con SUNAT, INDECOPI y la Ley 29733, e inclusión digital real alineada al ODS 10. Tecnología centrada en las personas donde nadie se queda atrás. ¡Muchas gracias!”",
        bold_prefix="Guion Oficial del Vídeo Demo / Pitch Elevator (1 Minuto — C3.2 y C3.3):\n"
    )

    add_heading_ihc(doc, "1.3. Resumen de Evidencias del Criterio C3.3 (Integración de 7 Medios y Tecnologías)", level=2)
    c33_res_rows = [
        ["1. Informe Ejecutivo-Técnico", "Informe_Proyecto_Final_IHC_IO.docx (Secciones I a X)", "Documenta todo el proceso HCI con formato APA 7, tablas accesibles y trazabilidad completa."],
        ["2. Presentación Visual", "12 diapositivas de sustentación (Anexo 05)", "Contraste AAA >= 11:1, síntesis visual por audiencia y cero saturación textual."],
        ["3. Prototipo Navegable / Funcional", "Vistas interactivas de los 7 procesos (Sec. 7.6)", "Operable 100% por teclado, botones >= 48x48 px y selector multimodal para daltonismo."],
        ["4. Matriz de Hallazgos de Usabilidad", "Tabla 7.12 (MHU-01 a MHU-06 en Sec. 7.7)", "Contrasta problemas de la Iteración 1, severidad de Nielsen, mejoras y éxito en Iteración 2."],
        ["5. Dashboard Interactivo", "Panel KPI gerencial y de métricas UX (Sec. 7.8.2)", "Gráficos con paleta Okabe-Ito (segura para daltonismo), tramas y alertas de stock/préstamos."],
        ["6. Mapa de Experiencia e Infografía", "Customer Journey Map e Impact Mapping (Sec. 7.4)", "Visualiza las 6 etapas del viaje del usuario, emociones y puntos de contacto."],
        ["7. Vídeo Demo (Pitch 1 min)", "Demostración audiovisual cronometrada (60 s)", "Integra problema, prototipo en acción, resultados SUS 88.5 e impacto ODS 10 con subtítulos."],
    ]
    add_table_ihc(
        doc,
        "Siete medios estratégicos integrados coherentemente en el proyecto I&O (Supera el mínimo de 5 exigido en C3.3)",
        ["Medio / Tecnología", "Entregable / Ubicación", "Coherencia, Legibilidad y Accesibilidad Aplicada"],
        c33_res_rows,
        col_widths=[1.5, 1.8, 2.9],
        primera_col_negrita=True,
        centrar_cols=set()
    )

    doc.save(output_path)
    print(f"[OK] Informe de Medición de Competencias RE3 compilado exitosamente en: {output_path}")


if __name__ == "__main__":
    compilar_medicion_re3()
