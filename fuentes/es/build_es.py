#!/usr/bin/env python3
# Monta la MegaROM en castellano de J.B. Harold - Kiss of Murder (Riverhill Soft 1988).
# araubi con Claude, 8-11-2026. MIT. Basado en el montador de Manhattan Requiem.
# uso: build_es.py K.dsk traduccion.txt banco0.bin pagina3.sym salida.rom
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fuente_es import CODIGO, SALTO, codifica

DSK, TRAD, B0, SYM, OUT = sys.argv[1:6]
d = bytearray(open(DSK, 'rb').read())
assert len(d) == 737280
CODE = 0x1F00                       # RAM 0000h = disco 1F00h (sector 16 -> RAM 0100h)
def ram(a): return CODE + a

sym = {}
for l in open(SYM):
    m = re.match(r'(\w+)\s+EQU\s+0?([0-9A-F]+)H', l)
    if m: sym[m.group(1)] = int(m.group(2), 16)
TBANK = sym['TBANK']

trad = {}
if os.path.exists(TRAD):
    for l in open(TRAD, encoding='utf-8'):
        l = l.rstrip('\n')
        if not l or l.startswith('#'): continue
        off, _, txt = l.partition('|')
        trad[int(off, 16)] = txt

def trozos(a, fin):
    r = []; i = a
    while True:
        j = d.find(b'\xff', i)
        if j < 0 or j >= fin: break
        r.append((i, bytes(d[i:j]))); i = j + 1
    return r, i

CONTROL = (b'', b'\x01', b'\x02', b'\x03')
ids = {}; tipo = {}; comilla = {}
_sig = [1]
def numero(off, t, raw):
    if off not in ids:
        n = _sig[0]
        while (n & 0xFF) in (0xFF, 0) or (n >> 8) == 0xFF: n += 1
        ids[off] = n; _sig[0] = n + 1; tipo[off] = t; comilla[off] = raw[:1] == b'\xfd'
    return ids[off]

def avisos(lista, t):
    out = bytearray()
    for off, raw in lista:
        if raw in CONTROL: out += raw
        else:
            n = numero(off, t, raw); out += bytes([0xF1, n & 0xFF, n >> 8])
        out += b'\xff'
    return out

# --- mensajes: comunes (RAM 6E00h) y bancos 1-6 (RAM 771Ah); tabla en RAM 11EAh
B = []
for k in range(7):
    a = ram(0x11EA + 6 * k); sec = (d[a] | d[a + 1] << 8) - 1; off = d[a + 4] | d[a + 5] << 8
    B.append(sec * 512 + off)
VENT = [('comun', B[0], B[1])] + [(f'banco{k}', B[k], B[k + 1] if k < 6 else 0x1ED90) for k in range(1, 7)]
for nom, a, fin in VENT:
    lista, fin2 = trozos(a, fin)
    av = avisos(lista, 'dialogo')
    hueco = fin2 - a - len(av); assert hueco >= 0, nom
    if nom == 'comun':
        # los mensajes de los bancos se cuentan a continuación de los comunes: el
        # hueco no puede llevar FFh. Va dentro del primer aviso (F1H lo salta).
        p = av.index(0xF1) + 3
        av = av[:p] + b'\x00' * hueco + av[p:]; hueco = 0
    d[a:fin2] = av + b'\xff' * hueco

# --- menús y nombres del programa: se buscan contando FFh desde 2D41h y 2E8Dh
for nom, a, fin, t in (('menus', ram(0x2D41), ram(0x2E8D), 'menu'), ('nombres', ram(0x2E8D), ram(0x3477), 'nombre')):
    lista, fin2 = trozos(a, fin)
    av = avisos(lista, t)
    assert len(av) <= fin - a, nom
    d[a:fin] = av + b'\xff' * (fin - a - len(av))

# --- cadenas en direcciones fijas: cada aviso en su sitio
FIJAS = [(0x6BCC, 'menu'), (0x6BD9, 'menu'), (0x6BDF, 'menu'), (0x6BEF, 'menu'),   # elegir mando
         (0x8564, 'menu')]                                                          # título de «Descansar» (sector 64)
for off, t in FIJAS:
    j = d.find(b'\xff', off); raw = bytes(d[off:j])
    av = avisos([(off, raw)], t); assert len(av) <= len(raw) + 1, hex(off)
    d[off:off + len(av)] = av
