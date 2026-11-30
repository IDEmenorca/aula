# -*- coding: utf-8 -*-
"""Difumina dades no públiques d'una captura (expedients del visor restringit).

Abans de difuminar, desa la imatge tal com està a
_origen/captures-sense-difuminar/, amb el mateix nom. Aquella carpeta no es
puja mai al repositori (és pública). Vegeu DIFUMINAT.md.

Tres maneres de dir què es difumina, que es poden combinar:

    # Requadres concrets (x0,y0,x1,y1)
    python tools/difumina.py img.png --caixa 350,160,445,175 --caixa 318,248,432,348

    # Etiquetes del mapa (text negre amb halo blanc) dins una zona,
    # deixant fora les finestres que hi ha al damunt
    python tools/difumina.py img.png --etiquetes 0,100,1025,695 --exclou 62,135,670,636

    # Tot el que canvia respecte d'una captura neta de la mateixa vista
    # (el mapa queda nítid i només es difuminen els punts i els números)
    python tools/difumina.py img.png --neta img-neta.png --zona 0,100,1025,688

--radi canvia la força del difuminat automàtic (per defecte, 2) i --radi-caixes
la dels requadres (per defecte, 5).
"""

import argparse
import os
import shutil

from PIL import Image, ImageChops, ImageFilter

ORIGINALS = os.path.join(os.path.dirname(__file__), '..', '_origen',
                         'captures-sense-difuminar')


def caixa(text):
    return tuple(int(v) for v in text.split(','))


def mascara_etiquetes(im, zona, exclou):
    r, g, b = im.split()
    clar = ImageChops.lighter(ImageChops.lighter(r, g), b)
    fosc = ImageChops.darker(ImageChops.darker(r, g), b)
    negre = clar.point(lambda v: 255 if v < 100 else 0).filter(ImageFilter.MaxFilter(3))
    blanc = fosc.point(lambda v: 255 if v > 200 else 0).filter(ImageFilter.MaxFilter(3))
    text = ImageChops.multiply(negre, blanc)
    # Només on el text és dens (una etiqueta), no les vores soltes de l'ortofoto
    text = text.filter(ImageFilter.BoxBlur(5)).point(lambda v: 255 if v > 50 else 0)
    text = text.filter(ImageFilter.MaxFilter(15))
    m = Image.new('L', im.size, 0)
    m.paste(text.crop(zona), zona[:2])
    for e in exclou:
        m.paste(0, e)
    return m


def mascara_neta(im, neta, zona):
    dif = ImageChops.difference(im, neta).convert('L')
    dif = dif.point(lambda v: 255 if v > 30 else 0).filter(ImageFilter.MaxFilter(9))
    m = Image.new('L', im.size, 0)
    m.paste(dif.crop(zona), zona[:2])
    return m


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('imatge')
    p.add_argument('--caixa', type=caixa, action='append', default=[])
    p.add_argument('--etiquetes', type=caixa)
    p.add_argument('--exclou', type=caixa, action='append', default=[])
    p.add_argument('--neta')
    p.add_argument('--zona', type=caixa)
    p.add_argument('--copia-neta', type=caixa, action='append', default=[],
                   help='zona que es copia tal qual de la captura neta')
    p.add_argument('--radi', type=float, default=2)
    p.add_argument('--radi-caixes', type=float, default=5)
    a = p.parse_args()

    os.makedirs(ORIGINALS, exist_ok=True)
    desada = os.path.join(ORIGINALS, os.path.basename(a.imatge))
    if not os.path.exists(desada):
        shutil.copy2(a.imatge, desada)

    im = Image.open(a.imatge).convert('RGB')
    m = Image.new('L', im.size, 0)
    if a.neta:
        neta = Image.open(a.neta).convert('RGB')
        zona = a.zona or (0, 0) + im.size
        m = ImageChops.lighter(m, mascara_neta(im, neta, zona))
        fons = im.copy()
        fons.paste(neta.crop(zona), zona[:2])
    else:
        fons = im
    if a.etiquetes:
        m = ImageChops.lighter(m, mascara_etiquetes(im, a.etiquetes, a.exclou))
    m = m.filter(ImageFilter.GaussianBlur(2))
    sortida = Image.composite(im.filter(ImageFilter.GaussianBlur(a.radi)), fons, m)
    # Els requadres solen ser text petit: cal un difuminat més fort
    fort = im.filter(ImageFilter.GaussianBlur(a.radi_caixes))
    for c in a.caixa:
        sortida.paste(fort.crop(c), c[:2])
    for c in a.copia_neta:
        sortida.paste(neta.crop(c), c[:2])
    sortida.save(a.imatge)
    print(f'{a.imatge}: difuminada; original a {os.path.normpath(desada)}')


if __name__ == '__main__':
    main()
