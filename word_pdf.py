"""Conversor de Word (.docx) para PDF do Meu Conversor.

Lê o documento na ordem em que ele aparece (parágrafos, tabelas, imagens,
listas, cabeçalho e rodapé) e desenha o PDF com ReportLab. Não depende de
LibreOffice nem de nenhum programa instalado no servidor.

Uso:  pdf_bytes = docx_para_pdf(docx_bytes)
"""
import io
import re

from docx import Document
from docx.oxml.ns import qn
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, Frame, Image, PageBreak,
                                PageTemplate, Paragraph, Spacer, Table,
                                TableStyle)

NS_WP = 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'
NS_A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
NS_R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'

MARCA_TAB = '\x00TAB\x00'
MARCA_PAGINA = '{{PAGINA}}'
MARCA_TOTAL = '{{TOTAL}}'

CORES_DESTAQUE = {
    'yellow': '#FFFF00', 'green': '#00FF00', 'cyan': '#00FFFF',
    'magenta': '#FF00FF', 'blue': '#0000FF', 'red': '#FF0000',
    'lightGray': '#D3D3D3', 'darkYellow': '#808000',
}


def _local(el):
    return el.tag.rsplit('}', 1)[-1] if isinstance(el.tag, str) else ''


def _fonte(nome):
    """Mapeia o nome da fonte do Word para uma das fontes embutidas no PDF."""
    n = (nome or '').lower()
    if any(k in n for k in ('courier', 'consolas', 'mono', 'lucida console')):
        return 'Courier'
    if any(k in n for k in ('times', 'cambria', 'georgia', 'garamond',
                            'palatino', 'book antiqua', 'century')) and 'sans' not in n:
        return 'Times-Roman'
    return 'Helvetica'


def _limpar(texto):
    """Remove o que as fontes embutidas não conseguem desenhar."""
    saida = []
    for ch in texto:
        try:
            ch.encode('cp1252')
            saida.append(ch)
        except UnicodeEncodeError:
            if ch in '‐‑‒':
                saida.append('-')
            elif ch in '    ':
                saida.append(' ')
    return ''.join(saida)


def _esc(texto):
    texto = (texto.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))
    return re.sub(r' {2,}', lambda m: ' ' + '&nbsp;' * (len(m.group()) - 1), texto)


def _hex(cor, padrao=None):
    if cor and re.fullmatch(r'[0-9A-Fa-f]{6}', cor):
        return '#' + cor.upper()
    return padrao


def _romano(n):
    r, pares = '', [(1000, 'm'), (900, 'cm'), (500, 'd'), (400, 'cd'), (100, 'c'),
                    (90, 'xc'), (50, 'l'), (40, 'xl'), (10, 'x'), (9, 'ix'),
                    (5, 'v'), (4, 'iv'), (1, 'i')]
    for v, s in pares:
        while n >= v:
            r += s
            n -= v
    return r