# «Análisis del caso» (sector 64): 5 cadenas seguidas desde 86E4h (RAM 66E4h); el
# código las busca contando FFh (1EFAh), así que van juntas y el resto se rellena.
lista, fin2 = trozos(0x86E4, 0x8701)
assert len(lista) == 5 and fin2 == 0x8701
av = avisos(lista, 'menu'); d[0x86E4:0x8701] = av + b'\xff' * (0x8701 - 0x86E4 - len(av))
# porcentajes: «点» detrás de la cifra (86FDh+) pasa a «%»; y «ERROR！！» con letras latinas
assert d[0x8707] == 0xCC; d[0x8707] = CODIGO['%']
assert bytes(d[0x8536:0x853D]) == bytes.fromhex('1421211e217878')
d[0x8536:0x853D] = bytes(CODIGO[c] for c in 'ERROR!!')
# «W.PAGE：1» de las listas de varias páginas: el «：» (29h) es la «Z» en la fuente latina
assert bytes(d[0x73CF:0x73D7]) == bytes.fromhex('26831f1016142901'); d[0x73D5] = CODIGO[':']
# títulos de los cuadros «Análisis del caso» y «Señalar culpable»: el código pone «・»
# (28h) a cada lado; en la fuente latina 28h es la «Y», así que pasa a «·»
for a in (0x81F6, 0x8209, 0x85CD, 0x85E0):
    assert bytes(d[a:a + 2]) == b'\x3e\x28'; d[a + 1] = CODIGO['·']

# --- textos
ANCHO = {'dialogo': 40, 'menu': 20, 'nombre': 18}
LINEAS = {'dialogo': 5, 'menu': 1, 'nombre': 1}
problemas = []
def parte(txt, ancho):
    lineas = []
    for trozo in txt.split('|'):
        act = ''
        for p in trozo.split(' '):
            if not act: act = p
            elif len(act) + 1 + len(p) <= ancho: act += ' ' + p
            else: lineas.append(act); act = p
        lineas.append(act)
    return lineas

def codifica_texto(off):
    t = tipo[off]; txt = trad.get(off)
    if txt is not None and comilla[off] and not txt.startswith(('«', '“', '¿«')):
        txt = '«' + txt + '»'
    if txt is None:
        txt = ('Frase %05X sin traducir.' if t == 'dialogo' else '%05X') % off
        problemas.append(('falta', off))
    lineas = parte(txt, ANCHO[t])
    if len(lineas) > LINEAS[t] or any(len(x) > ANCHO[t] for x in lineas):
        problemas.append(('larga', off, len(lineas), txt))
    out = bytearray()
    for k, li in enumerate(lineas):
        if k: out.append(SALTO)
        for ch in li:
            if ch not in CODIGO: problemas.append(('letra', off, ch)); ch = '?'
            out.append(CODIGO[ch])
    return bytes(out) + b'\xff'

PRIMER_BANCO_TEXTO = 52
texto = bytearray(); tabla = bytearray(b'\xff' * 0x4000)
for off, n in sorted(ids.items(), key=lambda x: x[1]):
    pos = len(texto)
    banco = PRIMER_BANCO_TEXTO + pos // 0x4000; dire = 0x4000 + pos % 0x4000
    tabla[n * 3:n * 3 + 3] = bytes([banco, dire & 0xFF, dire >> 8])
    texto += codifica_texto(off)
assert max(ids.values()) * 3 + 3 <= 0x4000
assert PRIMER_BANCO_TEXTO * 0x4000 + len(texto) <= 0x100000, 'no cabe el texto'

# --- parches del programa: F1h-F7h pasan al lector de frases (F8h-FCh siguen siendo kanji)
def parcha(addr, viejo, nuevo):
    a = ram(addr)
    assert bytes(d[a:a + len(viejo)]) == bytes(viejo), (hex(addr), d[a:a + len(viejo)].hex())
    d[a:a + len(nuevo)] = bytes(nuevo)
parcha(0x1E72, [0xFE, 0xF8], [0xFE, 0xF1])
f1 = sym['F1H']
parcha(0x1EBE, [0xD6, 0xF7, 0x47, 0x11, 0x50, 0xE9, 0x23], [0xC3, f1 & 0xFF, f1 >> 8, 0, 0, 0, 0])

