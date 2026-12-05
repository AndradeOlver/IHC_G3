import os
import re
import sys
import docx
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from estilos_ihc import (
    reiniciar_numeracion_tablas,
    obtener_registro_indices,
    habilitar_actualizacion_campos,
    agregar_fila_indice_interactiva,
)
from contenido_informe_ihc import (
    build_cap1_resumen,
    build_cap2_introduccion,
    build_cap3_analisis_problema,
    build_cap4_bases_teoricas,
    build_cap5_herramientas,
    build_cap6_generacion_soluciones,
    build_cap7_metodologia,
    build_cap8_recomendaciones_y_etica,
    build_cap9_referencias,
    build_cap10_anexos,
)

YAML_PATH = os.path.join(BASE_DIR, "02_documentacion_ihc", "00_Ficha_Configuracion_IHC.yaml")
TEMPLATE_PATH = os.path.join(BASE_DIR, "05_plantillas_upn", "2026-2_ISC-Informe_Proyecto_Final_IHUCOM.docx")
OUTPUT_PATH = os.path.join(BASE_DIR, "01_entregables_ef", "1.1_Informe_Proyecto_Final_IHUCOM_IO_G3.docx")


def _parse_scalar(val):
    s = val.strip()
    if not s:
        return ""
    if (s.startswith('"') and s.endswith('"')) or (s.startswith("'") and s.endswith("'")):
        return s[1:-1]
    if re.fullmatch(r"-?\d+", s):
        return int(s)
    if re.fullmatch(r"-?\d+\.\d+", s):
        return float(s)
    return s


def _cargar_yaml_stdlib(path):
    cfg = {"proyecto": {}, "equipo": [], "cronograma": [], "metricas_ux": {}, "impacto_negocio": {}, "evidencias_img": {}}
    lines = open(path, "r", encoding="utf-8").read().replace("\r\n", "\n").splitlines()
    sec = None; cur_item = None; sublist_key = None; cur_sub = None
    for raw in lines:
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        ind = len(raw) - len(raw.lstrip(" "))
        if ind == 0 and s.endswith(":"):
            sec = s[:-1].strip(); cur_item = None; sublist_key = None; cur_sub = None
            continue
        if sec in ("proyecto", "metricas_ux", "impacto_negocio", "evidencias_img") and ":" in s:
            k, v = s.split(":", 1)
            cfg[sec][k.strip()] = _parse_scalar(v)
        elif sec == "cronograma":
            if s.startswith("- ") and ":" in s:
                cur_item = {}; cfg["cronograma"].append(cur_item)
                k, v = s[2:].split(":", 1); cur_item[k.strip()] = _parse_scalar(v)
            elif cur_item is not None and ":" in s:
                k, v = s.split(":", 1); cur_item[k.strip()] = _parse_scalar(v)
        elif sec == "equipo":
            if ind == 2 and s.startswith("- ") and ":" in s:
                cur_item = {"archivos_rama": [], "evidencias_rama": [], "tareas_verificables": []}
                cfg["equipo"].append(cur_item); sublist_key = None; cur_sub = None
                k, v = s[2:].split(":", 1); cur_item[k.strip()] = _parse_scalar(v)
            elif cur_item is not None and ind == 4 and s.endswith(":"):
                sublist_key = s[:-1].strip(); cur_sub = None
            elif cur_item is not None and ind == 4 and ":" in s:
                sublist_key = None; k, v = s.split(":", 1); cur_item[k.strip()] = _parse_scalar(v)
            elif cur_item is not None and sublist_key in ("archivos_rama", "evidencias_rama") and s.startswith("- "):
                cur_item[sublist_key].append(_parse_scalar(s[2:]))
            elif cur_item is not None and sublist_key == "tareas_verificables":
                if s.startswith("- ") and ":" in s:
                    cur_sub = {}; cur_item["tareas_verificables"].append(cur_sub)
                    k, v = s[2:].split(":", 1); cur_sub[k.strip()] = _parse_scalar(v)
                elif cur_sub is not None and ":" in s:
                    k, v = s.split(":", 1); cur_sub[k.strip()] = _parse_scalar(v)
    return cfg


