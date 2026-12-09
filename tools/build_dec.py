#!/usr/bin/env python3
"""Prosinac 2026 — objave."""
import sys, math, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from render2 import *
import build_avus as BA
OUT = pathlib.Path(__file__).parent.parent / "media"

def tagpill(d, tag):
    ft = font("Bold", 28); tw = d.textlength(tag, font=ft)
    d.rounded_rectangle((W - 60 - tw - 44, 62, W - 60, 118), 28, fill=YEL)
    d.text((W - 60 - tw - 22, 72), tag, font=ft, fill=BLACK)

def product_card(out, bg, head, points, img, price, unit, label="OD", tag=None, bgopts=None):
    img_ = background(bg, **(bgopts or dict(darken_top=0.9, darken_bottom=0.9, bright=0.55, blur=3)))
    d = ImageDraw.Draw(img_); logo(img_)
    if tag: tagpill(d, tag)
    y = headline(d, HEAD_Y, head, size=80)
    S = 560
    ph = Image.open(SRC / img).convert("RGB")
    ph.thumbnail((S, S), Image.LANCZOS)
    sq = Image.new("RGB", (S, S), (255, 255, 255)); sq.paste(ph, ((S - ph.width) // 2, (S - ph.height) // 2))
    x0, y0 = W - 60 - S, max(y + 20, 420)
    fr = Image.new("RGBA", (S + 12, S + 12), YEL + (255,)); fm = Image.new("L", (S + 12, S + 12), 0)
    ImageDraw.Draw(fm).rounded_rectangle((0, 0, S + 12, S + 12), 40, fill=255); img_.paste(fr, (x0 - 6, y0 - 6), fm)
    m = Image.new("L", (S, S), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, S, S), 36, fill=255); img_.paste(sq, (x0, y0), m)
    d = ImageDraw.Draw(img_)
    checklist(d, y + 30, points, size=32, maxw=300)
    price_badge(img_, 250, 1080, price, unit, label, r=135)
    footer(img_)
    save(img_, OUT / out)

def ladder_card(out, bg, head, rows, tag, note, bgopts=None):
    img_ = background(bg, **(bgopts or dict(darken_top=0.85, darken_bottom=0.95, bright=0.8)))
    d = ImageDraw.Draw(img_); logo(img_); tagpill(d, tag)
    headline(d, HEAD_Y, head, size=74)
    n = len(rows); per = math.ceil(n / 2) if n > 3 else n; cols = 2 if n > 3 else 1
    top = 1215 - 20 - per * 78
    pan = Image.new("RGBA", img_.size, (0, 0, 0, 0))
    ImageDraw.Draw(pan).rounded_rectangle((40, top - 24, W - 40, top + per * 78 + 4), 28, fill=(20, 20, 22, 225), outline=YEL + (255,), width=3)
    img_.alpha_composite(pan); d = ImageDraw.Draw(img_)
    fi = font("Bold", 40 if cols == 2 else 46); fo = font("Medium", 34)
    for i, (lab, p) in enumerate(rows):
        c, r = divmod(i, per)
        x0 = 80 + c * 500; y0 = top + r * 78
        d.text((x0, y0), lab, font=fi, fill=YEL)
        lw = 250 if cols == 2 else 330
        d.text((x0 + lw, y0 + 8), f"od {math.ceil(p)} €", font=fo, fill=WHITE)
    footer(img_, note=note)
    save(img_, OUT / out)

def greeting(out, bg, lines, sub):
    img_ = background(bg, darken_top=0.8, darken_bottom=0.9, bright=0.55)
    d = ImageDraw.Draw(img_); logo(img_)
    y = 520
    fb = font("Bold", 110)
    for t, col in lines:
        tw = d.textlength(t, font=fb); d.text(((W - tw) / 2, y), t, font=fb, fill=col); y += 125
    fs = font("Medium", 38); tw = d.textlength(sub, font=fs); d.text(((W - tw) / 2, y + 30), sub, font=fs, fill=WHITE)
    footer(img_, cta="MOLYDON.HR", note="GUME · FELGE · KROVNI NOSAČI · AUTO DIJELOVI")
    save(img_, OUT / out)

if __name__ == "__main__":
    product_card("d01-krovni-golf.jpg", "roof-forest", [("KROVNI NOSAČI", WHITE), ("ZA GOLF I OCTAVIU", YEL)],
                 ["Tipski nosači za točno tvoj model", "Aluminij", "Montaža bez bušenja", "I za brojne druge modele"],
                 "dec-golf.jpg", "104 €", "komplet", tag="SRIJEDA = KROVNI")
    ladder_card("d02-zimske-osobne.jpg", "snow-road", [("ZIMSKE GUME", WHITE), ("CIJENE PO DIMENZIJI", YEL)],
                [("185/65 R15", 51.38), ("195/65 R15", 47.28), ("205/55 R16", 50.43), ("215/55 R17", 61.48), ("225/45 R17", 57.61), ("225/40 R18", 56.74)],
                "ZIMA", "CIJENA PO KOMADU · DOSTAVA NA PODRUČJU CIJELE HRVATSKE")
    product_card("d03-lanci.jpg", "chains", [("LANCI ZA SNIJEG", WHITE), ("SPREMNI ZA ZIMU", YEL)],
                 ["Za osobna, SUV i kombi vozila", "Odabir po dimenziji gume", "Za planinske ceste i snijeg"],
                 "dec-lanci.jpg", "38 €", "par", tag="ZIMA")
    product_card("d04-akumulator.jpg", "engine", [("HLADNOĆA", WHITE), ("TESTIRA AKUMULATOR", YEL)],
                 ["Bosch, Exide i drugi brendovi", "Odabir po kapacitetu (Ah)", "Ne čekaj jutro kad auto ne upali"],
                 "dec-aku.jpg", "58 €", "akumulator", tag="ZIMA")
    product_card("d05-tepisi.jpg", "interior", [("GUMENI TEPISI", WHITE), ("I KADICE", YEL)],
                 ["Tipski za tvoj model auta", "Snijeg i blato ostaju u tepihu", "Lako pranje", "Dobar poklon za vozača"],
                 "dec-kadica.jpg", "43 €", "kadica", tag="POKLON")
    product_card("d06-kutija.jpg", "roof-forest", [("KROVNA KUTIJA", WHITE), ("ZA SKIJANJE", YEL)],
                 ["Više mjesta za skije i prtljagu", "Mamooth, Modula, Thule", "Zaključavanje"],
                 "dec-kutija.jpg", "436 €", "kutija", tag="SRIJEDA = KROVNI")
    ladder_card("d07-zimske-suv.jpg", "suv-vw", [("ZIMSKE GUME", WHITE), ("ZA SUV", YEL)],
                [("215/65 R16", 65.5), ("225/65 R17", 73.53), ("235/55 R18", 75.68), ("235/55 R19", 151.08), ("255/45 R20", 198.61)],
                "SUV", "CIJENA PO KOMADU · DOSTAVA NA PODRUČJU CIJELE HRVATSKE")
    product_card("d08-punjac.jpg", "mechanic", [("PUNJAČ", WHITE), ("AKUMULATORA", YEL)],
                 ["Za zimska jutra bez stresa", "Modeli za 6 i 12 V", "Praktičan poklon za vozača"],
                 "dec-punjac.jpg", "36 €", "punjač", tag="POKLON")
    product_card("d09-skije.jpg", "snow-road", [("NOSAČ ZA SKIJE", WHITE), ("I SNOWBOARD", YEL)],
                 ["Za 4 do 6 pari skija", "Montaža na krovne šipke", "Zaključavanje"],
                 "dec-skije.jpg", "94 €", "nosač", tag="SKIJANJE")
    greeting("d12-bozic.jpg", "winter-evening", [("SRETAN", WHITE), ("BOŽIĆ!", YEL)], "Mirne blagdane i sigurnu vožnju želi Molydon")
    greeting("d16-nova.jpg", "winter-evening", [("SRETNA", WHITE), ("2027.!", YEL)], "Hvala na povjerenju — vidimo se na cesti")
    info_post(str(OUT / "d10-pokloni.jpg"), "interior", "POKLONI", [("POKLONI", WHITE), ("ZA VOZAČE", YEL)],
              ["Lanci za snijeg — od 38 €", "Punjač akumulatora — od 36 €", "Gumene kadice — od 43 €", "Nosač za skije — od 94 €"],
              bgopts=dict(darken_top=0.85, darken_bottom=0.9, bright=0.7))
    info_post(str(OUT / "d11-put.jpg"), "winter-evening", "PRAZNICI", [("PRIJE PUTA", WHITE), ("ZA PRAZNIKE", YEL)],
              ["Zimske gume i dubina šare", "Tlak u gumama", "Akumulator", "Metlice brisača i tekućina", "Lanci u prtljažniku"],
              bgopts=dict(darken_top=0.85, darken_bottom=0.9, bright=0.7))
    info_post(str(OUT / "d13-krovni.jpg"), "roof-forest", "SRIJEDA = KROVNI", [("KROVNI NOSAČ", WHITE), ("ZA TVOJ AUTO", YEL)],
              ["Upiši marku i model auta", "Tipski nosači za tisuće modela", "Aluminij ili čelik", "Montaža bez bušenja"],
              bgopts=dict(darken_top=0.85, darken_bottom=0.9, bright=0.7))
    info_post(str(OUT / "d14-sara.jpg"), "tread", "ZIMA", [("DUBINA ŠARE", WHITE), ("ZIMI", YEL)],
              ["Zakonski minimum za zimske gume je 4 mm", "Ispod 4 mm guma lošije odvodi snijeg i bljuzgavicu", "Provjeri sve četiri gume"],
              big="4 mm", big_sub="minimalna dubina šare zimi",
              bgopts=dict(darken_top=0.85, darken_bottom=0.9, bright=0.7))
    info_post(str(OUT / "d15-tlak.jpg"), "tire-change", "ZIMA", [("TLAK U GUMAMA", WHITE), ("PADA NA HLADNOM", YEL)],
              ["Provjeravaj tlak barem jednom mjesečno", "Mjeri na hladnim gumama", "Vrijednosti su u uputama ili na vratima vozača"],
              bgopts=dict(darken_top=0.85, darken_bottom=0.9, bright=0.7))
    print("ok")
