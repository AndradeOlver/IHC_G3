import os
import re
import sys
import docx
from PIL import Image
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from compilar_informe_ihc import cargar_yaml_seguro

YAML_PATH = os.path.join(BASE_DIR, "02_documentacion_ihc", "00_Ficha_Configuracion_IHC.yaml")
TEMPLATE_RE3 = os.path.join(BASE_DIR, "05_plantillas_upn", "EF_Informe_Medicion_IHUCOM.docx")
OUTPUT_RE3 = os.path.join(BASE_DIR, "01_entregables_ef", "1.2_EF_Informe_Medicion_IHUCOM_IO_G3.docx")

_BM_SEQ = {"n": 800}


def _add_bm(paragraph, name):
    _BM_SEQ["n"] += 1
    bid = str(_BM_SEQ["n"])
    p_el = paragraph._p
    bs = OxmlElement("w:bookmarkStart"); bs.set(qn("w:id"), bid); bs.set(qn("w:name"), name)
    be = OxmlElement("w:bookmarkEnd"); be.set(qn("w:id"), bid)
    pPr = p_el.find(qn("w:pPr"))
    p_el.insert((list(p_el).index(pPr) + 1) if pPr is not None else 0, bs)
    p_el.append(be)


def _set_cell_text(cell, text, size=9.2, bold=False, color_hex="1F2937", align=WD_ALIGN_PARAGRAPH.LEFT):
    p = cell.paragraphs[0]
    p.clear()
    p.alignment = align
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.1
    r = p.add_run(text)
    r.font.name = "Arial"
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = RGBColor.from_string(color_hex)
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER


def _set_cell_clickable_ref(cell, texto_ref, bm_target):
    p = cell.paragraphs[0]
    p.clear()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.08

    r1 = p.add_run(texto_ref + "  ")
    r1.font.name = "Arial"; r1.font.size = Pt(8.8); r1.font.color.rgb = RGBColor(31, 41, 55)

    hl = OxmlElement("w:hyperlink")
    hl.set(qn("w:anchor"), bm_target)
    hl.set(qn("w:history"), "1")

    def _mk_r(txt=None, fld=None, instr=None):
        re_el = OxmlElement("w:r")
        rPr = OxmlElement("w:rPr")
        rPr.append(parse_xml(f'<w:rFonts {nsdecls("w")} w:ascii="Arial" w:hAnsi="Arial"/>'))
        rPr.append(parse_xml(f'<w:b {nsdecls("w")}/>'))
        rPr.append(parse_xml(f'<w:color {nsdecls("w")} w:val="005599"/>'))
        rPr.append(parse_xml(f'<w:u {nsdecls("w")} w:val="single"/>'))
        rPr.append(parse_xml(f'<w:sz {nsdecls("w")} w:val="17"/>'))
        re_el.append(rPr)
        if fld:
            fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), fld); re_el.append(fc)
        elif instr:
            it = OxmlElement("w:instrText"); it.set("{http://www.w3.org/XML/1998/namespace}space", "preserve"); it.text = instr; re_el.append(it)
        else:
            te = OxmlElement("w:t"); te.set("{http://www.w3.org/XML/1998/namespace}space", "preserve"); te.text = txt; re_el.append(te)
        return re_el

    hl.append(_mk_r(txt="[Ver síntesis · Pág. "))
    hl.append(_mk_r(fld="begin"))
    hl.append(_mk_r(instr=f" PAGEREF {bm_target} \\h "))
    hl.append(_mk_r(fld="separate"))
    hl.append(_mk_r(txt="—"))
    hl.append(_mk_r(fld="end"))
    hl.append(_mk_r(txt="]"))
    p._p.append(hl)
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER


def _add_styled_table(doc, headers, rows, widths_in, font_pt=8.8):
    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    tbl._tbl.tblPr.append(parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="6" w:space="0" w:color="261E1B"/>'
        '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="261E1B"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="D6CCC2"/>'
        '<w:left w:val="none"/><w:right w:val="none"/><w:insideV w:val="none"/>'
        '</w:tblBorders>'
    ))
    tr0 = tbl.rows[0]._tr.get_or_add_trPr()
    tr0.append(OxmlElement("w:tblHeader")); tr0.append(OxmlElement("w:cantSplit"))
    for ci, h in enumerate(headers):
        c = tbl.rows[0].cells[ci]
        c.width = Inches(widths_in[ci])
        c._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="261E1B"/>'))
        _set_cell_text(c, h, size=font_pt, bold=True, color_hex="FFFFFF", align=WD_ALIGN_PARAGRAPH.CENTER)
    for ri, rv in enumerate(rows, start=1):
        tbl.rows[ri]._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        bg = "FAF7F2" if ri % 2 == 1 else "FFFFFF"
        for ci, val in enumerate(rv):
            c = tbl.rows[ri].cells[ci]
            c.width = Inches(widths_in[ci])
            c._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{bg}"/>'))
            _set_cell_text(c, str(val), size=font_pt, bold=(ci == 0), color_hex="1F2937")
    p_sp = doc.add_paragraph(); p_sp.paragraph_format.space_after = Pt(4)
    return tbl


def _add_sec_title(doc, title, bm_name, page_break=False):
    p = doc.add_paragraph()
    if page_break:
        p.paragraph_format.page_break_before = True
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.line_spacing = 1.25
    r = p.add_run(title)
    r.font.name = "Arial"; r.font.size = Pt(12); r.font.bold = True; r.font.color.rgb = RGBColor(38, 30, 27)
    _add_bm(p, bm_name)
    return p