def cargar_yaml_seguro(path):
    try:
        import yaml
        with open(path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f)
    except ImportError:
        return _cargar_yaml_stdlib(path)


def set_paragraph_text_preserve_format(paragraph, new_text, bold=False, size_pt=11):
    for r in paragraph.runs:
        r.text = ""
    run = paragraph.add_run(new_text)
    run.font.name = "Arial"
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.color.rgb = RGBColor(0, 0, 0)


def remove_element(el):
    parent = el.getparent()
    if parent is not None:
        parent.remove(el)


def _actualizar_encabezado_y_pie(doc):
    sec = doc.sections[0]
    sec.different_first_page_header_footer = True
    titulo_corto = "Diseño UX/UI y Accesibilidad Universal WCAG 2.1 AA — Empresa Retail I&O"
    for p in sec.header.paragraphs:
        if "Título" in p.text or "<" in p.text:
            for r in p.runs:
                if "<" in r.text or "Título" in r.text or ">" in r.text:
                    r.text = ""
            rn = p.add_run(titulo_corto)
            rn.font.name = "Arial"; rn.font.size = Pt(9); rn.font.italic = True; rn.font.color.rgb = RGBColor(87, 76, 70)

    autores_pie = "Andrade, O.; Razuri, J. — Grupo 3 (NRC 23788)"
    if len(sec.footer.paragraphs) >= 2:
        p0 = sec.footer.paragraphs[0]
        for r in p0.runs: r.text = ""
        ra = p0.add_run(autores_pie)
        ra.font.name = "Arial"; ra.font.size = Pt(8.5); ra.font.color.rgb = RGBColor(87, 76, 70)
        p1 = sec.footer.paragraphs[1]
        for r in p1.runs:
            if "separados" in r.text or ">" in r.text or "<" in r.text:
                r.text = ""


def _insertar_parrafo_antes(doc, ref_element, texto="", bold=False, size_pt=12, color_rgb=(38, 30, 27), page_break=False):
    p_el = OxmlElement("w:p")
    ref_element.addprevious(p_el)
    from docx.text.paragraph import Paragraph
    p = Paragraph(p_el, doc)
    if page_break:
        p.paragraph_format.page_break_before = True
    p.paragraph_format.space_before = Pt(10 if bold else 1.5)
    p.paragraph_format.space_after = Pt(5 if bold else 1.5)
    p.paragraph_format.line_spacing = 1.2
    if texto:
        r = p.add_run(texto)
        r.font.name = "Arial"; r.font.size = Pt(size_pt); r.font.bold = bold; r.font.color.rgb = RGBColor(*color_rgb)
    return p


def _construir_indices_interactivos(doc, anchor_el):
    reg = obtener_registro_indices()
    _insertar_parrafo_antes(doc, anchor_el, "CONTENIDO", bold=True, size_pt=13, page_break=True)
    p_hint = _insertar_parrafo_antes(
        doc, anchor_el,
        "(Presione Ctrl + clic izquierdo sobre cualquier título para navegar directamente a su página).",
        bold=False, size_pt=8.5, color_rgb=(100, 92, 86)
    )
    p_hint.runs[0].font.italic = True
    for lvl, txt, bm in reg["headings"]:
        indent = 0.0 if lvl == 1 else (0.55 if lvl == 2 else 1.1)
        p_row = _insertar_parrafo_antes(doc, anchor_el)
        agregar_fila_indice_interactiva(p_row, txt, bm, indent_cm=indent, bold=(lvl == 1), font_size=(10.2 if lvl == 1 else 9.5))

    _insertar_parrafo_antes(doc, anchor_el, "ÍNDICE DE TABLAS", bold=True, size_pt=13, page_break=True)
    for num, tit, bm in reg["tables"]:
        p_row = _insertar_parrafo_antes(doc, anchor_el)
        agregar_fila_indice_interactiva(p_row, f"{num} {tit}", bm, indent_cm=0.0, bold=False, font_size=9.2)

    _insertar_parrafo_antes(doc, anchor_el, "ÍNDICE DE FIGURAS", bold=True, size_pt=13, page_break=True)
    for num, tit, bm in reg["figures"]:
        p_row = _insertar_parrafo_antes(doc, anchor_el)
        agregar_fila_indice_interactiva(p_row, f"{num} {tit}", bm, indent_cm=0.0, bold=False, font_size=9.3)

    _insertar_parrafo_antes(doc, anchor_el, "ÍNDICE DE ANEXOS", bold=True, size_pt=13, page_break=False)
    for num, tit, bm in reg["annexes"]:
        p_row = _insertar_parrafo_antes(doc, anchor_el)
        agregar_fila_indice_interactiva(p_row, f"{num} {tit}", bm, indent_cm=0.0, bold=False, font_size=9.3)


