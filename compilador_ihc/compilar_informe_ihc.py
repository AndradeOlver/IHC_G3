# ==============================================================================
# MOTOR COMPILADOR DEL INFORME DE PROYECTO FINAL – IHC (UPN 2026-2)
# ==============================================================================
# Uso:
#   python compilador_ihc/compilar_informe_ihc.py
#
# Qué hace:
# 1. Lee `Informacion_IHC/00_Ficha_Configuracion_IHC.yaml`.
# 2. Abre la plantilla oficial `Plantillas_IHC/2026-2_ISC-Informe_Proyecto Final_IHUCOM.docx`,
#    preservando carátula institucional, logo UPN, encabezados, pies e índices automáticos.
# 3. Inyecta el título del proyecto, el docente IHC parametrizado y los 2 únicos
#    integrantes exclusivos (ANDRADE CHIRINOS, Olver Daniel y RAZURI PAREDES, Josue Daniel).
# 4. Elimina las notas e instrucciones de ejemplo de la plantilla e inyecta las
#    Secciones I a X + Compromiso Ético Individual en Arial 11, justificado e interlineado 1.5.
# 5. Genera `Informe_Proyecto_Final_IHC_IO.docx` en la raíz del repositorio IHC.
# ==============================================================================

import os
import sys
import yaml
import docx
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from estilos_ihc import reiniciar_numeracion_tablas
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

YAML_PATH = os.path.join(BASE_DIR, "Informacion_IHC", "00_Ficha_Configuracion_IHC.yaml")
TEMPLATE_PATH = os.path.join(BASE_DIR, "Plantillas_IHC", "2026-2_ISC-Informe_Proyecto Final_IHUCOM.docx")
OUTPUT_PATH = os.path.join(BASE_DIR, "Informe_Proyecto_Final_IHC_IO.docx")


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


def compilar_informe_ihc(output_path=OUTPUT_PATH):
    if not os.path.exists(YAML_PATH):
        raise FileNotFoundError(f"No se encontró la ficha de configuración IHC en: {YAML_PATH}")
    if not os.path.exists(TEMPLATE_PATH):
        raise FileNotFoundError(f"No se encontró la plantilla oficial IHC en: {TEMPLATE_PATH}")

    with open(YAML_PATH, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)

    doc = docx.Document(TEMPLATE_PATH)
    reiniciar_numeracion_tablas()

    # 1. Actualizar Carátula Oficial (Párrafos 15 a 28 de la plantilla IHUCOM)
    titulo_proy = f"“{cfg['proyecto']['titulo']}”"
    set_paragraph_text_preserve_format(doc.paragraphs[15], titulo_proy, bold=True, size_pt=13)
    doc.paragraphs[15].alignment = WD_ALIGN_PARAGRAPH.CENTER

    equipo = cfg.get("equipo", [])
    # Limpiar líneas de autores (P[18] a P[22]) e inyectar únicamente los 2 integrantes exclusivos
    for idx in range(5):
        p_idx = 18 + idx
        if idx < len(equipo):
            est = equipo[idx]
            linea_autor = f"{est['apellidos_nombres']} - {est['codigo_upn']} ({est['participacion']} participación)"
            set_paragraph_text_preserve_format(doc.paragraphs[p_idx], linea_autor, bold=False, size_pt=11)
            doc.paragraphs[p_idx].alignment = WD_ALIGN_PARAGRAPH.CENTER
        else:
            set_paragraph_text_preserve_format(doc.paragraphs[p_idx], "", bold=False, size_pt=11)

    set_paragraph_text_preserve_format(doc.paragraphs[24], cfg["proyecto"]["docente"], bold=False, size_pt=11)
    doc.paragraphs[24].alignment = WD_ALIGN_PARAGRAPH.CENTER

    set_paragraph_text_preserve_format(doc.paragraphs[27], cfg["proyecto"]["ciudad"], bold=False, size_pt=11)
    doc.paragraphs[27].alignment = WD_ALIGN_PARAGRAPH.CENTER

    # 2. Eliminar párrafos de instrucciones de la plantilla desde el párrafo 83 ('RESUMEN.') en adelante
    for p in list(doc.paragraphs[83:]):
        remove_element(p._element)

    # 3. Eliminar cualquier tabla residual de ejemplo
    for t in list(doc.tables):
        remove_element(t._element)

    # 4. Construir las Secciones I a X + Compromiso Ético Individual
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

    doc.save(output_path)
    print(f"[OK] Informe de Proyecto Final IHC compilado exitosamente en: {output_path}")


if __name__ == "__main__":
    compilar_informe_ihc()