def compilar_medicion_re3(output_path=OUTPUT_RE3):
    cfg = cargar_yaml_seguro(YAML_PATH)
    proy = cfg["proyecto"]
    mx = cfg["metricas_ux"]
    equipo = cfg["equipo"]

    doc = docx.Document(TEMPLATE_RE3)
    settings = doc.settings.element
    if settings.find(qn("w:updateFields")) is None:
        u = OxmlElement("w:updateFields"); u.set(qn("w:val"), "true"); settings.append(u)

    # 1. Cover updates preserving original Calibri structure
    for p in doc.paragraphs:
        t = p.text.strip()
        if t == "Grupo x":
            for r in p.runs: r.text = ""
            rg = p.add_run(f"Grupo 3  ·  Clase / NRC {proy.get('nrc', '23788')}")
            rg.font.name = "Calibri"; rg.font.size = Pt(16); rg.font.bold = True; rg.font.color.rgb = RGBColor(0, 112, 192)
        elif t == "Versión 1.5":
            for r in p.runs: r.text = ""
            rv = p.add_run(
                f"Proyecto: {proy['titulo']}\n"
                f"Docente: {proy['docente']}  ·  Versión 1.5"
            )
            rv.font.name = "Calibri"; rv.font.size = Pt(10.5); rv.font.bold = True; rv.font.color.rgb = RGBColor(38, 30, 27)

    # 2. Table 0 (Integrantes): ONLY the 2 real members, remove empty rows 3..6!
    t_int = doc.tables[0]
    for idx, est in enumerate(equipo[:2], start=1):
        _set_cell_text(t_int.rows[idx].cells[0], str(idx), size=10, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
        _set_cell_text(t_int.rows[idx].cells[1], f"{est['apellidos_nombres']} — Código UPN: {est['codigo_upn']} ({est['participacion']})", size=10)
    while len(t_int.rows) > 3:
        tr_last = t_int.rows[-1]._tr
        tr_last.getparent().remove(tr_last)

    # 3. Table 1 (C3.1 Evidencias — synced to 1.1_Informe_Proyecto_Final_IHUCOM_IO_G3.docx + Ctrl+Click to Annex I)
    t1 = doc.tables[1]
    c31_map = {
        2:  ("Informe Final 1.1 · Capítulo II (Introducción)", "_Anx_C31"),
        3:  ("Informe Final 1.1 · Sec. 2.1 (Brecha digital MYPE 68 % y carga cognitiva)", "_Anx_C31"),
        4:  ("Informe Final 1.1 · Sec. 2.2 y Tabla 2.1 (5 Hallazgos H01–H05)", "_Anx_C31"),
        5:  ("Informe Final 1.1 · Capítulo III (Análisis del Problema)", "_Anx_C31"),
        6:  ("Informe Final 1.1 · Sec. 3.3, Tabla 3.3 y Figura 2 (Design Thinking)", "_Anx_C31"),
        7:  ("Informe Final 1.1 · Sec. 3.4 (Objetivo general y 3 objetivos específicos)", "_Anx_C31"),
        8:  ("Informe Final 1.1 · Capítulos IV y VI (Bases Teóricas y Soluciones)", "_Anx_C31"),
        9:  ("Informe Final 1.1 · Sec. 6.1 y Tabla 6.1 (Alternativas: 65/70 pts)", "_Anx_C31"),
        10: ("Informe Final 1.1 · Capítulo VII (Metodología Design Thinking + Scrum + Design Sprint)", "_Anx_C31"),
        11: ("Informe Final 1.1 · Sec. 7.1 y Tablas 7.1–7.3 (10 RF priorizados, 7 RNF y 10 HUs)", "_Anx_C31"),
        12: ("Informe Final 1.1 · Sec. 7.3 y Tabla 7.6 (SUS, SEQ, Éxito, Tiempo y WCAG)", "_Anx_C31"),
        13: ("Informe Final 1.1 · Sec. 7.4, Tablas 7.7–7.9 y Figuras 3–5 (6 Personas, Impact Map, Journey)", "_Anx_C31"),
        14: ("Informe Final 1.1 · Sec. 7.5, Tabla 7.10 y Figura 6 (Guía Espresso & Piedra WCAG 2.1 AA/AAA)", "_Anx_C31"),
        15: ("Informe Final 1.1 · Sec. 7.6, Tabla 7.11 y Figuras 7–10 (4 Decisiones DD-01–DD-04 y Prototipos)", "_Anx_C31"),
        16: ("Informe Final 1.1 · Sec. 7.7 y Tablas 7.12–7.14 (Design Sprint, MHU-01..06 y REU-01..04)", "_Anx_C31"),
        17: ("Informe Final 1.1 · Sec. 8.1 (5 Conclusiones C-01–C-05 vinculadas a evidencias)", "_Anx_C31"),
    }
    for r_idx, (txt, bm) in c31_map.items():
        if r_idx < len(t1.rows):
            _set_cell_clickable_ref(t1.rows[r_idx].cells[1], txt, bm)

    # Table 2 (Expresión oral)
    _set_cell_text(
        doc.tables[2].rows[0].cells[0],
        "EXPRESIÓN ORAL: Sustentación dual del proyecto final (2_Presentacion_Proyecto_IHC_IO_G3.pptx — 12 diapositivas, reparto 50/50 entre Olver Andrade y Josué Rázuri), demostración en vivo del software real (https://i-o-e-comerce.vercel.app/ y 3_Producto_Software_IHC_IO_G3.zip) y resultados SUS 88.5 / Éxito 96.4 %.",
        size=9.2, bold=True, color_hex="261E1B"
    )

    # 4. Table 3 (C3.2 Audiencias + Ctrl+Click to Annex II)
    t3 = doc.tables[3]
    c32_map = {
        2: ("Informe Final 1.1 · Sec. 2.3 y Tablas 2.2–2.3 (Propuestas + Matriz de 3 Audiencias)", "_Anx_C32"),
        3: ("Informe Final 1.1 · Sec. 2.4 y Tabla 2.4 (6 Impactos + Inclusión WCAG / ODS 10)", "_Anx_C32"),
        4: ("Informe Final 1.1 · Sec. 3.2, Tablas 3.1–3.2 y Figura 1 (Empresa, 7 Procesos y BMC)", "_Anx_C32"),
        5: ("Informe Final 1.1 · Capítulo V y Tablas 5.1–5.2 (Metodologías, ISO 9241 y Stack)", "_Anx_C32"),
        6: ("Informe Final 1.1 · Capítulo VII (42 reglas operativas + 6 reglas RN-ACC-01..06)", "_Anx_C32"),
        7: ("Informe Final 1.1 · Sec. 7.8 y Figuras 11–12 (Vite+TS+Bootstrap 5.3, Dashboard y Responsive)", "_Anx_C32"),
        8: ("Informe Final 1.1 · Sec. 6.2 y Tabla 6.2 (Producto Mínimo Viable MVP con MoSCoW)", "_Anx_C32"),
    }
    for r_idx, (txt, bm) in c32_map.items():
        if r_idx < len(t3.rows):
            _set_cell_clickable_ref(t3.rows[r_idx].cells[1], txt, bm)

    # Table 4 (Pitch Elevator soporte)
    _set_cell_text(
        doc.tables[4].rows[0].cells[0],
        "Soporte de la adaptación del mensaje → Pitch Elevator de 1 minuto (Anexo B del Informe Final 1.1: Olver 0:00–0:30 / Josué 0:30–1:00) + Presentación visual de 12 diapositivas (2_Presentacion_Proyecto_IHC_IO_G3.pptx).",
        size=9.2, bold=True, color_hex="261E1B"
    )

    # 5. Table 5 (C3.3 Medios + Ctrl+Click to Annex III)
    t5 = doc.tables[5]
    c33_map = {
        2: ("Informe Final 1.1 · Sec. 7.3 y 7.7 (Métricas SUS 88.5, SEQ 6.4/7, Éxito 96.4 %)", "_Anx_C33"),
        3: ("Informe Final 1.1 · Sec. 7.4 y Figuras 3–5 (6 Personas, Impact Mapping y Journey Map)", "_Anx_C33"),
        4: ("Informe Final 1.1 · Sec. 7.6 y Figuras 7–10 (Software y Prototipos de alta fidelidad)", "_Anx_C33"),
        5: ("Informe Final 1.1 · Sec. 7.7 y Tabla 7.12 (Matriz de Hallazgos MHU-01 a MHU-06)", "_Anx_C33"),
        6: ("Informe Final 1.1 · Sec. 7.8 y Figuras 11–12 (Dashboard KPI y Adaptabilidad Responsive)", "_Anx_C33"),
    }
    for r_idx, (txt, bm) in c33_map.items():
        if r_idx < len(t5.rows):
            _set_cell_clickable_ref(t5.rows[r_idx].cells[1], txt, bm)

    # Table 6 (5+ mandatory media checklist)
    t6 = doc.tables[6]
    medios_chk = [
        "1. Informe ejecutivo-técnico completo (01_entregables_ef/1.1_Informe_Proyecto_Final_IHUCOM_IO_G3.docx — APA 7, 4 índices Ctrl+Click).",
        "2. Presentación visual de sustentación (01_entregables_ef/2_Presentacion_Proyecto_IHC_IO_G3.pptx — 12 diapositivas Espresso & Piedra).",
        "3. Software y prototipo funcional real (3_Producto_Software_IHC_IO_G3.zip + despliegue https://i-o-e-comerce.vercel.app/).",
        "4. Matriz de hallazgos de usabilidad (Tabla 7.12 · MHU-01 a MHU-06) + Dashboard KPI (Figura 11) + Journey Map (Figura 5).",
        "5. Guion y soporte de Vídeo Demo / Pitch Elevator de 1 minuto (Anexo B del Informe Final 1.1).",
    ]
    for ri, mtxt in enumerate(medios_chk):
        if ri < len(t6.rows):
            _set_cell_text(t6.rows[ri].cells[0], mtxt, size=9.0, color_hex="1F2937")

    # 6. APPEND RICH VERIFICATION ANNEXES (TARGETS FOR CTRL+CLICK!)
    _add_sec_title(doc, "Anexo I. Síntesis Verificable del Criterio C3.1 (Expresión Oral y Escrita)", "_Anx_C31", page_break=True)
    _add_styled_table(
        doc,
        ["Umbral Exigido (C3.1)", "Cumplimiento I&O", "Síntesis Empírica Documentada en Informe Final 1.1"],
        [
            ["Mín. 5 hallazgos de usuario", "5 Hallazgos (H01–H05)", "195 s por consulta de stock (28 % ventas perdidas), 64 % abandono WhatsApp, 35 % préstamos en papel, 14.2 % error en caja/guías y 0 % conformidad WCAG previa (Sec. 2.2 · Tabla 2.1)."],
            ["Mín. 5 requisitos priorizados", "10 RF + 7 RNF + 10 HU", "RF01–RF10 priorizados con MoSCoW cubriendo los 7 procesos de negocio y 6 reglas de accesibilidad RN-ACC-01..06 (Sec. 7.1–7.2 · Tablas 7.1–7.5)."],
            ["Mín. 3 decisiones justificadas", "4 Decisiones (DD-01–DD-04)", "DD-01 selector multimodal daltonismo (WCAG 1.4.1), DD-02 flujo Poka-Yoke Constancia RN-PRE-01, DD-03 checkout 3 pasos con reintento seguro PCI-DSS, DD-04 POS por teclado F2–F8 (Sec. 7.6 · Tabla 7.11)."],
            ["Mín. 3 resultados usabilidad", "4 Resultados (REU-01–REU-04)", f"Éxito subió de {mx['tasa_exito_iteracion_1']} % a {mx['tasa_exito_iteracion_2']} % (error 2.1 %), ahorro >{mx['reduccion_tiempo_tarea_porcentaje']:.0f} % de tiempo, SUS {mx['sus_promedio']}/100 (Grado A), SEQ {mx['seq_promedio']}/7.0 y 100 % WCAG 2.1 AA (Sec. 7.7 · Tablas 7.12–7.14)."],
            ["Mín. 3 conclusiones con evidencia", "5 Conclusiones (C-01–C-05)", "Cada conclusión enlaza objetivos específicos con métricas verificadas de usabilidad, accesibilidad ODS 10 e impacto comercial (Sec. 8.1)."],
        ],
        [1.45, 1.35, 3.50],
    )

    _add_sec_title(doc, "Anexo II. Síntesis Verificable del Criterio C3.2 (Adaptación a 3 Audiencias y Pitch 1 min)", "_Anx_C32")
    _add_styled_table(
        doc,
        ["Audiencia Objetivo", "Tono y Nivel de Detalle", "Mensaje Adaptado y Soporte Visual en I&O"],
        [
            ["1. Usuario Final\n(Clientes, personas con daltonismo/baja visión y personal I&O)", "Lenguaje claro, cercano y sin jerga técnica; foco en autonomía y facilidad.", "Compra móvil en < 1 minuto con etiquetas claras y modo Daltonismo sin barreras; atención en tienda en 48 s con atajos de teclado y constancia de préstamo en 34 s."],
            ["2. Docente / Equipo Técnico\n(Mg. Hugo Mamanchura y pares ISC)", "Rigor ingenieril, normas ISO 9241-11/210, WCAG 2.1 AA y métricas cuantitativas.", "Proceso integrado Design Thinking + Scrum + Design Sprint; arquitectura real Vite + TypeScript + Express + SQL Server (18 tablas); SUS 88.5, SEQ 6.4/7 y ratios de contraste 5.02:1 a 19.56:1."],
            ["3. Stakeholder\n(Dueño de I&O y aliados comerciales)", "Enfoque ejecutivo en valor de negocio, legalidad e inclusión ODS 10.", "+25 % en ventas digitales, -40 % en mermas/quiebres, 100 % trazabilidad de consignaciones (RN-PRE-01), cumplimiento Leyes 29733/29571/29973 y PCI-DSS."],
        ],
        [1.65, 1.65, 3.00],
    )

    _add_sec_title(doc, "Anexo III. Síntesis Verificable del Criterio C3.3 (Integración de 7 Medios y Evidencias Visuales)", "_Anx_C33")
    _add_styled_table(
        doc,
        ["Medio Integrado", "Archivo / Ubicación Oficial", "Aporte Comunicacional Verificado"],
        [
            ["1. Informe Ejecutivo-Técnico", "01_entregables_ef/1.1_Informe_Proyecto_Final_IHUCOM_IO_G3.docx", "Formato APA 7, 4 índices interactivos Ctrl+Click y secciones horizontales para máxima legibilidad."],
            ["2. Presentación Visual", "01_entregables_ef/2_Presentacion_Proyecto_IHC_IO_G3.pptx", "12 diapositivas en identidad Espresso & Piedra (contraste AAA) con guion 50/50 para 2 expositores."],
            ["3. Producto Software Real", "3_Producto_Software_IHC_IO_G3.zip · https://i-o-e-comerce.vercel.app/", "8 vistas HTML funcionales (frontend Vite/TS + backend Express + BD SQL Server + guía WCAG HTML)."],
            ["4. Matriz de Hallazgos MHU", "Informe 1.1 · Tabla 7.12 (MHU-01 a MHU-06)", "Trazabilidad completa de defectos de Iteración 1, severidad Nielsen y corrección en Iteración 2."],
            ["5. Dashboard Interactivo KPI", "03_evidencias_ux/11_dashboard_interactivo_kpi.png · admin.html", "Panel gerencial de ritmo comercial, liquidez, alertas <= 5 unidades y consignaciones."],
            ["6. Personas, Impact y Journey", "03_evidencias_ux/03, 04 y 05_*.png", "Visualización del viaje de compra omnicanal y metas de 6 arquetipos reales."],
            ["7. Pitch Elevator (1 min)", "Informe Final 1.1 · Anexo B", "Guion cronometrado de 60 segundos articulando problema, demo real y resultados SUS 88.5."],
        ],
        [1.55, 2.25, 2.50],
    )

    # Landscape Visual Gallery (4 key screenshots on 1 clean horizontal page!)
    sec_l = doc.add_section(WD_SECTION.NEW_PAGE)
    sec_l.orientation = WD_ORIENT.LANDSCAPE
    sec_l.page_width = Cm(29.7); sec_l.page_height = Cm(21.0)
    sec_l.top_margin = Cm(1.5); sec_l.bottom_margin = Cm(1.5)
    sec_l.left_margin = Cm(1.8); sec_l.right_margin = Cm(1.8)

    p_g = doc.add_paragraph()
    p_g.paragraph_format.keep_with_next = True; p_g.paragraph_format.space_after = Pt(4)
    rg = p_g.add_run("Evidencia Visual Consolidada del Producto Software y Sistema de Diseño I&O (WCAG 2.1 AA · Espresso & Piedra)")
    rg.font.name = "Arial"; rg.font.size = Pt(11); rg.font.bold = True; rg.font.color.rgb = RGBColor(38, 30, 27)

    gal_imgs = [
        (os.path.join(BASE_DIR, "03_evidencias_ux", "06_guia_estilos_wcag.png"), "A. Guía de Estilos UI y Auditoría WCAG 2.1 AA/AAA"),
        (os.path.join(BASE_DIR, "03_evidencias_ux", "07_prototipo_ecommerce_accesible.png"), "B. E-commerce Comprador (index.html · Modo Daltonismo)"),
        (os.path.join(BASE_DIR, "03_evidencias_ux", "08_prototipo_pos_tienda.png"), "C. Terminal POS Vendedor (pos-vendedor.html · Atajos F2–F8)"),
        (os.path.join(BASE_DIR, "03_evidencias_ux", "11_dashboard_interactivo_kpi.png"), "D. Dashboard Gerencial KPI (admin.html · Mesa de Control)"),
    ]
    tg = doc.add_table(rows=4, cols=2)
    tg.alignment = WD_TABLE_ALIGNMENT.CENTER
    for idx_i, (ip, cap) in enumerate(gal_imgs):
        rr = (idx_i // 2) * 2
        cc = idx_i % 2
        tg.rows[rr]._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        tg.rows[rr + 1]._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        if os.path.exists(ip):
            with Image.open(ip) as im:
                iw, ih = im.size
            ratio = iw / max(1, ih)
            fw = min(4.85, 2.70 * ratio)
            p_im = tg.rows[rr].cells[cc].paragraphs[0]
            p_im.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_im.add_run().add_picture(ip, width=Inches(fw))
        p_cp = tg.rows[rr + 1].cells[cc].paragraphs[0]
        p_cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cp.paragraph_format.space_after = Pt(5)
        rc = p_cp.add_run(cap)
        rc.font.name = "Arial"; rc.font.size = Pt(8.5); rc.font.italic = True; rc.font.color.rgb = RGBColor(87, 76, 70)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    doc.save(output_path)
    print(f"[OK] Informe de Medición RE3 compilado en: {output_path}")


if __name__ == "__main__":
    compilar_medicion_re3()
