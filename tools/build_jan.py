import sys, pathlib, numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build_dec import *
import build_avus as BA
def trim(src, dst):
    im = Image.open(SRC / src).convert("RGB"); a = np.asarray(im); ys, xs = np.where(a.min(2) < 240)
    im.crop((max(xs.min()-10,0), max(ys.min()-10,0), xs.max()+10, ys.max()+10)).save(SRC / dst)
for k in ["booster", "metlica", "antifriz"]: trim(f"jan-{k}.jpg", f"jan-{k}-c.jpg")
OSO = "CIJENA PO KOMADU · DOSTAVA NA PODRUČJU CIJELE HRVATSKE"
L = lambda d: [(k.replace("-r", " R").replace("-", "/", 1).upper().replace("/R", " R"), v) for k, v in d.items()]
brands = {
 "michelin": ("MICHELIN", "tread", {"195-65-r15":88.95,"205-55-r16":115.65,"225-45-r17":159.45,"225-40-r18":163.8,"215-65-r16":143.33}),
 "continental": ("CONTINENTAL", "tire-stack", {"195-65-r15":80.1,"205-55-r16":105.15,"225-45-r17":153.11,"225-40-r18":150.83,"215-65-r16":147,"235-55-r18":225.31}),
 "bridgestone": ("BRIDGESTONE", "wheel-snow", {"195-65-r15":88.95,"205-55-r16":94.43,"225-45-r17":124.58,"225-40-r18":131.03,"215-65-r16":159.24,"235-55-r18":178.41}),
 "kleber": ("KLEBER", "snow-road", {"195-65-r15":68.91,"205-55-r16":82.95,"225-45-r17":105.23,"215-65-r16":104.25}),
 "hankook": ("HANKOOK", "tire-change", {"195-65-r15":69.3,"205-55-r16":87.23,"225-45-r17":111.68,"225-40-r18":135.83,"215-65-r16":107.63}),
 "nokian": ("NOKIAN", "wheel-snow", {"195-65-r15":71.8,"205-55-r16":85.58,"225-45-r17":113.33,"225-40-r18":126,"215-65-r16":149.1}),
 "pirelli": ("PIRELLI", "tread", {"205-55-r16":96.79,"225-45-r17":118.5,"225-40-r18":118.88,"235-55-r18":164.25}),
 "novex": ("NOVEX", "tire-stack", {"195-65-r15":48.05,"205-55-r16":49.93,"225-45-r17":57.04,"225-40-r18":54.61,"215-65-r16":64.85}),
}
if __name__ == "__main__":
    for k, (name, bg, d) in brands.items():
        ladder_card(f"j-{k}.jpg", bg, [("ZIMSKE GUME", WHITE), (name, YEL)], L(d), "ZIMA", OSO)
    ladder_card("j-osobne.jpg", "snow-road", [("ZIMSKE GUME", WHITE), ("CIJENE PO DIMENZIJI", YEL)],
        L({"185-65-r15":50.86,"195-65-r15":48.05,"205-55-r16":49.93,"215-55-r17":60.79,"225-45-r17":57.04,"225-40-r18":54.61}), "ZIMA", OSO)
    ladder_card("j-suv.jpg", "suv-vw", [("ZIMSKE GUME", WHITE), ("ZA SUV", YEL)],
        L({"215-65-r16":64.85,"225-65-r17":71.14,"235-55-r18":78.05,"235-55-r19":163.8,"255-45-r20":261.96}), "SUV", OSO)
    ladder_card("j-krovni-premium.jpg", "roof-forest", [("KROVNI NOSAČI", WHITE), ("ZA PREMIUM MARKE", YEL)],
        [("BMW", 59.79), ("Mercedes", 100.09), ("Audi", 116.99)], "SRIJEDA = KROVNI", "TIPSKI NOSAČI · DOSTAVA NA PODRUČJU CIJELE HRVATSKE")
    product_card("j-booster.jpg", "engine", [("AUTO NE PALI?", WHITE), ("BOOSTER POMAŽE", YEL)],
        ["Prijenosni starter 12 V", "Pokreni auto bez drugog vozila", "Za hladna zimska jutra"], "jan-booster-c.jpg", "79 €", "booster", tag="ZIMA")
    product_card("j-metlice.jpg", "wiper", [("METLICE", WHITE), ("BRISAČA", YEL)],
        ["Čist pogled po kiši i snijegu", "Razne duljine", "Univerzalni nastavci"], "jan-metlica-c.jpg", "6 €", "metlica", tag="ZIMA")
    product_card("j-antifriz.jpg", "engine", [("ANTIFRIZ", WHITE), ("ZA MOTOR", YEL)],
        ["Štiti rashladni sustav od smrzavanja", "Koncentrat i gotove mješavine", "Provjeri razinu prije hladnoće"], "jan-antifriz-c.jpg", "6 €", "antifriz", tag="ZIMA")
    info_post(str(OUT / "j-skijanje.jpg"), "snow-road", "SKIJANJE", [("PRIJE PUTA", WHITE), ("NA SKIJANJE", YEL)],
        ["Zimske gume i dubina šare", "Lanci u prtljažniku", "Krovna kutija ili nosač za skije", "Tekućina za stakla otporna na mraz", "Napunjen akumulator"],
        bgopts=dict(darken_top=0.85, darken_bottom=0.9, bright=0.7))
    info_post(str(OUT / "j-dot.jpg"), "tread", "ZNAŠ LI?", [("DOT OZNAKA", WHITE), ("STAROST GUME", YEL)],
        ["Zadnje 4 znamenke DOT oznake = tjedan i godina proizvodnje", "Primjer: 2324 = 23. tjedan 2024.", "Oznaka je na boku gume"],
        big="DOT 2324", big_sub="23. tjedan 2024. godine", bgopts=dict(darken_top=0.85, darken_bottom=0.9, bright=0.7))
    for m, nm, pr, fin in [("ac-mb1","AC-MB1",{"17":185.31,"18":187.75,"19":221.88,"20":204.69},"Black Polished"),
                           ("ac-v51","AC-V51",{"16":139,"17":156.88,"18":163.38},"Black Polished"),
                           ("ac-v61","AC-V61",{"16":139,"17":156.88,"18":163.38},"Black Polished")]:
        BA.car_img(m, nm, pr, "MADE IN ITALY"); BA.rim_img(m, nm, fin)
    print("ok")
