# ==============================================================================
# MÓDULO DE ESTILOS Y COMPONENTES VISUALES PARA WORD – CURSO IHC (UPN 2026-2)
# ==============================================================================
# Norma Oficial UPN (Notas Aclaratorias de la Plantilla IHUCOM):
# Fuente Arial, tamaño 11, alineación justificada, interlineado 1.5, hoja A4,
# formato APA 7ma edición.
# ==============================================================================

import os
import re
import docx
from docx.shared import Inches, Pt, RGBColor, Twips
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

ANCHO_TABLA_DXA = 8505
COLOR_ENCABEZADO = "FFC000"
COLOR_TOTAL = "F2F2F2"
_ROMANOS = {
    "I": 1, "II": 2, "III": 3, "IV": 4, "V": 5,
    "VI": 6, "VII": 7, "VIII": 8, "IX": 9, "X": 10
}
_NUMERACION = {"cap": 0, "n": 0}

_ORDEN_TBLPR = [
    "w:tblStyle", "w:tblpPr", "w:tblOverlap", "w:bidiVisual",
    "w:tblStyleRowBandSize", "w:tblStyleColBandSize", "w:tblW", "w:jc",
    "w:tblCellSpacing", "w:tblInd", "w:tblBorders", "w:shd",
    "w:tblLayout", "w:tblCellMar", "w:tblLook", "w:tblCaption", "w:tblDescription"
]
_ORDEN_TCPR = [
    "w:cnfStyle", "w:tcW", "w:gridSpan", "w:hMerge", "w:vMerge",
    "w:tcBorders", "w:shd", "w:noWrap", "w:tcMar", "w:textDirection",
    "w:tcFitText", "w:vAlign", "w:hideMark"
]


def reiniciar_numeracion_tablas():
    _NUMERACION["cap"] = 0
    _NUMERACION["n"] = 0


def _registrar_capitulo(texto):
    m = re.match(r"^([IVX]+)\.\s", texto.strip())
    if m and m.group(1) in _ROMANOS:
        _NUMERACION["cap"] = _ROMANOS[m.group(1)]
        _NUMERACION["n"] = 0


def _poner_hijo(padre, tag, elemento, orden):
    for viejo in padre.findall(qn(tag)):
        padre.remove(viejo)
    sucesores = orden[orden.index(tag) + 1:]
    padre.insert_element_before(elemento, *sucesores)


def _el(tag, **attrs):
    e = OxmlElement(tag)
    for k, v in attrs.items():
        e.set(qn(f"w:{k}"), str(v))
    return e


def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))


def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)


def add_heading_ihc(doc, text, level=1):
    if level == 1:
        _registrar_capitulo(text)
    style_name = f"Heading {level}" if level in (1, 2) else "Normal"
    try:
        p = doc.add_paragraph(style=style_name)
    except Exception:
        p = doc.add_paragraph()
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_before = Pt(14 if level == 1 else 10)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.left_indent = Pt(0)
    p.paragraph_format.first_line_indent = Pt(0)
    r = p.add_run(text)
    r.font.name = "Arial"
    r.font.bold = True
    if level == 1:
        r.font.size = Pt(13)
        r.font.color.rgb = RGBColor(15, 32, 67)
    elif level == 2:
        r.font.size = Pt(12)
        r.font.color.rgb = RGBColor(25, 50, 95)
    else:
        r.font.size = Pt(11)
        r.font.color.rgb = RGBColor(40, 40, 40)
    return p


