import os
import re
from PIL import Image
from docx.shared import Inches, Pt, Cm, RGBColor, Twips
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

ANCHO_TABLA_DXA = 8505
ANCHO_TABLA_LANDSCAPE_DXA = 14000
COLOR_ESPRESSO = "261E1B"
COLOR_TAUPE = "574C46"
COLOR_CREMA = "FAF7F2"
COLOR_PIEDRA = "F4F0EA"
COLOR_BORDE_SUAVE = "D6CCC2"
COLOR_TOTAL = "F4F0EA"

_ROMANOS = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8, "IX": 9, "X": 10}
_NUMERACION = {"cap": 0, "n": 0, "bm_id": 200, "landscape": False}
_INDICE_REG = {"headings": [], "tables": [], "figures": [], "annexes": []}

_ORDEN_TBLPR = ["w:tblStyle", "w:tblpPr", "w:tblOverlap", "w:bidiVisual", "w:tblStyleRowBandSize",
                "w:tblStyleColBandSize", "w:tblW", "w:jc", "w:tblCellSpacing", "w:tblInd",
                "w:tblBorders", "w:shd", "w:tblLayout", "w:tblCellMar", "w:tblLook",
                "w:tblCaption", "w:tblDescription"]
_ORDEN_TCPR = ["w:cnfStyle", "w:tcW", "w:gridSpan", "w:hMerge", "w:vMerge", "w:tcBorders", "w:shd",
               "w:noWrap", "w:tcMar", "w:textDirection", "w:tcFitText", "w:vAlign", "w:hideMark"]


def reiniciar_numeracion_tablas():
    _NUMERACION["cap"] = 0
    _NUMERACION["n"] = 0
    _NUMERACION["bm_id"] = 200
    _NUMERACION["landscape"] = False
    _INDICE_REG["headings"] = []
    _INDICE_REG["tables"] = []
    _INDICE_REG["figures"] = []
    _INDICE_REG["annexes"] = []


def obtener_registro_indices():
    return _INDICE_REG


def _siguiente_bm_id():
    _NUMERACION["bm_id"] += 1
    return str(_NUMERACION["bm_id"])


def _el(tag, **attrs):
    e = OxmlElement(tag)
    for k, v in attrs.items():
        e.set(qn(f"w:{k}"), str(v))
    return e


def _poner_hijo(padre, tag, elemento, orden):
    for viejo in padre.findall(qn(tag)):
        padre.remove(viejo)
    sucesores = orden[orden.index(tag) + 1:]
    padre.insert_element_before(elemento, *sucesores)


def agregar_marcador_parrafo(paragraph, bookmark_name):
    bm_id = _siguiente_bm_id()
    p_el = paragraph._p
    bm_start = _el("w:bookmarkStart", id=bm_id, name=bookmark_name)
    bm_end = _el("w:bookmarkEnd", id=bm_id)
    pPr = p_el.find(qn("w:pPr"))
    if pPr is not None:
        idx = list(p_el).index(pPr) + 1
        p_el.insert(idx, bm_start)
    else:
        p_el.insert(0, bm_start)
    p_el.append(bm_end)
    return bookmark_name


def habilitar_actualizacion_campos(doc):
    settings = doc.settings.element
    if settings.find(qn("w:updateFields")) is None:
        settings.append(_el("w:updateFields", val="true"))