# listas 4 píxeles más anchas (caben 18 letras) y resalte de 18 letras, como en
# Manhattan Requiem v3 (el código de listas es el mismo, desplazado). El recuadro se
# compone en la página 1 del VDP: dos columnas de 146 px (ahora 150) con sus barras y
# el arte del marco en y=78h. El punteado de los lados (antes en x=12Ah) pasa a
# x=C0h, y=56h-75h, y lo copia en trozos la rutina LADO (E000h, rom/km_lado.asm; D000h lo pisa el búfer de dibujos).
# El marco de 1D75h (cuadros de «Descansar») copia el mismo arte en dos trozos: como
# las esquinas derechas se han movido 4 px, se ensancha 8 px para que salgan enteras.
for a, v, n in ((0x14A2, [0x2E, 0x99], [0x2E, 0x9D]), (0x1559, [0x2E, 0x99], [0x2E, 0x9D]),
                (0x14C7, [0x21, 0x98, 0x03], [0x21, 0x9C, 0x03]), (0x14D1, [0x21, 0x98, 0x04], [0x21, 0x9C, 0x04]),
                (0x14F3, [0x21, 0x98, 0x02], [0x21, 0x9C, 0x02]),
                (0x1586, [0x2E, 0x92], [0x2E, 0x96]),
                (0x1571, [0x11, 0x49, 0x00], [0x11, 0x4B, 0x00]), (0x1BB9, [0x11, 0x49, 0x00], [0x11, 0x4B, 0x00]),
                (0x1BED, [0x11, 0x49, 0x00], [0x11, 0x4B, 0x00]),
                (0x1674, [0x21, 0x11, 0x0C], [0x21, 0x12, 0x0C]),          # resalte: 18 letras
                (0x1647, [0xC6, 0x4B], [0xC6, 0x4D]), (0x5120, [0xC6, 0x4B], [0xC6, 0x4D]),
                (0x1D29, [0x21, 0x4C, 0x01], [0x21, 0x4E, 0x01]),          # 4.ª página de la lista
                (0x2020, [0x2E, 0x92], [0x2E, 0x96]),                      # (93h sale de inc l)
                (0x2039, [0x2E, 0x49], [0x2E, 0x4B]), (0x2046, [0x2E, 0x4A], [0x2E, 0x4C]),
                (0x204F, [0x11, 0xFF, 0x96], [0x11, 0xFF, 0x9A]),          # ancho del arte del marco
                (0x20DE, [0x21, 0xA0, 0x79], [0x21, 0xA2, 0x79]),          # esquinas derechas
                (0x21E4, [0x21, 0x95, 0x00, 0x06, 0x2B], [0x21, 0x60, 0x56, 0x06, 0x10]),  # punteado
                (0x14D6, [0xE5, 0xD5, 0x11], [0xC3, 0x00, 0xE0]),          # lados punteados: LADO
                (0x151D, [0x11, 0x49, 0x00], [0x11, 0x4B, 0x00]), (0x1530, [0x11, 0x49, 0x00], [0x11, 0x4B, 0x00]),
                (0x1543, [0x21, 0x95, 0x03], [0x21, 0x99, 0x03]), (0x154E, [0x21, 0x95, 0x04], [0x21, 0x99, 0x04]),
                (0x1D8F, [0x11, 0x90, 0x00], [0x11, 0x94, 0x00]),          # marco de 1D75h
                (0x1474, [0xCB, 0x15, 0x2C, 0x2C], [0xCD, 0x31, 0xE0, 0x00]),  # fondo al cambiar de ventana: NX=2L+6 (rutina ANCHO, E031h)
                (0x15D7, [0x2E, 0x20], [0x2E, 0x28])):     # relleno negro 15C1h: NX 120h -> 128h
    parcha(a, v, n)

# --- fuente latina sobre la fuente 1 (disco 1F000h, sector 248)
F1 = 0x1F000
for ch, c in CODIGO.items():
    d[F1 + c * 22:F1 + c * 22 + 22] = codifica(ch)

rom = bytearray(b'\xff' * 0x100000)
b0 = open(B0, 'rb').read(); assert len(b0) <= 0x4000
rom[0:len(b0)] = b0
rom[0x4000:0x4000 + len(d)] = d
rom[TBANK * 0x4000:(TBANK + 1) * 0x4000] = tabla
rom[PRIMER_BANCO_TEXTO * 0x4000:PRIMER_BANCO_TEXTO * 0x4000 + len(texto)] = texto
open(OUT, 'wb').write(rom)
with open(os.path.splitext(OUT)[0] + '_ids.tsv', 'w', encoding='utf-8') as fi:
    for off, n in sorted(ids.items(), key=lambda x: x[1]):
        fi.write(f'{n}\t{off:05X}\t{tipo[off]}\t{trad.get(off, "")}\n')
falta = sum(1 for p in problemas if p[0] == 'falta')
print(f'{len(ids)} frases, texto {len(texto)} bytes ({len(texto)/16384:.1f} bancos), sin traducir {falta}')
for p in problemas:
    if p[0] != 'falta': print(p)
