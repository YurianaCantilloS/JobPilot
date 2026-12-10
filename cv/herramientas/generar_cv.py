"""Genera el CV de Yuryana con la MISMA plantilla del CV original (ReportLab, carta).
Uso: python3 generar_cv.py datos.json salida.pdf
"""
import json, sys
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import Color, black
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_RIGHT
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable

DARK = Color(.121569, .160784, .215686)
SUB = Color(.294118, .333333, .388235)
META = Color(.419608, .447059, .501961)
W = 510.72

S = {
 'name': ParagraphStyle('name', fontName='Times-Bold', fontSize=18, leading=21, alignment=TA_CENTER, textColor=DARK),
 'sub': ParagraphStyle('sub', fontName='Times-Bold', fontSize=10.5, leading=13, alignment=TA_CENTER, textColor=SUB),
 'contact': ParagraphStyle('contact', fontName='Times-Roman', fontSize=8.8, leading=11, alignment=TA_CENTER, textColor=black),
 'h': ParagraphStyle('h', fontName='Times-Bold', fontSize=10.8, leading=13, textColor=DARK),
 'body': ParagraphStyle('body', fontName='Times-Roman', fontSize=10, leading=12, alignment=TA_JUSTIFY, textColor=DARK),
 'job': ParagraphStyle('job', fontName='Times-Bold', fontSize=10, leading=12, textColor=black),
 'meta': ParagraphStyle('meta', fontName='Times-Italic', fontSize=8.8, leading=11, textColor=META),
 'metar': ParagraphStyle('metar', fontName='Times-Italic', fontSize=8.8, leading=11, textColor=META, alignment=TA_RIGHT),
 'skill': ParagraphStyle('skill', fontName='Times-Roman', fontSize=9.8, leading=11.8, textColor=DARK),
 'cert': ParagraphStyle('cert', fontName='Times-Roman', fontSize=9.8, leading=11.6, textColor=DARK,
                        leftIndent=14, bulletIndent=2, bulletFontName='Helvetica', bulletFontSize=10),
}

def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def section(story, title, first=False):
    if not first:
        story.append(Spacer(1, 6))
    story.append(Paragraph(esc(title), S['h']))
    story.append(HRFlowable(width='100%', thickness=.9, color=DARK, lineCap='round', spaceBefore=1.45, spaceAfter=3.55))

def meta_row(left, right):
    t = Table([[Paragraph(esc(left), S['meta']), Paragraph(esc(right), S['metar'])]], colWidths=[W*0.5, W*0.5], rowHeights=[12])
    t.setStyle(TableStyle([('LEFTPADDING', (0,0), (-1,-1), 0), ('RIGHTPADDING', (0,0), (0,-1), 0), ('RIGHTPADDING', (1,0), (1,-1), -12),
                           ('TOPPADDING', (0,0), (-1,-1), 0), ('BOTTOMPADDING', (0,0), (-1,-1), 0), ('VALIGN', (0,0), (-1,-1), 'TOP')]))
    return t

def build(d, out):
    L = d.get('labels', {})
    doc = SimpleDocTemplate(out, pagesize=letter, leftMargin=44.64, rightMargin=44.64, topMargin=27.36, bottomMargin=27.36,
                            title=d.get('pdf_title', 'CV - ' + d['nombre'].title()), author=d.get('autor', d['nombre'].title()))
    st = []
    st.append(Paragraph(esc(d['nombre']), S['name']))
    st.append(Paragraph(esc(d['titular']), S['sub']))
    st.append(Spacer(1, 2))
    st.append(Paragraph('&nbsp;&nbsp;|&nbsp;&nbsp;'.join(esc(x) for x in d['contacto']), S['contact']))
    st.append(Paragraph(esc(d['direccion']), S['contact']))
    section(st, L.get('perfil', 'PERFIL PROFESIONAL'))
    st.append(Paragraph(esc(d['perfil']), S['body']))
    section(st, L.get('experiencia', 'EXPERIENCIA PROFESIONAL'))
    for i, e in enumerate(d['experiencia']):
        if i: st.append(Spacer(1, 5))
        st.append(Paragraph(esc(e['cargo']), S['job']))
        st.append(meta_row(e['lugar'], e['fechas']))
        st.append(Paragraph(esc(e['descripcion']), S['body']))
    if d.get('proyectos'):
        section(st, L.get('proyectos', 'PROYECTOS DESTACADOS'))
        for i, p in enumerate(d['proyectos']):
            if i: st.append(Spacer(1, 4))
            st.append(Paragraph('<font name="Times-Bold">- %s</font> <i>(%s)</i>%s %s' % (
                esc(p['nombre']), esc(p['tecnologias']), p.get('punto', '.'), esc(p['descripcion'])), S['body']))
    section(st, L.get('habilidades', 'HABILIDADES TÉCNICAS'))
    for k, v in d['habilidades']:
        st.append(Paragraph('<font name="Times-Bold">%s:</font> %s' % (esc(k), esc(v)), S['skill']))
    section(st, L.get('educacion', 'EDUCACIÓN'))
    for ed in d['educacion']:
        st.append(Paragraph(esc(ed['titulo']), S['job']))
        st.append(meta_row(ed['lugar'], ed['fechas']))
    if d.get('certificaciones'):
        section(st, L.get('certificaciones', 'CERTIFICACIONES'))
        for c in d['certificaciones']:
            st.append(Paragraph(esc(c), S['cert'], bulletText='•'))
    doc.build(st)

if __name__ == '__main__':
    build(json.load(open(sys.argv[1], encoding='utf-8')), sys.argv[2])