def agregar_fila_indice_interactiva(paragraph, etiqueta_texto, bookmark_name, indent_cm=0.0, bold=False, font_size=9.8):
    paragraph.paragraph_format.left_indent = Cm(indent_cm)
    paragraph.paragraph_format.space_before = Pt(1.5)
    paragraph.paragraph_format.space_after = Pt(1.5)
    paragraph.paragraph_format.line_spacing = 1.15
    paragraph.paragraph_format.tab_stops.add_tab_stop(Cm(15.0), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)

    hlink = OxmlElement("w:hyperlink")
    hlink.set(qn("w:anchor"), bookmark_name)
    hlink.set(qn("w:history"), "1")

    r_txt = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    rPr.append(_el("w:rFonts", ascii="Arial", hAnsi="Arial", cs="Arial"))
    if bold:
        rPr.append(OxmlElement("w:b"))
    rPr.append(_el("w:color", val=COLOR_ESPRESSO if bold else "1F2937"))
    rPr.append(_el("w:sz", val=str(int(font_size * 2))))
    rPr.append(_el("w:szCs", val=str(int(font_size * 2))))
    r_txt.append(rPr)
    t_el = OxmlElement("w:t")
    t_el.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    t_el.text = etiqueta_texto
    r_txt.append(t_el)
    hlink.append(r_txt)

    r_tab = OxmlElement("w:r")
    r_tab.append(OxmlElement("w:tab"))
    hlink.append(r_tab)

    r_begin = OxmlElement("w:r")
    r_begin.append(_el("w:fldChar", fldCharType="begin"))
    hlink.append(r_begin)

    r_instr = OxmlElement("w:r")
    instr = OxmlElement("w:instrText")
    instr.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    instr.text = f" PAGEREF {bookmark_name} \\h "
    r_instr.append(instr)
    hlink.append(r_instr)

    r_sep = OxmlElement("w:r")
    r_sep.append(_el("w:fldChar", fldCharType="separate"))
    hlink.append(r_sep)

    r_num = OxmlElement("w:r")
    rPr2 = OxmlElement("w:rPr")
    rPr2.append(_el("w:rFonts", ascii="Arial", hAnsi="Arial", cs="Arial"))
    rPr2.append(_el("w:color", val="1F2937"))
    rPr2.append(_el("w:sz", val=str(int(font_size * 2))))
    r_num.append(rPr2)
    t_num = OxmlElement("w:t")
    t_num.text = "—"
    r_num.append(t_num)
    hlink.append(r_num)

    r_end = OxmlElement("w:r")
    r_end.append(_el("w:fldChar", fldCharType="end"))
    hlink.append(r_end)

    paragraph._p.append(hlink)


def iniciar_seccion_horizontal(doc):
    if _NUMERACION["landscape"]:
        return doc.sections[-1]
    sec = doc.add_section(WD_SECTION.NEW_PAGE)
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width = Cm(29.7)
    sec.page_height = Cm(21.0)
    sec.top_margin = Cm(1.9)
    sec.bottom_margin = Cm(1.9)
    sec.left_margin = Cm(2.2)
    sec.right_margin = Cm(2.2)
    sec.different_first_page_header_footer = False
    sec.header.is_linked_to_previous = True
    sec.footer.is_linked_to_previous = True
    _NUMERACION["landscape"] = True
    return sec


def volver_seccion_vertical(doc):
    if not _NUMERACION["landscape"]:
        return doc.sections[-1]
    sec = doc.add_section(WD_SECTION.NEW_PAGE)
    sec.orientation = WD_ORIENT.PORTRAIT
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.5)
    sec.bottom_margin = Cm(2.5)
    sec.left_margin = Cm(3.0)
    sec.right_margin = Cm(3.0)
    sec.different_first_page_header_footer = False
    sec.header.is_linked_to_previous = True
    sec.footer.is_linked_to_previous = True
    _NUMERACION["landscape"] = False
    return sec


def _registrar_capitulo(texto):
    m = re.match(r"^([IVX]+)\.\s", texto.strip())
    if m and m.group(1) in _ROMANOS:
        _NUMERACION["cap"] = _ROMANOS[m.group(1)]
        _NUMERACION["n"] = 0


def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    _poner_hijo(tcPr, "w:shd", _el("w:shd", val="clear", color="auto", fill=fill_hex), _ORDEN_TCPR)


def set_cell_margins(cell, top=90, bottom=90, left=120, right=120):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    _poner_hijo(tcPr, "w:tcMar", tcMar, _ORDEN_TCPR)


def add_heading_ihc(doc, text, level=1, page_break=None):
    if level == 1:
        _registrar_capitulo(text)
    style_name = f"Heading {level}" if level in (1, 2, 3) else "Normal"
    try:
        p = doc.add_paragraph(style=style_name)
    except Exception:
        p = doc.add_paragraph()

    if page_break is None:
        page_break = (level == 1 and text.strip().upper() != "ABSTRACT" and len(_INDICE_REG["headings"]) > 0 and not _NUMERACION["landscape"])
    if page_break:
        p.paragraph_format.page_break_before = True

    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_before = Pt(12 if level == 1 else 9)
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.line_spacing = 1.5
    r = p.add_run(text)
    r.font.name = "Arial"
    r.font.bold = True
    if level == 1:
        r.font.size = Pt(13)
        r.font.color.rgb = RGBColor(38, 30, 27)
    elif level == 2:
        r.font.size = Pt(12)
        r.font.color.rgb = RGBColor(87, 76, 70)
    else:
        r.font.size = Pt(11)
        r.font.color.rgb = RGBColor(45, 38, 35)

    bm = f"_TocH_{len(_INDICE_REG['headings']) + 1}"
    agregar_marcador_parrafo(p, bm)
    _INDICE_REG["headings"].append((level, text.strip(), bm))
    return p