def compilar_informe_ihc(output_path=OUTPUT_PATH):
    cfg = cargar_yaml_seguro(YAML_PATH)
    doc = docx.Document(TEMPLATE_PATH)
    reiniciar_numeracion_tablas()
    habilitar_actualizacion_campos(doc)
    _actualizar_encabezado_y_pie(doc)

    titulo_proy = f"“{cfg['proyecto']['titulo']}”"
    set_paragraph_text_preserve_format(doc.paragraphs[15], titulo_proy, bold=True, size_pt=13)
    doc.paragraphs[15].alignment = WD_ALIGN_PARAGRAPH.CENTER

    equipo = cfg.get("equipo", [])
    for idx in range(5):
        p_idx = 18 + idx
        if idx < len(equipo):
            est = equipo[idx]
            linea_autor = f"{est['apellidos_nombres']} - {est['codigo_upn']} ({est['participacion']} participación)"
            set_paragraph_text_preserve_format(doc.paragraphs[p_idx], linea_autor, bold=False, size_pt=11)
            doc.paragraphs[p_idx].alignment = WD_ALIGN_PARAGRAPH.CENTER
        else:
            set_paragraph_text_preserve_format(doc.paragraphs[p_idx], "", bold=False, size_pt=11)

    set_paragraph_text_preserve_format(doc.paragraphs[24], f"{cfg['proyecto']['docente']}  (Clase / NRC: {cfg['proyecto'].get('nrc', '23788')})", bold=False, size_pt=11)
    doc.paragraphs[24].alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_text_preserve_format(doc.paragraphs[27], cfg["proyecto"]["ciudad"], bold=False, size_pt=11)
    doc.paragraphs[27].alignment = WD_ALIGN_PARAGRAPH.CENTER

    body = doc.element.body
    p_28_el = doc.paragraphs[28]._p
    children = list(body)
    for el in children[children.index(p_28_el) + 1:]:
        if el.tag.endswith("}sectPr"):
            continue
        remove_element(el)

    build_cap1_resumen(doc, cfg)
    build_cap2_introduccion(doc, cfg)
    build_cap3_analisis_problema(doc, cfg, BASE_DIR)
    build_cap4_bases_teoricas(doc, cfg)
    build_cap5_herramientas(doc, cfg)
    build_cap6_generacion_soluciones(doc, cfg)
    build_cap7_metodologia(doc, cfg, BASE_DIR)
    build_cap8_recomendaciones_y_etica(doc, cfg)
    build_cap9_referencias(doc, cfg)
    build_cap10_anexos(doc, cfg)

    body_list = list(body)
    idx_28 = body_list.index(p_28_el)
    if idx_28 + 1 < len(body_list):
        first_body_el = body_list[idx_28 + 1]
        from docx.text.paragraph import Paragraph
        Paragraph(first_body_el, doc).paragraph_format.page_break_before = True
        _construir_indices_interactivos(doc, first_body_el)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    doc.save(output_path)
    reg = obtener_registro_indices()
    print(f"[OK] Informe IHC compilado en: {output_path}")
    print(f"     Índices interactivos (Ctrl+Click): {len(reg['headings'])} títulos, {len(reg['tables'])} tablas, {len(reg['figures'])} figuras, {len(reg['annexes'])} anexos.")
    print(f"     Secciones configuradas (Vertical/Horizontal): {len(doc.sections)}")


if __name__ == "__main__":
    compilar_informe_ihc()