def add_body_ihc(doc, text="", bold_prefix="", italic=False, space_after=6, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.left_indent = Pt(0)
    p.paragraph_format.first_line_indent = Pt(0)
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.font.name = "Arial"
        rb.font.size = Pt(11)
        rb.font.bold = True
        rb.font.color.rgb = RGBColor(20, 20, 20)
    if text:
        rt = p.add_run(text)
        rt.font.name = "Arial"
        rt.font.size = Pt(11)
        rt.font.italic = italic
        rt.font.color.rgb = RGBColor(30, 30, 30)
    return p


def _formatear_tabla_ref(table, anchos_dxa):
    tblPr = table._tbl.tblPr
    _poner_hijo(tblPr, "w:tblW", _el("w:tblW", w=ANCHO_TABLA_DXA, type="dxa"), _ORDEN_TBLPR)
    bordes = _el("w:tblBorders")
    for lado in ("top", "left", "bottom", "right", "insideH", "insideV"):
        bordes.append(_el(f"w:{lado}", val="single", sz=4, space=0, color="000000"))
    _poner_hijo(tblPr, "w:tblBorders", bordes, _ORDEN_TBLPR)
    _poner_hijo(tblPr, "w:tblLayout", _el("w:tblLayout", type="fixed"), _ORDEN_TBLPR)
    margenes = _el("w:tblCellMar")
    margenes.append(_el("w:left", w=70, type="dxa"))
    margenes.append(_el("w:right", w=70, type="dxa"))
    _poner_hijo(tblPr, "w:tblCellMar", margenes, _ORDEN_TBLPR)
    for i, col in enumerate(table.columns):
        col.width = Twips(anchos_dxa[i])


def _sombrear(cell, color):
    tcPr = cell._tc.get_or_add_tcPr()
    _poner_hijo(tcPr, "w:shd", _el("w:shd", val="clear", color="auto", fill=color), _ORDEN_TCPR)


def _escribir_celda(cell, texto, size, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT):
    p = cell.paragraphs[0]
    for r in list(p.runs):
        r._r.getparent().remove(r._r)
    p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(2)
    pf.space_after = Pt(2)
    pf.line_spacing = 1.05
    pf.first_line_indent = Pt(0)
    pf.left_indent = Pt(0)
    run = p.add_run("" if texto is None else str(texto))
    run.font.name = "Arial"
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor(0, 0, 0)
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER


def _fila_encabezado_repetible(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(_el("w:cantSplit"))
    trPr.append(_el("w:tblHeader"))


def _parrafo_titulo_tabla(doc, titulo):
    titulo = re.sub(r"^Tabla\s+[\d\.]+\s*\.?\s*", "", titulo.strip())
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
    r2 = p.add_run(titulo)
    r2.font.name = "Arial"
    r2.font.size = Pt(10)
    r2.font.italic = True
    return f"Tabla {numero}"


def _parrafo_nota(doc, nota):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(10)
    p.paragraph_format.line_spacing = 1.15
    r1 = p.add_run("Nota. ")
    r1.font.name = "Arial"
    r1.font.size = Pt(9)
    r1.font.italic = True
    r2 = p.add_run(nota)
    r2.font.name = "Arial"
    r2.font.size = Pt(9)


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
):
    n_cols = len(headers) if headers else len(rows_data[0])
    if font_size is None:
        font_size = {1: 10, 2: 9.5, 3: 9.0, 4: 8.5, 5: 8.5, 6: 8.0}.get(n_cols, 8.0)
    if col_widths is None:
        col_widths = [1] * n_cols
    total = float(sum(col_widths))
    anchos = [int(ANCHO_TABLA_DXA * w / total) for w in col_widths]
    anchos[-1] += ANCHO_TABLA_DXA - sum(anchos)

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
    _formatear_tabla_ref(table, anchos)

    for row in table.rows:
        for i, cell in enumerate(row.cells):
            cell.width = Twips(anchos[i])

    fila = 0
    if titulo_fusionado:
        celda = table.cell(0, 0).merge(table.cell(0, n_cols - 1))
        _escribir_celda(celda, titulo_fusionado, font_size + 0.5, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
        _sombrear(celda, COLOR_ENCABEZADO)
        _fila_encabezado_repetible(table.rows[0])
        fila = 1
    if headers:
        for i, h in enumerate(headers):
            celda = table.rows[fila].cells[i]
            _escribir_celda(celda, h, font_size, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
            _sombrear(celda, COLOR_ENCABEZADO)
        _fila_encabezado_repetible(table.rows[fila])
        fila += 1

    for r_idx, valores in enumerate(rows_data):
        es_total = r_idx in filas_total
        celdas = table.rows[fila + r_idx].cells
        for c_idx in range(n_cols):
            val = valores[c_idx] if c_idx < len(valores) else ""
            negrita = es_total or (c_idx == 0 and primera_col_negrita)
            alin = WD_ALIGN_PARAGRAPH.CENTER if c_idx in centrar_cols else WD_ALIGN_PARAGRAPH.LEFT
            _escribir_celda(celdas[c_idx], val, font_size, bold=negrita, align=alin)
            if es_total:
                _sombrear(celdas[c_idx], COLOR_TOTAL)
            elif c_idx == 0 and primera_col_color:
                _sombrear(celdas[c_idx], primera_col_color)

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
    cell.width = Inches(6.2)
    set_cell_background(cell, "EBF8FF")
    set_cell_margins(cell, top=120, bottom=120, left=180, right=180)

    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="0F2043"/>'
        f'<w:top w:val="none"/><w:right w:val="none"/><w:bottom w:val="none"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(tcBorders)

    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.25
    rt = p.add_run(f"📌 {title}\n")
    rt.font.name = "Arial"
    rt.font.size = Pt(10)
    rt.font.bold = True
    rt.font.color.rgb = RGBColor(15, 32, 67)

    rb = p.add_run(text)
    rb.font.name = "Arial"
    rb.font.size = Pt(9.5)
    rb.font.color.rgb = RGBColor(30, 40, 55)

    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_after = Pt(4)


def add_diagram_slot_ihc(doc, base_dir, rel_image_path, figure_caption, width_inches=5.8):
    full_path = os.path.join(base_dir, rel_image_path)
    if os.path.exists(full_path) and os.path.isfile(full_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(8)
        p_img.paragraph_format.space_after = Pt(4)
        run_img = p_img.add_run()
        run_img.add_picture(full_path, width=Inches(width_inches))
    else:
        table = doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = table.rows[0].cells[0]
        cell.width = Inches(6.0)
        set_cell_background(cell, "F8FAFC")
        set_cell_margins(cell, top=200, bottom=200, left=200, right=200)
        tcPr = cell._tc.get_or_add_tcPr()
        tcBorders = parse_xml(
            f'<w:tcBorders {nsdecls("w")}>'
            f'<w:top w:val="dashed" w:sz="8" w:space="0" w:color="94A3B8"/>'
            f'<w:left w:val="dashed" w:sz="8" w:space="0" w:color="94A3B8"/>'
            f'<w:bottom w:val="dashed" w:sz="8" w:space="0" w:color="94A3B8"/>'
            f'<w:right w:val="dashed" w:sz="8" w:space="0" w:color="94A3B8"/>'
            f'</w:tcBorders>'
        )
        tcPr.append(tcBorders)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r1 = p.add_run(f"[ESPACIO RESERVADO PARA EVIDENCIA VISUAL UX/UI: {figure_caption}]\n")
        r1.font.name = "Arial"
        r1.font.size = Pt(9.5)
        r1.font.bold = True
        r1.font.color.rgb = RGBColor(15, 32, 67)
        r2 = p.add_run(f"Colocar imagen en: {rel_image_path} y volver a ejecutar compilar_informe_ihc.py")
        r2.font.name = "Arial"
        r2.font.size = Pt(9)
        r2.font.italic = True
        r2.font.color.rgb = RGBColor(100, 116, 139)

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(3)
    p_cap.paragraph_format.space_after = Pt(8)
    rc = p_cap.add_run(f"{figure_caption}. Fuente: Elaboración propia.")
    rc.font.name = "Arial"
    rc.font.size = Pt(9.5)
    rc.font.italic = True
    rc.font.color.rgb = RGBColor(60, 60, 60)