def add_body_ihc(doc, text="", bold_prefix="", italic=False, space_after=6, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.5
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.font.name = "Arial"
        rb.font.size = Pt(11)
        rb.font.bold = True
        rb.font.color.rgb = RGBColor(38, 30, 27)
    if text:
        rt = p.add_run(text)
        rt.font.name = "Arial"
        rt.font.size = Pt(11)
        rt.font.italic = italic
        rt.font.color.rgb = RGBColor(30, 30, 30)
    return p


def add_reference_apa7(doc, segments):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.5)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.5
    for seg_text, is_italic in segments:
        r = p.add_run(seg_text)
        r.font.name = "Arial"
        r.font.size = Pt(11)
        r.font.italic = bool(is_italic)
        r.font.color.rgb = RGBColor(28, 25, 23)
    return p


def _formatear_tabla_ref(table, anchos_dxa, ancho_total_dxa):
    tblPr = table._tbl.tblPr
    _poner_hijo(tblPr, "w:tblW", _el("w:tblW", w=ancho_total_dxa, type="dxa"), _ORDEN_TBLPR)
    bordes = _el("w:tblBorders")
    bordes.append(_el("w:top", val="single", sz=8, space=0, color=COLOR_ESPRESSO))
    bordes.append(_el("w:bottom", val="single", sz=8, space=0, color=COLOR_ESPRESSO))
    bordes.append(_el("w:insideH", val="single", sz=4, space=0, color=COLOR_BORDE_SUAVE))
    bordes.append(_el("w:left", val="none"))
    bordes.append(_el("w:right", val="none"))
    bordes.append(_el("w:insideV", val="none"))
    _poner_hijo(tblPr, "w:tblBorders", bordes, _ORDEN_TBLPR)
    _poner_hijo(tblPr, "w:tblLayout", _el("w:tblLayout", type="fixed"), _ORDEN_TBLPR)
    margenes = _el("w:tblCellMar")
    margenes.append(_el("w:left", w=85, type="dxa"))
    margenes.append(_el("w:right", w=85, type="dxa"))
    margenes.append(_el("w:top", w=55, type="dxa"))
    margenes.append(_el("w:bottom", w=55, type="dxa"))
    _poner_hijo(tblPr, "w:tblCellMar", margenes, _ORDEN_TBLPR)
    for i, col in enumerate(table.columns):
        col.width = Twips(anchos_dxa[i])


def _escribir_celda(cell, texto, size, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT, color_rgb=(25, 22, 20)):
    p = cell.paragraphs[0]
    for r in list(p.runs):
        r._r.getparent().remove(r._r)
    p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(2)
    pf.space_after = Pt(2)
    pf.line_spacing = 1.08
    pf.first_line_indent = Pt(0)
    pf.left_indent = Pt(0)
    run = p.add_run("" if texto is None else str(texto))
    run.font.name = "Arial"
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor(*color_rgb)
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER


def _evitar_corte_fila(row):
    trPr = row._tr.get_or_add_trPr()
    if trPr.find(qn("w:cantSplit")) is None:
        trPr.append(_el("w:cantSplit"))


def _fila_encabezado_repetible(row):
    trPr = row._tr.get_or_add_trPr()
    if trPr.find(qn("w:cantSplit")) is None:
        trPr.append(_el("w:cantSplit"))
    if trPr.find(qn("w:tblHeader")) is None:
        trPr.append(_el("w:tblHeader"))


def _parrafo_titulo_tabla(doc, titulo):
    titulo_limpio = re.sub(r"^Tabla\s+[\d\.]+\s*\.?\s*", "", titulo.strip())
    _NUMERACION["n"] += 1
    cap = _NUMERACION["cap"]
    numero = f"{cap}.{_NUMERACION['n']}" if cap else str(_NUMERACION["n"])
    p = doc.add_paragraph()
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    r1 = p.add_run(f"Tabla {numero}. ")
    r1.font.name = "Arial"
    r1.font.size = Pt(10)
    r1.font.bold = True
    r1.font.color.rgb = RGBColor(38, 30, 27)
    r2 = p.add_run(titulo_limpio)
    r2.font.name = "Arial"
    r2.font.size = Pt(10)
    r2.font.italic = True
    r2.font.color.rgb = RGBColor(55, 48, 45)

    bm = f"_Tab_{len(_INDICE_REG['tables']) + 1}"
    agregar_marcador_parrafo(p, bm)
    _INDICE_REG["tables"].append((f"Tabla {numero}.", titulo_limpio, bm))
    return f"Tabla {numero}"