def _formatar_numero(n, fmt):
    if fmt == 'lowerLetter':
        return chr(96 + (n - 1) % 26 + 1) * (1 + (n - 1) // 26)
    if fmt == 'upperLetter':
        return chr(64 + (n - 1) % 26 + 1) * (1 + (n - 1) // 26)
    if fmt == 'lowerRoman':
        return _romano(n)
    if fmt == 'upperRoman':
        return _romano(n).upper()
    return str(n)


class _Conversor:
    def __init__(self, doc):
        self.doc = doc
        estilos = doc.styles.element
        self.estilos = {}
        for st in estilos.findall(qn('w:style')):
            self.estilos[st.get(qn('w:styleId'))] = st
        self.estilo_par_padrao = None
        self.estilo_tab_padrao = None
        for sid, st in self.estilos.items():
            if st.get(qn('w:default')) == '1':
                if st.get(qn('w:type')) == 'paragraph':
                    self.estilo_par_padrao = sid
                elif st.get(qn('w:type')) == 'table':
                    self.estilo_tab_padrao = sid
        pad = estilos.find(qn('w:docDefaults'))
        self.ppr_padrao = self.rpr_padrao = None
        if pad is not None:
            self.ppr_padrao = pad.find(qn('w:pPrDefault') + '/' + qn('w:pPr'))
            self.rpr_padrao = pad.find(qn('w:rPrDefault') + '/' + qn('w:rPr'))
        self._carregar_numeracao()
        self.contadores = {}
        self.usa_total = False

    # ----- estilos ---------------------------------------------------
    def _cadeia(self, sid):
        vistos = set()
        while sid and sid in self.estilos and sid not in vistos:
            vistos.add(sid)
            st = self.estilos[sid]
            yield st
            base = st.find(qn('w:basedOn'))
            sid = base.get(qn('w:val')) if base is not None else None

    def _cadeia_ppr(self, p, ppr_num=None):
        cad = []
        ppr = p.find(qn('w:pPr'))
        if ppr is not None:
            cad.append(ppr)
        sid = None
        if ppr is not None and ppr.find(qn('w:pStyle')) is not None:
            sid = ppr.find(qn('w:pStyle')).get(qn('w:val'))
        sid = sid or self.estilo_par_padrao
        for st in self._cadeia(sid):
            x = st.find(qn('w:pPr'))
            if x is not None:
                cad.append(x)
        if ppr_num is not None:
            cad.append(ppr_num)
        if self.ppr_padrao is not None:
            cad.append(self.ppr_padrao)
        return cad, sid

    def _cadeia_rpr(self, r, sid_par):
        cad = []
        rpr = r.find(qn('w:rPr')) if r is not None else None
        if rpr is not None:
            cad.append(rpr)
            rs = rpr.find(qn('w:rStyle'))
            if rs is not None:
                for st in self._cadeia(rs.get(qn('w:val'))):
                    x = st.find(qn('w:rPr'))
                    if x is not None:
                        cad.append(x)
        for st in self._cadeia(sid_par):
            x = st.find(qn('w:rPr'))
            if x is not None:
                cad.append(x)
        if self.rpr_padrao is not None:
            cad.append(self.rpr_padrao)
        return cad

    @staticmethod
    def _filho(cadeia, tag):
        for el in cadeia:
            c = el.find(qn(tag))
            if c is not None:
                return c
        return None

    @classmethod
    def _val(cls, cadeia, tag, attr='w:val'):
        c = cls._filho(cadeia, tag)
        return c.get(qn(attr)) if c is not None else None

    @classmethod
    def _lig(cls, cadeia, tag):
        c = cls._filho(cadeia, tag)
        if c is None:
            return False
        return c.get(qn('w:val')) not in ('0', 'false', 'off', 'none')

    @staticmethod
    def _attr_cadeia(cadeia, tag, attr):
        for el in cadeia:
            c = el.find(qn(tag))
            if c is not None and c.get(qn(attr)) is not None:
                return c.get(qn(attr))
        return None

    # ----- numeração -------------------------------------------------
    def _carregar_numeracao(self):
        self.num_abs, self.abs_niveis = {}, {}
        try:
            raiz = self.doc.part.numbering_part.element
        except Exception:
            return
        for a in raiz.findall(qn('w:abstractNum')):
            aid = a.get(qn('w:abstractNumId'))
            niveis = {}
            for lvl in a.findall(qn('w:lvl')):
                fmt = lvl.find(qn('w:numFmt'))
                txt = lvl.find(qn('w:lvlText'))
                ini = lvl.find(qn('w:start'))
                niveis[lvl.get(qn('w:ilvl'))] = {
                    'fmt': fmt.get(qn('w:val')) if fmt is not None else 'decimal',
                    'txt': txt.get(qn('w:val')) if txt is not None else '%1.',
                    'ini': int(ini.get(qn('w:val'))) if ini is not None else 1,
                    'ppr': lvl.find(qn('w:pPr')),
                }
            self.abs_niveis[aid] = niveis
        for n in raiz.findall(qn('w:num')):
            ab = n.find(qn('w:abstractNumId'))
            if ab is not None:
                self.num_abs[n.get(qn('w:numId'))] = ab.get(qn('w:val'))

    def _nivel_lista(self, p):
        """Devolve (num_id, ilvl, dados_do_nivel) se o parágrafo é de uma lista."""
        cad, _ = self._cadeia_ppr(p)
        num = self._filho(cad, 'w:numPr')
        if num is None:
            return None
        nid = num.find(qn('w:numId'))
        il = num.find(qn('w:ilvl'))
        nid = nid.get(qn('w:val')) if nid is not None else None
        il = il.get(qn('w:val')) if il is not None else '0'
        if not nid or nid == '0':
            return None
        niveis = self.abs_niveis.get(self.num_abs.get(nid), {})
        dados = niveis.get(il)
        if dados is None:
            return None
        return nid, il, dados

    def _rotulo_lista(self, nid, il, dados):
        nivel = int(il)
        for chave in [k for k in self.contadores if k[0] == nid and k[1] > nivel]:
            del self.contadores[chave]
        n = self.contadores.get((nid, nivel), dados['ini'] - 1) + 1
        self.contadores[(nid, nivel)] = n
        if dados['fmt'] == 'bullet':
            return '•' if nivel == 0 else '-'
        if dados['fmt'] == 'none':
            return ''

        def troca(m):
            alvo = int(m.group(1)) - 1
            if alvo == nivel:
                return _formatar_numero(n, dados['fmt'])
            outro = self.contadores.get((nid, alvo), 1)
            fmt_outro = self.abs_niveis.get(self.num_abs.get(nid), {}).get(str(alvo), {}).get('fmt', 'decimal')
            return _formatar_numero(outro, fmt_outro)
        return re.sub(r'%(\d)', troca, dados['txt'])

    # ----- parágrafos ------------------------------------------------
    def _imagem(self, desenho, parte, largura_max, altura_max):
        rid, cx, cy = None, None, None
        for el in desenho.iter():
            nome = _local(el)
            if nome == 'blip' and rid is None:
                rid = el.get('{%s}embed' % NS_R)
            elif nome == 'imagedata' and rid is None:
                rid = el.get('{%s}id' % NS_R)
            elif nome == 'extent' and cx is None:
                try:
                    cx, cy = int(el.get('cx')) / 12700.0, int(el.get('cy')) / 12700.0
                except (TypeError, ValueError):
                    pass
        if not rid:
            return None
        blob = parte.related_parts[rid].blob
        img = Image(io.BytesIO(blob))
        w, h = (cx, cy) if cx and cy else (img.imageWidth * 0.75, img.imageHeight * 0.75)
        fator = min(1.0, largura_max / w, altura_max / h)
        img.drawWidth, img.drawHeight = w * fator, h * fator
        return img

    def _runs_do_paragrafo(self, p):
        """Runs que pertencem a este parágrafo (ignora caixas de texto e alternativas)."""
        for r in p.iter(qn('w:r')):
            dono = next(r.iterancestors(qn('w:p')), None)
            if dono is not p:
                continue
            if any(_local(a) == 'Fallback' for a in r.iterancestors()):
                continue
            yield r

    def paragrafo(self, p, largura, parte, dinamico=False, pode_quebrar=True):
        lista = self._nivel_lista(p)
        cad, sid = self._cadeia_ppr(p, lista[2]['ppr'] if lista else None)
        altura_max = self.altura_util - 4

        # propriedades do parágrafo
        jc = self._val(cad, 'w:jc')
        alinh = {'center': TA_CENTER, 'right': TA_RIGHT, 'end': TA_RIGHT,
                 'both': TA_JUSTIFY, 'distribute': TA_JUSTIFY}.get(jc, TA_LEFT)
        antes = float(self._attr_cadeia(cad, 'w:spacing', 'w:before') or 0) / 20
        depois = float(self._attr_cadeia(cad, 'w:spacing', 'w:after') or 0) / 20
        linha = self._attr_cadeia(cad, 'w:spacing', 'w:line')
        regra = self._attr_cadeia(cad, 'w:spacing', 'w:lineRule') or 'auto'
        esq = float(self._attr_cadeia(cad, 'w:ind', 'w:left') or self._attr_cadeia(cad, 'w:ind', 'w:start') or 0) / 20
        dir_ = float(self._attr_cadeia(cad, 'w:ind', 'w:right') or self._attr_cadeia(cad, 'w:ind', 'w:end') or 0) / 20
        primeira = float(self._attr_cadeia(cad, 'w:ind', 'w:firstLine') or 0) / 20
        pendente = float(self._attr_cadeia(cad, 'w:ind', 'w:hanging') or 0) / 20
        recuo_primeira = primeira - pendente

        # tamanho da marca de parágrafo (usado em parágrafos vazios)
        rpr_marca = p.find(qn('w:pPr') + '/' + qn('w:rPr'))
        cad_marca = ([rpr_marca] if rpr_marca is not None else []) + self._cadeia_rpr(None, sid)
        tam_marca = float(self._val(cad_marca, 'w:sz') or 22) / 2

        itens = []           # ('t', xml) | ('img', flowable) | ('pb',)
        texto = []           # pedaços de texto do parágrafo atual
        maior = [0.0]
        campos = []          # pilha de campos (PAGE, NUMPAGES...)
        quebra_antes = self._lig(cad, 'w:pageBreakBefore')

        def fechar_texto():
            if texto:
                itens.append(('t', ''.join(texto)))
                texto.clear()

        for r in self._runs_do_paragrafo(p):
            cr = self._cadeia_rpr(r, sid)
            tam = float(self._val(cr, 'w:sz') or 22) / 2
            negrito = self._lig(cr, 'w:b')
            italico = self._lig(cr, 'w:i')
            sublinhado = self._lig(cr, 'w:u')
            riscado = self._lig(cr, 'w:strike')
            caps = self._lig(cr, 'w:caps')
            oculto = self._lig(cr, 'w:vanish')
            cor = _hex(self._val(cr, 'w:color'))
            fonte = _fonte(self._attr_cadeia(cr, 'w:rFonts', 'w:ascii') or
                           self._attr_cadeia(cr, 'w:rFonts', 'w:hAnsi'))
            realce = CORES_DESTAQUE.get(self._val(cr, 'w:highlight') or '')
            if not realce:
                shd = self._filho(cr, 'w:shd')
                if shd is not None:
                    realce = _hex(shd.get(qn('w:fill')))
            posicao = self._val(cr, 'w:vertAlign')

            abre, fecha = '', ''
            attrs = 'face="%s" size="%.1f"' % (fonte, tam if posicao is None else tam * 0.7)
            if cor:
                attrs += ' color="%s"' % cor
            if realce:
                attrs += ' backcolor="%s"' % realce
            abre += '<font %s>' % attrs
            fecha = '</font>' + fecha
            for ligado, tag in ((negrito, 'b'), (italico, 'i'), (sublinhado, 'u'), (riscado, 'strike')):
                if ligado:
                    abre += '<%s>' % tag
                    fecha = '</%s>' % tag + fecha
            if posicao == 'superscript':
                abre, fecha = abre + '<super>', '</super>' + fecha
            elif posicao == 'subscript':
                abre, fecha = abre + '<sub>', '</sub>' + fecha

            for ch in r:
                nome = _local(ch)
                if nome == 'fldChar':
                    tipo = ch.get(qn('w:fldCharType'))
                    if tipo == 'begin':
                        campos.append({'instr': '', 'fase': 'instr', 'marcado': False})
                    elif tipo == 'separate' and campos:
                        campos[-1]['fase'] = 'res'
                    elif tipo == 'end' and campos:
                        campos.pop()
                    continue
                if nome == 'instrText':
                    if campos:
                        campos[-1]['instr'] += ch.text or ''
                    continue
                if oculto:
                    continue
                if nome == 't':
                    bruto = ch.text or ''
                    if campos and campos[-1]['fase'] == 'res':
                        instr = campos[-1]['instr'].strip().upper()
                        if dinamico and (instr.startswith('PAGE') or instr.startswith('NUMPAGES')):
                            if campos[-1]['marcado']:
                                continue
                            campos[-1]['marcado'] = True
                            if instr.startswith('NUMPAGES'):
                                self.usa_total = True
                                bruto = MARCA_TOTAL
                            else:
                                bruto = MARCA_PAGINA
                    bruto = _limpar(bruto.upper() if caps else bruto)
                    if bruto:
                        texto.append(abre + _esc(bruto) + fecha)
                        maior[0] = max(maior[0], tam)
                elif nome == 'tab':
                    texto.append(MARCA_TAB)
                    maior[0] = max(maior[0], tam)
                elif nome in ('br', 'cr'):
                    if ch.get(qn('w:type')) == 'page':
                        fechar_texto()
                        itens.append(('pb',))
                    else:
                        texto.append('<br/>')
                elif nome == 'noBreakHyphen':
                    texto.append('-')
                elif nome in ('drawing', 'pict'):
                    try:
                        img = self._imagem(ch, parte, largura, altura_max)
                    except Exception:
                        img = None
                    if img is not None:
                        fechar_texto()
                        itens.append(('img', img))
        fechar_texto()

        # fldSimple (número de página escrito de forma simples)
        if dinamico:
            for fs in p.iter(qn('w:fldSimple')):
                instr = (fs.get(qn('w:instr')) or '').strip().upper()
                if instr.startswith('PAGE'):
                    itens.append(('t', MARCA_PAGINA))
                elif instr.startswith('NUMPAGES'):
                    self.usa_total = True
                    itens.append(('t', MARCA_TOTAL))

        # lista: rótulo no início
        rotulo = ''
        if lista:
            rotulo = self._rotulo_lista(*lista)

        tamanho_texto = maior[0] or tam_marca
        if linha:
            v = float(linha)
            if regra == 'auto':
                entrelinha = tamanho_texto * 1.2 * v / 240
            elif regra == 'exact':
                entrelinha = v / 20
            else:
                entrelinha = max(v / 20, tamanho_texto * 1.2)
        else:
            entrelinha = tamanho_texto * 1.2

        def estilo(nome_extra=''):
            return ParagraphStyle(
                'p' + nome_extra, fontName='Helvetica', fontSize=tamanho_texto, leading=entrelinha,
                alignment=alinh, leftIndent=esq, rightIndent=dir_, firstLineIndent=recuo_primeira,
                spaceBefore=0, spaceAfter=0, splitLongWords=1, allowWidows=1, allowOrphans=0)

        def montar_texto(xml):
            if rotulo:
                xml = '%s&nbsp;&nbsp;%s' % (_esc(_limpar(rotulo)), xml)
            # tabulação à direita (ex.: rodapé "texto ...... Página 1")
            partes = xml.split(MARCA_TAB)
            tem_tab_dir = self._tab_direita(cad)
            if len(partes) == 2 and tem_tab_dir:
                est_e = estilo('e')
                est_d = ParagraphStyle('d', parent=est_e, alignment=TA_RIGHT, leftIndent=0, firstLineIndent=0)
                est_e.rightIndent = 0
                tab = Table([[Paragraph(partes[0] or '&nbsp;', est_e), Paragraph(partes[1] or '&nbsp;', est_d)]],
                            colWidths=[largura * 0.6, largura * 0.4])
                tab.setStyle(TableStyle([('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (-1, -1), 0),
                                         ('TOPPADDING', (0, 0), (-1, -1), 0), ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
                                         ('VALIGN', (0, 0), (-1, -1), 'TOP')]))
                return tab
            xml = xml.replace(MARCA_TAB, '&nbsp;' * 8)
            return Paragraph(xml or '&nbsp;', estilo())

        # bordas e fundo do parágrafo
        bordas = {}
        pbdr = self._filho(cad, 'w:pBdr')
        if pbdr is not None:
            for lado in ('top', 'bottom'):
                b = pbdr.find(qn('w:' + lado))
                if b is not None and b.get(qn('w:val')) not in ('nil', 'none', None):
                    bordas[lado] = (max(float(b.get(qn('w:sz')) or 4) / 8, 0.25),
                                    _hex(b.get(qn('w:color')), '#000000'),
                                    float(b.get(qn('w:space')) or 0))
        shd = self._filho(cad, 'w:shd')
        fundo = _hex(shd.get(qn('w:fill'))) if shd is not None else None

        saida = []
        if quebra_antes and pode_quebrar:
            saida.append(PageBreak())

        def _visivel(it):
            if it[0] != 't':
                return True
            return bool(re.sub(r'<[^>]+>', '', it[1].replace('<br/>', '')).replace(MARCA_TAB, '').replace('&nbsp;', '').strip())
        sem_conteudo = not rotulo and not any(_visivel(it) for it in itens)
        if sem_conteudo:
            saida.append(Spacer(1, max(antes + entrelinha + depois, 1)))
        else:
            primeiro_texto = True
            for i, item in enumerate(itens):
                if item[0] == 't':
                    xml = item[1]
                    visivel = re.sub(r'<[^>]+>', '', xml.replace('<br/>', '')).replace(MARCA_TAB, '').strip()
                    if not visivel and not rotulo and len(itens) > 1:
                        continue
                    bloco = montar_texto(xml)
                    if bordas or fundo:
                        bloco = self._caixa(bloco, largura, bordas, fundo)
                    if primeiro_texto:
                        saida.append(Spacer(1, antes)) if antes else None
                        primeiro_texto = False
                    saida.append(bloco)
                elif item[0] == 'img':
                    item[1].hAlign = {TA_CENTER: 'CENTER', TA_RIGHT: 'RIGHT'}.get(alinh, 'LEFT')
                    if primeiro_texto and antes:
                        saida.append(Spacer(1, antes))
                    primeiro_texto = False
                    saida.append(item[1])
                elif item[0] == 'pb' and pode_quebrar:
                    saida.append(PageBreak())
            if depois:
                saida.append(Spacer(1, depois))

        # texto dentro de caixas de texto (formas flutuantes)
        for cx in p.iter(qn('w:txbxContent')):
            if any(_local(a) == 'Fallback' for a in cx.iterancestors()):
                continue
            if any(_local(a) == 'txbxContent' for a in cx.iterancestors()):
                continue
            saida.extend(self.corpo(cx, largura, parte, dinamico, pode_quebrar=False))

        # quebra de seção (próxima página)
        ppr = p.find(qn('w:pPr'))
        if pode_quebrar and ppr is not None and ppr.find(qn('w:sectPr')) is not None:
            tipo = ppr.find(qn('w:sectPr') + '/' + qn('w:type'))
            if tipo is None or tipo.get(qn('w:val')) != 'continuous':
                saida.append(PageBreak())
        return saida

    @staticmethod
    def _tab_direita(cad):
        for el in cad:
            tabs = el.find(qn('w:tabs'))
            if tabs is not None:
                for t in tabs.findall(qn('w:tab')):
                    if t.get(qn('w:val')) in ('right', 'end', 'center'):
                        return True
        return False

    @staticmethod
    def _caixa(bloco, largura, bordas, fundo):
        t = Table([[bloco]], colWidths=[largura])
        cmds = [('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (-1, -1), 0),
                ('TOPPADDING', (0, 0), (-1, -1), bordas.get('top', (0, 0, 0))[2] if 'top' in bordas else 0),
                ('BOTTOMPADDING', (0, 0), (-1, -1), bordas.get('bottom', (0, 0, 0))[2] if 'bottom' in bordas else 0)]
        if fundo:
            cmds.append(('BACKGROUND', (0, 0), (-1, -1), fundo))
        if 'top' in bordas:
            cmds.append(('LINEABOVE', (0, 0), (-1, -1), bordas['top'][0], bordas['top'][1]))
        if 'bottom' in bordas:
            cmds.append(('LINEBELOW', (0, 0), (-1, -1), bordas['bottom'][0], bordas['bottom'][1]))
        t.setStyle(TableStyle(cmds))
        return t

    # ----- tabelas ---------------------------------------------------
    def _borda(self, el, lado):
        if el is None:
            return None
        b = el.find(qn('w:' + lado))
        if b is None:
            return None
        if b.get(qn('w:val')) in ('nil', 'none'):
            return False
        return (max(float(b.get(qn('w:sz')) or 4) / 8, 0.25), _hex(b.get(qn('w:color')), '#000000'))

    def tabela(self, tbl, largura, parte, dinamico=False):
        tblpr = tbl.find(qn('w:tblPr'))
        estilo_tab = None
        if tblpr is not None and tblpr.find(qn('w:tblStyle')) is not None:
            estilo_tab = tblpr.find(qn('w:tblStyle')).get(qn('w:val'))
        cad_estilo = []
        for st in self._cadeia(estilo_tab or self.estilo_tab_padrao):
            x = st.find(qn('w:tblPr'))
            if x is not None:
                cad_estilo.append(x)
        cad_tab = ([tblpr] if tblpr is not None else []) + cad_estilo
        bordas_tab = self._filho(cad_tab, 'w:tblBorders')
        margens_tab = self._filho(cad_tab, 'w:tblCellMar')

        grade = [float(g.get(qn('w:w'))) / 20 for g in tbl.findall(qn('w:tblGrid') + '/' + qn('w:gridCol'))]
        linhas = tbl.findall(qn('w:tr'))
        if not grade and linhas:
            for tc in linhas[0].findall(qn('w:tc')):
                w = tc.find(qn('w:tcPr') + '/' + qn('w:tcW'))
                grade.append(float(w.get(qn('w:w'))) / 20 if w is not None else 100.0)
        if not grade:
            return []
        alvo = sum(grade)
        tw = tblpr.find(qn('w:tblW')) if tblpr is not None else None
        if tw is not None:
            tipo, v = tw.get(qn('w:type')), float(tw.get(qn('w:w')) or 0)
            if tipo == 'pct' and v:
                alvo = largura * (v / 5000.0 if v > 100 else v / 100.0)
            elif tipo == 'dxa' and v:
                alvo = v / 20
        alvo = min(alvo, largura)
        fator = alvo / sum(grade) if sum(grade) else 1
        grade = [g * fator for g in grade]
        n = len(grade)

        # posição de cada célula na grade
        celulas, abertas = [], {}
        for ri, tr in enumerate(linhas):
            trpr = tr.find(qn('w:trPr'))
            col = 0
            if trpr is not None and trpr.find(qn('w:gridBefore')) is not None:
                col = int(trpr.find(qn('w:gridBefore')).get(qn('w:val')) or 0)
            for tc in tr.findall(qn('w:tc')):
                tcpr = tc.find(qn('w:tcPr'))
                span = 1
                vm = None
                if tcpr is not None:
                    gs = tcpr.find(qn('w:gridSpan'))
                    if gs is not None:
                        span = int(gs.get(qn('w:val')) or 1)
                    v = tcpr.find(qn('w:vMerge'))
                    if v is not None:
                        vm = v.get(qn('w:val')) or 'continue'
                span = max(1, min(span, n - col)) if col < n else 1
                if col >= n:
                    break
                if vm == 'continue' and col in abertas:
                    abertas[col]['linhas'] += 1
                else:
                    c = {'tc': tc, 'r': ri, 'c': col, 'span': span, 'linhas': 1, 'tcpr': tcpr}
                    celulas.append(c)
                    if vm == 'restart':
                        abertas[col] = c
                    else:
                        abertas.pop(col, None)
                col += span

        dados = [[''] * n for _ in linhas]
        cmds = [('VALIGN', (0, 0), (-1, -1), 'TOP')]
        altura_linhas = [None] * len(linhas)
        medidas = {}

        for c in celulas:
            r0, c0, span = c['r'], c['c'], c['span']
            r1, c1 = r0 + c['linhas'] - 1, c0 + span - 1
            tcpr = c['tcpr']
            # margens da célula
            mt = mb = 0.0
            ml = mr = 5.4
            fontes_marg = [tcpr.find(qn('w:tcMar')) if tcpr is not None else None, margens_tab]
            for fm in fontes_marg:
                if fm is not None:
                    for lado, ref in (('top', 'mt'), ('bottom', 'mb'), ('left', 'ml'), ('start', 'ml'),
                                      ('right', 'mr'), ('end', 'mr')):
                        e = fm.find(qn('w:' + lado))
                        if e is not None and e.get(qn('w:w')) is not None:
                            val = float(e.get(qn('w:w'))) / 20
                            if ref == 'mt': mt = val
                            elif ref == 'mb': mb = val
                            elif ref == 'ml': ml = val
                            else: mr = val
                    break
            cmds += [('LEFTPADDING', (c0, r0), (c1, r1), ml), ('RIGHTPADDING', (c0, r0), (c1, r1), mr),
                     ('TOPPADDING', (c0, r0), (c1, r1), mt), ('BOTTOMPADDING', (c0, r0), (c1, r1), mb)]
            larg_cel = max(sum(grade[c0:c1 + 1]) - ml - mr, 10)
            conteudo = self.corpo(c['tc'], larg_cel, parte, dinamico, pode_quebrar=False) or [Spacer(1, 1)]
            dados[r0][c0] = conteudo
            medidas[(r0, c0)] = (conteudo, larg_cel, mt + mb)
            if (c1 > c0) or (r1 > r0):
                cmds.append(('SPAN', (c0, r0), (c1, r1)))
            if tcpr is not None:
                va = tcpr.find(qn('w:vAlign'))
                if va is not None:
                    cmds.append(('VALIGN', (c0, r0), (c1, r1),
                                 {'center': 'MIDDLE', 'bottom': 'BOTTOM'}.get(va.get(qn('w:val')), 'TOP')))
                shd = tcpr.find(qn('w:shd'))
                if shd is not None and _hex(shd.get(qn('w:fill'))):
                    cmds.append(('BACKGROUND', (c0, r0), (c1, r1), _hex(shd.get(qn('w:fill')))))
            # bordas
            bc = tcpr.find(qn('w:tcBorders')) if tcpr is not None else None
            lados = {
                'top': ('top', 'top' if r0 == 0 else 'insideH', 'LINEABOVE', (c0, r0), (c1, r0)),
                'bottom': ('bottom', 'bottom' if r1 == len(linhas) - 1 else 'insideH', 'LINEBELOW', (c0, r1), (c1, r1)),
                'left': ('left', 'left' if c0 == 0 else 'insideV', 'LINEBEFORE', (c0, r0), (c0, r1)),
                'right': ('right', 'right' if c1 == n - 1 else 'insideV', 'LINEAFTER', (c1, r0), (c1, r1)),
            }
            for lado, (nome, nome_tab, cmd, a, b) in lados.items():
                borda = self._borda(bc, nome)
                if borda is None and nome == 'left':
                    borda = self._borda(bc, 'start')
                if borda is None and nome == 'right':
                    borda = self._borda(bc, 'end')
                if borda is None:
                    borda = self._borda(bordas_tab, nome_tab)
                    if borda is None and nome_tab == 'left':
                        borda = self._borda(bordas_tab, 'start')
                    if borda is None and nome_tab == 'right':
                        borda = self._borda(bordas_tab, 'end')
                if borda:
                    cmds.append((cmd, a, b, borda[0], borda[1]))

        # altura mínima das linhas
        for ri, tr in enumerate(linhas):
            trpr = tr.find(qn('w:trPr'))
            alt = trpr.find(qn('w:trHeight')) if trpr is not None else None
            if alt is None or not alt.get(qn('w:val')):
                continue
            minima = float(alt.get(qn('w:val'))) / 20
            maior = 0.0
            for (r0, c0), (cont, lc, pads) in medidas.items():
                if r0 != ri:
                    continue
                h = pads
                for f in cont:
                    try:
                        h += f.wrap(lc, 10000)[1] + f.getSpaceBefore() + f.getSpaceAfter()
                    except Exception:
                        pass
                maior = max(maior, h)
            altura_linhas[ri] = max(minima, maior)

        repetir = 0
        for tr in linhas:
            trpr = tr.find(qn('w:trPr'))
            if trpr is not None and trpr.find(qn('w:tblHeader')) is not None:
                repetir += 1
            else:
                break

        t = Table(dados, colWidths=grade, rowHeights=altura_linhas, repeatRows=repetir)
        t.setStyle(TableStyle(cmds))
        jc = tblpr.find(qn('w:jc')) if tblpr is not None else None
        t.hAlign = {'center': 'CENTER', 'right': 'RIGHT', 'end': 'RIGHT'}.get(jc.get(qn('w:val')) if jc is not None else None, 'LEFT')
        return [t]

    # ----- corpo -----------------------------------------------------
    def corpo(self, contenedor, largura, parte, dinamico=False, pode_quebrar=True):
        saida = []
        for el in contenedor:
            nome = _local(el)
            try:
                if nome == 'p':
                    saida.extend(self.paragrafo(el, largura, parte, dinamico, pode_quebrar))
                elif nome == 'tbl':
                    saida.extend(self.tabela(el, largura, parte, dinamico))
                elif nome == 'sdt':
                    conteudo = el.find(qn('w:sdtContent'))
                    if conteudo is not None:
                        saida.extend(self.corpo(conteudo, largura, parte, dinamico, pode_quebrar))
            except Exception:
                # um elemento com problema não pode apagar o documento inteiro
                continue
        return saida


def _fluxos_hf(cv, secao, tipo, largura, pagina, total):
    """Flowables do cabeçalho ('header') ou rodapé ('footer') da página."""
    try:
        if pagina == 1 and secao._sectPr.find(qn('w:titlePg')) is not None:
            obj = secao.first_page_header if tipo == 'header' else secao.first_page_footer
        else:
            obj = secao.header if tipo == 'header' else secao.footer
        if obj.is_linked_to_previous:
            return []
        fluxos = cv.corpo(obj._element, largura, obj.part, dinamico=True, pode_quebrar=False)
    except Exception:
        return []
    for f in fluxos:
        _substituir(f, pagina, total)
    return fluxos


def _substituir(f, pagina, total):
    if isinstance(f, Table):
        for linha in f._cellvalues:
            for cel in linha:
                for sub in (cel if isinstance(cel, list) else [cel]):
                    _substituir(sub, pagina, total)
    elif isinstance(f, Paragraph):
        txt = getattr(f, 'text', None)
        if txt is not None and (MARCA_PAGINA in f.text or MARCA_TOTAL in f.text):
            f.__init__(f.text.replace(MARCA_PAGINA, str(pagina)).replace(MARCA_TOTAL, str(total)), f.style)


def docx_para_pdf(dados):
    """Converte os bytes de um .docx nos bytes de um PDF."""
    doc = Document(io.BytesIO(dados))
    secao = doc.sections[0]
    pw = secao.page_width.pt if secao.page_width else 595.3
    ph = secao.page_height.pt if secao.page_height else 841.9
    ml = secao.left_margin.pt if secao.left_margin is not None else 72
    mr = secao.right_margin.pt if secao.right_margin is not None else 72
    mt = secao.top_margin.pt if secao.top_margin is not None else 72
    mb = secao.bottom_margin.pt if secao.bottom_margin is not None else 72
    dist_cab = secao.header_distance.pt if secao.header_distance is not None else 36
    dist_rod = secao.footer_distance.pt if secao.footer_distance is not None else 36
    largura = max(pw - ml - mr, 100)

    def altura_total(fluxos):
        h = 0
        for f in fluxos:
            try:
                h += f.wrap(largura, 10000)[1] + f.getSpaceBefore() + f.getSpaceAfter()
            except Exception:
                pass
        return h

    def gerar(total):
        cv = _Conversor(doc)
        cv.altura_util = ph - mt - mb
        h_cab = max(altura_total(_fluxos_hf(cv, secao, 'header', largura, p, total)) for p in (1, 2))
        h_rod = max(altura_total(_fluxos_hf(cv, secao, 'footer', largura, p, total)) for p in (1, 2))
        topo = max(mt, dist_cab + h_cab + 2) if h_cab else mt
        base = max(mb, dist_rod + h_rod + 2) if h_rod else mb
        cv.altura_util = ph - topo - base
        historia = cv.corpo(doc.element.body, largura, doc.part)
        if not historia:
            historia = [Spacer(1, 1)]

        def desenhar(canvas, d):
            pag = canvas.getPageNumber()
            y = ph - dist_cab
            for f in _fluxos_hf(cv, secao, 'header', largura, pag, total):
                w, h = f.wrap(largura, 10000)
                y -= f.getSpaceBefore()
                f.drawOn(canvas, ml, y - h)
                y -= h + f.getSpaceAfter()
            fl = _fluxos_hf(cv, secao, 'footer', largura, pag, total)
            y = dist_rod + altura_total(fl)
            for f in fl:
                w, h = f.wrap(largura, 10000)
                y -= f.getSpaceBefore()
                f.drawOn(canvas, ml, y - h)
                y -= h + f.getSpaceAfter()

        buf = io.BytesIO()
        modelo = BaseDocTemplate(buf, pagesize=(pw, ph), leftMargin=ml, rightMargin=mr,
                                 topMargin=topo, bottomMargin=base, title='', author='')
        quadro = Frame(ml, base, largura, ph - topo - base, leftPadding=0, rightPadding=0,
                       topPadding=0, bottomPadding=0, id='corpo')
        modelo.addPageTemplates([PageTemplate(id='pagina', frames=[quadro], onPage=desenhar)])
        modelo.build(historia)
        return buf.getvalue(), cv.usa_total, modelo.page

    pdf, usa_total, paginas = gerar(0)
    if usa_total:
        pdf, _, _ = gerar(paginas)
    return pdf