def _parrafo_nota(doc, nota):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(9)
    p.paragraph_format.line_spacing = 1.15
    r1 = p.add_run("Nota. ")
    r1.font.name = "Arial"
    r1.font.size = Pt(9)
    r1.font.italic = True
    r1.font.color.rgb = RGBColor(87, 76, 70)
    r2 = p.add_run(nota)
    r2.font.name = "Arial"
    r2.font.size = Pt(9)
    r2.font.color.rgb = RGBColor(65, 60, 58)


def add_table_ihc(
    doc,
    title_caption,
    headers,
    rows_data,
    col_widths=None,
    nota="Elaboración propia.",
    font_size=None,
    filas_total=(),
    primera_col_negrita=False,
    titulo_fusionado=None,
    primera_col_color=None,
    centrar_cols=None,
    registrar_anexos=False,
):
    n_cols = len(headers) if headers else len(rows_data[0])
    ancho_total = ANCHO_TABLA_LANDSCAPE_DXA if _NUMERACION["landscape"] else ANCHO_TABLA_DXA
    if font_size is None:
        if _NUMERACION["landscape"]:
            font_size = {1: 10, 2: 10, 3: 9.5, 4: 9.5, 5: 9, 6: 8.8, 7: 8.5, 8: 8.3}.get(n_cols, 8.2)
        else:
            font_size = {1: 10, 2: 9.8, 3: 9.3, 4: 8.8, 5: 8.5}.get(n_cols, 8.0)
    if col_widths is None:
        col_widths = [1] * n_cols
    total = float(sum(col_widths))
    anchos = [int(ancho_total * w / total) for w in col_widths]
    anchos[-1] += ancho_total - sum(anchos)

    if centrar_cols is None:
        centrar_cols = set()
        for c in range(n_cols):
            valores = [str(f[c]) for f in rows_data if c < len(f)]
            if valores and max(len(v) for v in valores) <= 14:
                centrar_cols.add(c)
    centrar_cols = set(centrar_cols)

    if title_caption:
        _parrafo_titulo_tabla(doc, title_caption)

    filas_cabecera = (1 if titulo_fusionado else 0) + (1 if headers else 0)
    table = doc.add_table(rows=len(rows_data) + filas_cabecera, cols=n_cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    _formatear_tabla_ref(table, anchos, ancho_total)

    for row in table.rows:
        for i, cell in enumerate(row.cells):
            cell.width = Twips(anchos[i])

    fila = 0
    if titulo_fusionado:
        celda = table.cell(0, 0).merge(table.cell(0, n_cols - 1))
        _escribir_celda(celda, titulo_fusionado, font_size + 0.5, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, color_rgb=(255, 255, 255))
        set_cell_background(celda, COLOR_ESPRESSO)
        _fila_encabezado_repetible(table.rows[0])
        fila = 1
    if headers:
        for i, h in enumerate(headers):
            celda = table.rows[fila].cells[i]
            _escribir_celda(celda, h, font_size, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, color_rgb=(255, 255, 255))
            set_cell_background(celda, COLOR_ESPRESSO)
        _fila_encabezado_repetible(table.rows[fila])
        fila += 1

    for r_idx, valores in enumerate(rows_data):
        es_total = r_idx in filas_total
        row_obj = table.rows[fila + r_idx]
        _evitar_corte_fila(row_obj)
        celdas = row_obj.cells
        bg_row = COLOR_TOTAL if es_total else (COLOR_CREMA if r_idx % 2 == 1 else "FFFFFF")
        for c_idx in range(n_cols):
            val = valores[c_idx] if c_idx < len(valores) else ""
            negrita = es_total or (c_idx == 0 and primera_col_negrita)
            alin = WD_ALIGN_PARAGRAPH.CENTER if c_idx in centrar_cols else WD_ALIGN_PARAGRAPH.LEFT
            _escribir_celda(celdas[c_idx], val, font_size, bold=negrita, align=alin)
            if es_total:
                set_cell_background(celdas[c_idx], COLOR_TOTAL)
            elif c_idx == 0 and primera_col_color:
                set_cell_background(celdas[c_idx], primera_col_color)
            else:
                set_cell_background(celdas[c_idx], bg_row)
        if registrar_anexos and len(valores) >= 2:
            bm = f"_Anx_{len(_INDICE_REG['annexes']) + 1}"
            agregar_marcador_parrafo(celdas[0].paragraphs[0], bm)
            _INDICE_REG["annexes"].append((f"{valores[0]}.", str(valores[1]), bm))

    if nota:
        _parrafo_nota(doc, nota)
    else:
        p_sp = doc.add_paragraph()
        p_sp.paragraph_format.space_after = Pt(4)
    return table


def add_callout_ihc(doc, text, title="SUSTENTO DE INTERACCIÓN HUMANO COMPUTADOR / ACCESIBILIDAD WCAG 2.1"):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.rows[0].cells[0]
    cell.width = Inches(9.2 if _NUMERACION["landscape"] else 6.0)
    _evitar_corte_fila(table.rows[0])
    set_cell_background(cell, COLOR_CREMA)
    set_cell_margins(cell, top=110, bottom=110, left=160, right=160)

    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{COLOR_ESPRESSO}"/>'
        f'<w:top w:val="none"/><w:right w:val="none"/><w:bottom w:val="none"/>'
        f'</w:tcBorders>'
    )
    _poner_hijo(tcPr, "w:tcBorders", tcBorders, _ORDEN_TCPR)

    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.25
    rt = p.add_run(f"{title}\n")
    rt.font.name = "Arial"
    rt.font.size = Pt(10)
    rt.font.bold = True
    rt.font.color.rgb = RGBColor(38, 30, 27)

    rb = p.add_run(text)
    rb.font.name = "Arial"
    rb.font.size = Pt(9.5)
    rb.font.color.rgb = RGBColor(55, 48, 45)

    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_after = Pt(4)


def resolver_imagen_evidencia(base_dir, rel_image_path):
    p = os.path.join(base_dir, rel_image_path)
    if os.path.exists(p) and os.path.isfile(p):
        return p
    return None


def add_diagram_slot_ihc(doc, base_dir, rel_image_path, figure_caption, width_inches=None, nota="Elaboración propia.", nueva_pagina=False):
    m = re.match(r"^(Figura\s+[\dA-Za-z]+)\.?\s*(.*)$", figure_caption.strip())
    fig_num = m.group(1) if m else "Figura"
    fig_title = m.group(2).strip() if m else figure_caption.strip()

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_title.paragraph_format.keep_with_next = True
    if nueva_pagina:
        p_title.paragraph_format.page_break_before = True
    p_title.paragraph_format.space_before = Pt(6)
    p_title.paragraph_format.space_after = Pt(3)
    p_title.paragraph_format.line_spacing = 1.15
    r1 = p_title.add_run(f"{fig_num}. ")
    r1.font.name = "Arial"
    r1.font.size = Pt(10)
    r1.font.bold = True
    r1.font.color.rgb = RGBColor(38, 30, 27)
    r2 = p_title.add_run(fig_title)
    r2.font.name = "Arial"
    r2.font.size = Pt(10)
    r2.font.italic = True
    r2.font.color.rgb = RGBColor(55, 48, 45)

    bm = f"_Fig_{len(_INDICE_REG['figures']) + 1}"
    agregar_marcador_parrafo(p_title, bm)
    _INDICE_REG["figures"].append((f"{fig_num}.", fig_title, bm))

    full_path = resolver_imagen_evidencia(base_dir, rel_image_path)
    if full_path:
        max_w = 9.0 if _NUMERACION["landscape"] else 5.8
        max_h = 4.95 if _NUMERACION["landscape"] else 6.0
        if width_inches is not None:
            max_w = min(max_w, float(width_inches))
        with Image.open(full_path) as im:
            iw, ih = im.size
        ratio = iw / max(1, ih)
        final_w = max_w
        if final_w / ratio > max_h:
            final_w = max_h * ratio

        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.keep_with_next = True
        p_img.paragraph_format.space_before = Pt(2)
        p_img.paragraph_format.space_after = Pt(3)
        p_img.add_run().add_picture(full_path, width=Inches(final_w))
    else:
        p_miss = doc.add_paragraph()
        p_miss.alignment = WD_ALIGN_PARAGRAPH.CENTER
        rm = p_miss.add_run(f"[Evidencia visual no encontrada: {rel_image_path}]")
        rm.font.name = "Arial"; rm.font.size = Pt(9.5); rm.font.italic = True

    _parrafo_nota(doc, nota)
