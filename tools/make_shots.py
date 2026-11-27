#!/usr/bin/env python3
"""Genere les apercus d'interface des projets (assets/shots/*.svg).

Palette volontairement reduite : neutres + un seul accent. Aucune couleur de
marque n'est introduite, les visuels restent donc coherents entre eux et avec
le site, en theme clair comme en theme sombre.

Usage : python tools/make_shots.py
"""

from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets" / "shots"

BG      = "#0B0D10"
PANEL   = "#13161B"
PANEL_2 = "#191D23"
LINE    = "#262B33"
INK     = "#E8E5DF"
INK_2   = "#9AA0AA"
INK_3   = "#5E656F"
ACCENT  = "#5E9AD9"
ACCENT_D = "#315F8C"

SANS = "Inter, Segoe UI, Roboto, Helvetica, Arial, sans-serif"
MONO = "JetBrains Mono, Consolas, monospace"


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def rect(x, y, w, h, fill, r=0, stroke=None, sw=1, op=None):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"'
    if stroke:
        s += f' stroke="{stroke}" stroke-width="{sw}"'
    if op is not None:
        s += f' opacity="{op}"'
    return s + "/>"


def text(x, y, s, size=14, fill=INK, weight=400, family=SANS, anchor="start", op=None):
    t = (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
         f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"')
    if op is not None:
        t += f' opacity="{op}"'
    return t + f'>{esc(s)}</text>'


def bar_row(x, y, w, h, fill, r=3):
    return rect(x, y, w, h, fill, r)


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img">\n{body}\n</svg>\n')


# --------------------------------------------------------------------------
# Chassis
# --------------------------------------------------------------------------

def browser(w, h, url, body, title=None):
    """Fenetre de navigateur : barre de titre, pastilles, barre d'adresse."""
    bar = 44
    p = [rect(0, 0, w, h, BG, 16),
         rect(0, 0, w, bar, PANEL, 16),
         rect(0, bar - 16, w, 16, PANEL),
         f'<line x1="0" y1="{bar}" x2="{w}" y2="{bar}" stroke="{LINE}" stroke-width="1"/>']
    for i, cx in enumerate((22, 42, 62)):
        p.append(f'<circle cx="{cx}" cy="{bar/2}" r="5" fill="{INK_3}" opacity="{0.45 + i*0.12:.2f}"/>')
    p.append(rect(86, 11, min(w - 200, 420), 22, PANEL_2, 11, LINE))
    p.append(text(100, bar / 2 + 4, url, 11, INK_2, family=MONO))
    if title:
        p.append(text(w - 20, bar / 2 + 4, title, 11, INK_3, family=MONO, anchor="end"))
    p.append(body)
    return "".join(p)


def phone(w, h, body, label=None):
    """Chassis mobile : encoche, barre d'etat, indicateur de geste."""
    p = [rect(0, 0, w, h, PANEL, 46, LINE, 2),
         rect(12, 12, w - 24, h - 24, BG, 36),
         rect(w / 2 - 54, 26, 108, 22, PANEL, 11),
         f'<circle cx="{w/2 + 34}" cy="37" r="5" fill="{LINE}"/>',
         text(44, 42, "9:41", 15, INK, 600),
         text(w - 44, 42, "5G  100%", 12, INK_2, family=MONO, anchor="end")]
    if label:
        p.append(text(w / 2, h - 36, label, 13, INK_3, family=MONO, anchor="middle"))
    p.append(rect(w / 2 - 60, h - 26, 120, 5, LINE, 3))
    p.append(body)
    return "".join(p)


# --------------------------------------------------------------------------
# Briques d'interface
# --------------------------------------------------------------------------

def sidebar(x, y, w, h, items, active=0, brand="IS"):
    p = [rect(x, y, w, h, PANEL),
         f'<line x1="{x+w}" y1="{y}" x2="{x+w}" y2="{y+h}" stroke="{LINE}" stroke-width="1"/>',
         rect(x + 20, y + 22, 30, 30, ACCENT, 9),
         text(x + 35, y + 42, brand, 13, BG, 700, anchor="middle")]
    for i, it in enumerate(items):
        iy = y + 78 + i * 38
        if i == active:
            p.append(rect(x + 12, iy - 18, w - 24, 32, PANEL_2, 8))
            p.append(rect(x + 12, iy - 18, 3, 32, ACCENT, 2))
        p.append(rect(x + 26, iy - 7, 12, 12, ACCENT if i == active else INK_3, 3,
                      op=1 if i == active else 0.55))
        p.append(text(x + 48, iy + 3, it, 13, INK if i == active else INK_2,
                      600 if i == active else 400))
    return "".join(p)


def kpi(x, y, w, h, label, value, delta=None, trend=None):
    p = [rect(x, y, w, h, PANEL, 12, LINE),
         text(x + 18, y + 28, label.upper(), 10, INK_3, 500, MONO),
         text(x + 18, y + 62, value, 27, INK, 600)]
    if delta:
        p.append(text(x + 18, y + 86, delta, 11, ACCENT, 500, MONO))
    if trend:
        n = len(trend)
        step = (w - 36) / (n - 1)
        top, bot = y + h - 46, y + h - 14
        pts = " ".join(f"{x+18+i*step:.1f},{bot-(v/100)*(bot-top):.1f}" for i, v in enumerate(trend))
        p.append(f'<polyline points="{pts}" fill="none" stroke="{ACCENT}" '
                 f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" opacity="0.85"/>')
    return "".join(p)


def bars(x, y, w, h, values, labels=None, title=None, hi=None):
    p = [rect(x, y, w, h, PANEL, 12, LINE)]
    if title:
        p.append(text(x + 18, y + 28, title, 13, INK, 600))
    cx, cy = x + 18, y + 44
    cw, ch = w - 36, h - 74
    for g in range(4):
        gy = cy + ch - g * ch / 3
        p.append(f'<line x1="{cx}" y1="{gy:.1f}" x2="{cx+cw}" y2="{gy:.1f}" '
                 f'stroke="{LINE}" stroke-width="1" opacity="0.7"/>')
    n = len(values)
    slot = cw / n
    bw = slot * 0.52
    mx = max(values) or 1
    for i, v in enumerate(values):
        bh = (v / mx) * (ch - 8)
        bx = cx + i * slot + (slot - bw) / 2
        col = ACCENT if (hi is None or i == hi) else ACCENT_D
        p.append(rect(f"{bx:.1f}", f"{cy+ch-bh:.1f}", f"{bw:.1f}", f"{bh:.1f}", col, 4))
        if labels:
            p.append(text(bx + bw / 2, y + h - 12, labels[i], 10, INK_3, family=MONO, anchor="middle"))
    return "".join(p)


def area(x, y, w, h, values, title=None, sub=None):
    p = [rect(x, y, w, h, PANEL, 12, LINE)]
    if title:
        p.append(text(x + 18, y + 28, title, 13, INK, 600))
    if sub:
        p.append(text(x + w - 18, y + 28, sub, 11, INK_3, family=MONO, anchor="end"))
    cx, cy = x + 18, y + 44
    cw, ch = w - 36, h - 62
    n = len(values)
    step = cw / (n - 1)
    mx = max(values) or 1
    pts = [(cx + i * step, cy + ch - (v / mx) * (ch - 10)) for i, v in enumerate(values)]
    line = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    fill = f"{cx},{cy+ch} " + line + f" {cx+cw},{cy+ch}"
    p.append(f'<polygon points="{fill}" fill="{ACCENT}" opacity="0.12"/>')
    p.append(f'<polyline points="{line}" fill="none" stroke="{ACCENT}" stroke-width="2.4" '
             f'stroke-linecap="round" stroke-linejoin="round"/>')
    lx, ly = pts[-1]
    p.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="4.5" fill="{ACCENT}"/>')
    p.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="9" fill="{ACCENT}" opacity="0.2"/>')
    return "".join(p)


def table(x, y, w, h, head, rows, title=None, badge_col=None):
    p = [rect(x, y, w, h, PANEL, 12, LINE)]
    top = y + 16
    if title:
        p.append(text(x + 18, y + 30, title, 13, INK, 600))
        top = y + 48
        p.append(f'<line x1="{x}" y1="{top-14}" x2="{x+w}" y2="{top-14}" stroke="{LINE}" stroke-width="1"/>')
    ncol = len(head)
    colw = (w - 36) / ncol
    for i, hd in enumerate(head):
        p.append(text(x + 18 + i * colw, top + 10, hd.upper(), 9.5, INK_3, 500, MONO))
    for r, row in enumerate(rows):
        ry = top + 36 + r * 34
        if r % 2 == 0:
            p.append(rect(x + 10, ry - 18, w - 20, 30, PANEL_2, 7, op=0.55))
        for i, cell in enumerate(row):
            if badge_col is not None and i == badge_col:
                bw = 9 * len(cell) + 18
                p.append(rect(x + 14 + i * colw, ry - 13, bw, 21, ACCENT, 6, op=0.16))
                p.append(text(x + 23 + i * colw, ry + 2, cell, 11, ACCENT, 600, MONO))
            else:
                p.append(text(x + 18 + i * colw, ry + 3, cell, 12.5,
                              INK if i == 0 else INK_2, 600 if i == 0 else 400))
    return "".join(p)


def flow(x, y, w, nodes, title=None):
    p = []
    if title:
        p.append(text(x, y - 12, title.upper(), 10, INK_3, 500, MONO))
    ny = y
    for i, (name, sub) in enumerate(nodes):
        p.append(rect(x, ny, w, 68, PANEL, 12, ACCENT if i == 0 else LINE))
        p.append(rect(x + 16, ny + 20, 28, 28, ACCENT if i == 0 else PANEL_2, 8,
                      None if i == 0 else LINE))
        p.append(text(x + 30, ny + 39, str(i + 1), 13,
                      BG if i == 0 else INK_2, 700, MONO, anchor="middle"))
        p.append(text(x + 58, ny + 30, name, 13.5, INK, 600))
        p.append(text(x + 58, ny + 50, sub, 11.5, INK_3))
        if i < len(nodes) - 1:
            mx = x + 30
            p.append(f'<line x1="{mx}" y1="{ny+68}" x2="{mx}" y2="{ny+92}" '
                     f'stroke="{LINE}" stroke-width="2"/>')
            p.append(f'<circle cx="{mx}" cy="{ny+80}" r="3.5" fill="{ACCENT}"/>')
        ny += 92
    return "".join(p)


def gauge(cx, cy, r, pct, label, value):
    import math
    p = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{LINE}" stroke-width="12"/>']
    c = 2 * math.pi * r
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{ACCENT}" '
             f'stroke-width="12" stroke-linecap="round" stroke-dasharray="{c*pct:.1f} {c:.1f}" '
             f'transform="rotate(-90 {cx} {cy})"/>')
    p.append(text(cx, cy + 4, value, 34, INK, 600, anchor="middle"))
    p.append(text(cx, cy + 28, label, 11, INK_3, 500, MONO, anchor="middle"))
    return "".join(p)


def chips(x, y, items, size=11):
    p, cx = [], x
    for it in items:
        w = size * 0.62 * len(it) + 20
        p.append(rect(cx, y, f"{w:.1f}", 24, PANEL_2, 7, LINE))
        p.append(text(cx + 10, y + 16, it, size, INK_2, 500, MONO))
        cx += w + 8
    return "".join(p)


# --------------------------------------------------------------------------
# Les apercus, un par projet
# --------------------------------------------------------------------------

def shot_irrigation():
    w, h = 760, 1500
    b = [rect(40, 110, w - 80, 56, "none"),
         text(44, 118, "Parcelle Nord", 30, INK, 600),
         text(44, 146, "Irrigation automatique active", 14, INK_2),
         rect(w - 112, 94, 72, 32, ACCENT, 9, op=0.16),
         text(w - 76, 115, "LIVE", 12, ACCENT, 700, MONO, anchor="middle"),
         rect(40, 186, w - 80, 300, PANEL, 18, LINE),
         gauge(w / 2, 336, 96, 0.62, "HUMIDITÉ DU SOL", "62%"),
         text(w / 2, 452, "Seuil de déclenchement : 45%", 12, INK_3, family=MONO, anchor="middle"),
         area(40, 506, w - 80, 250, [38, 44, 52, 48, 58, 62, 57, 62],
              "Humidité sur 24 h", "ESP32 · 1 pt / 3 h"),
         kpi(40, 776, (w - 96) / 2, 128, "Eau du jour", "412 L", "-28% vs. hier"),
         kpi(w / 2 + 8, 776, (w - 96) / 2, 128, "Vanne", "OUVERTE", "depuis 14 min"),
         rect(40, 924, w - 80, 230, PANEL, 18, LINE),
         text(60, 962, "Carte des parcelles", 14, INK, 600)]
    for i, (px, py, pw, ph, on) in enumerate([
            (62, 982, 190, 70, 1), (264, 982, 190, 70, 0),
            (466, 982, 232, 70, 0), (62, 1062, 290, 70, 0), (364, 1062, 334, 70, 1)]):
        b.append(rect(px, py, pw, ph, ACCENT if on else PANEL_2, 10, ACCENT if on else LINE,
                      op=0.22 if on else 1))
        b.append(text(px + 14, py + 28, f"P{i+1}", 12, ACCENT if on else INK_2, 700, MONO))
        b.append(text(px + 14, py + 50, "arrosage" if on else "en veille", 11, INK_3))
    b += [rect(40, 1174, w - 80, 78, ACCENT, 14),
          text(w / 2, 1221, "Fermer la vanne", 17, BG, 600, anchor="middle"),
          chips(40, 1278, ["ESP32", "C++", "Firebase", "Flutter"])]
    return svg(w, h, phone(w, h, "".join(b), "Flutter · temps réel Firebase"))


def shot_erp():
    w, h = 1680, 1040
    s = 232
    b = [sidebar(0, 44, s, h - 44,
                 ["Pipeline", "Ventes", "Segments", "Anomalies", "Rapports"], 0, "ERP"),
         text(s + 36, 96, "Pipeline ERP", 29, INK, 600),
         text(s + 36, 124, "6 étapes · dernière exécution il y a 4 min", 13.5, INK_2),
         rect(w - 220, 72, 180, 38, ACCENT, 10),
         text(w - 130, 97, "Relancer", 14, BG, 600, anchor="middle"),
         kpi(s + 36, 158, 262, 132, "R² prévision", "0.87", "régression linéaire",
             [30, 42, 38, 55, 62, 70, 78, 87]),
         kpi(s + 316, 158, 262, 132, "Segments", "4", "K-Means"),
         kpi(s + 596, 158, 262, 132, "Anomalies", "17", "Isolation Forest"),
         kpi(s + 876, 158, 262, 132, "Tables", "8", "MySQL"),
         area(s + 36, 314, 822, 300, [42, 51, 47, 63, 58, 74, 81, 88, 84, 96],
              "Prévision des ventes vs. réalisé", "12 mois"),
         bars(s + 36, 638, 822, 266, [52, 78, 41, 95, 63, 88, 70],
              ["lun", "mar", "mer", "jeu", "ven", "sam", "dim"],
              "Volume traité par jour", 3),
         flow(s + 890, 348, 248, [("Extraction", "MySQL · 8 tables"),
                                  ("Nettoyage", "Pandas"),
                                  ("Modèles ML", "scikit-learn"),
                                  ("Rapport PDF", "ReportLab")], "Pipeline"),
         chips(s + 890, 724, ["Python", "Pandas"]),
         chips(s + 890, 756, ["scikit-learn"])]
    return svg(w, h, browser(w, h, "localhost:8000/pipeline", "".join(b), "Python · ML"))


def shot_rabbit():
    w, h = 1680, 1000
    b = [text(56, 96, "Inscription découplée", 29, INK, 600),
         text(56, 124, "L'API répond en 40 ms, l'e-mail part en arrière-plan", 13.5, INK_2),
         rect(w - 236, 72, 196, 38, ACCENT, 10, op=0.16),
         text(w - 138, 97, "QUEUE SAINE", 12, ACCENT, 700, MONO, anchor="middle"),
         kpi(56, 158, 300, 132, "Latence API", "40 ms", "p95 · POST /register",
             [88, 74, 62, 55, 48, 44, 41, 40]),
         kpi(374, 158, 300, 132, "Messages en file", "0", "consommés en continu"),
         kpi(692, 158, 300, 132, "E-mails envoyés", "1 284", "0 échec"),
         kpi(1010, 158, 300, 132, "Workers", "2", "consumers actifs"),
         flow(56, 348, 420, [("POST /api/register", "Spring Boot · BCrypt, puis publish"),
                             ("Exchange user.events", "routing key user.created"),
                             ("Queue mail.welcome", "durable · ack manuel"),
                             ("Consumer e-mail", "Spring Mail · retry + DLQ")], "Flux des messages"),
         area(516, 348, 540, 300, [12, 34, 22, 48, 31, 55, 40, 28, 18, 9],
              "Débit de la file", "msg / s"),
         table(1076, 348, 548, 300, ["message", "état", "âge"],
               [["user.created #4821", "ACK", "0.2 s"],
                ["user.created #4820", "ACK", "0.4 s"],
                ["user.created #4819", "ACK", "0.3 s"],
                ["user.created #4818", "ACK", "0.2 s"],
                ["user.created #4817", "ACK", "0.5 s"]],
               "Derniers messages", 1),
         rect(516, 672, 1108, 224, PANEL, 12, LINE),
         text(540, 710, "docker compose ps", 13, INK, 600, MONO)]
    for i, (name, st) in enumerate([("api", "Up 4 days · :8080"),
                                    ("rabbitmq", "Up 4 days · :5672, :15672"),
                                    ("postgres", "Up 4 days · healthy"),
                                    ("mailer", "Up 4 days · consumer")]):
        ry = 744 + i * 36
        b.append(f'<circle cx="552" cy="{ry}" r="4.5" fill="{ACCENT}"/>')
        b.append(text(572, ry + 4, name, 13, INK, 600, MONO))
        b.append(text(720, ry + 4, st, 12.5, INK_3, family=MONO))
    b.append(chips(1300, 856, ["Docker", "RabbitMQ"]))
    return svg(w, h, browser(w, h, "localhost:15672 · spring-rabbit", "".join(b), "Java · async"))


def shot_school():
    w, h = 1680, 1000
    s = 232
    b = [sidebar(0, 44, s, h - 44,
                 ["Tableau de bord", "Scolarité", "Présences", "Emplois du temps",
                  "Frais", "Bibliothèque", "Messages"], 1, "SCO"),
         text(s + 36, 96, "Scolarité", 29, INK, 600),
         text(s + 36, 124, "7 modules · 1 248 élèves inscrits", 13.5, INK_2),
         rect(w - 232, 72, 192, 38, ACCENT, 10),
         text(w - 136, 97, "Nouvel élève", 14, BG, 600, anchor="middle"),
         kpi(s + 36, 158, 282, 132, "Élèves", "1 248", "+34 ce trimestre"),
         kpi(s + 336, 158, 282, 132, "Présence", "94%", "moyenne 30 j",
             [86, 89, 91, 88, 93, 92, 94]),
         kpi(s + 636, 158, 282, 132, "Frais encaissés", "78%", "de l'exercice"),
         kpi(s + 936, 158, 282, 132, "Classes", "32", "6 niveaux"),
         table(s + 36, 314, 822, 598, ["élève", "classe", "moyenne", "statut"],
               [["Awa Traore", "Terminale D", "15.8", "À JOUR"],
                ["Moussa Kone", "Terminale D", "13.2", "À JOUR"],
                ["Fatim Diallo", "Première C", "16.4", "À JOUR"],
                ["Yao Kouassi", "Première C", "11.9", "RETARD"],
                ["Aminata Sow", "Seconde A", "14.1", "À JOUR"],
                ["Ibrahim Bah", "Seconde A", "12.7", "À JOUR"],
                ["Mariam Cisse", "Troisième", "17.2", "À JOUR"],
                ["Seydou Ouattara", "Troisième", "10.8", "RETARD"],
                ["Rokia Sidibe", "Quatrième", "13.9", "À JOUR"],
                ["Adama Zongo", "Quatrième", "15.1", "À JOUR"]],
               "Élèves · année en cours", 3),
         bars(s + 890, 314, 348, 290, [62, 78, 85, 71, 90, 83],
              ["6e", "5e", "4e", "3e", "2nd", "1re"], "Taux de présence", 4),
         flow(s + 890, 660, 348, [("Comptes", "Django auth · roles"),
                                  ("Scolarité", "élèves, classes, notes"),
                                  ("Communication", "e-mails et annonces")], "Modules")]
    return svg(w, h, browser(w, h, "localhost:8000/admin/scolarite", "".join(b), "Django · MySQL"))


def shot_auth():
    w, h = 760, 1500
    b = [rect(40, 110, w - 80, 1, "none"),
         rect(w / 2 - 44, 150, 88, 88, ACCENT, 24, op=0.16),
         rect(w / 2 - 20, 174, 40, 40, ACCENT, 11),
         text(w / 2, 300, "Content de vous revoir", 30, INK, 600, anchor="middle"),
         text(w / 2, 334, "Connectez-vous pour continuer", 14.5, INK_2, anchor="middle"),
         text(60, 410, "ADRESSE E-MAIL", 10.5, INK_3, 500, MONO),
         rect(40, 426, w - 80, 76, PANEL, 14, LINE),
         text(64, 472, "ibrahim@exemple.ci", 16, INK, 400, MONO),
         text(60, 552, "MOT DE PASSE", 10.5, INK_3, 500, MONO),
         rect(40, 568, w - 80, 76, PANEL, 14, ACCENT),
         text(64, 614, "••••••••••••", 18, INK, 400, MONO),
         text(w - 72, 616, "VOIR", 11, ACCENT, 600, MONO, anchor="end"),
         rect(40, 672, 28, 28, PANEL_2, 7, LINE),
         text(80, 692, "Rester connecté", 14, INK_2),
         text(w - 44, 692, "Mot de passe oublié ?", 13.5, ACCENT, 500, anchor="end"),
         rect(40, 744, w - 80, 78, ACCENT, 14),
         text(w / 2, 791, "Se connecter", 17, BG, 600, anchor="middle"),
         rect(40, 848, w - 80, 78, PANEL, 14, LINE),
         text(w / 2, 895, "Créer un compte", 17, INK, 600, anchor="middle"),
         f'<line x1="40" y1="986" x2="{w/2-60}" y2="986" stroke="{LINE}" stroke-width="1"/>',
         f'<line x1="{w/2+60}" y1="986" x2="{w-40}" y2="986" stroke="{LINE}" stroke-width="1"/>',
         text(w / 2, 991, "SÉCURITÉ", 10.5, INK_3, 500, MONO, anchor="middle"),
         rect(40, 1020, w - 80, 230, PANEL, 16, LINE),
         text(64, 1058, "Côté serveur", 13, INK, 600)]
    for i, (k, v) in enumerate([("Hachage", "BCrypt · cost 10"),
                                ("Transport", "HTTPS · API Spring Boot"),
                                ("Erreurs", "messages metier, jamais la stack"),
                                ("À venir", "JWT + OAuth2")]):
        ry = 1098 + i * 36
        b.append(f'<circle cx="76" cy="{ry}" r="4" fill="{ACCENT}"/>')
        b.append(text(94, ry + 4, k, 12.5, INK_2, 600, MONO))
        b.append(text(260, ry + 4, v, 12.5, INK_3, family=MONO))
    b.append(chips(40, 1288, ["Flutter", "Spring Boot", "BCrypt"]))
    return svg(w, h, phone(w, h, "".join(b), "Flutter · API Spring Boot"))


def shot_banking():
    w, h = 1680, 1000
    b = [text(56, 96, "Architecture en couches", 29, INK, 600),
         text(56, 124, "Application bancaire · chaque couche ne connaît que la suivante", 13.5, INK_2),
         rect(w - 212, 72, 172, 38, ACCENT, 10, op=0.16),
         text(w - 126, 97, "MAVEN BUILD OK", 11, ACCENT, 700, MONO, anchor="middle")]
    layers = [("Controller", "REST · validation des entrées", ["AccountController", "TransferController"]),
              ("Service", "règles métier · interfaces + impl", ["AccountService", "TransferService"]),
              ("Mapper / DTO", "frontière du domaine", ["AccountMapper", "TransferDto"]),
              ("Repository", "Spring Data JPA", ["AccountRepository", "TxRepository"]),
              ("Entity", "modèle relationnel", ["Account", "Transaction", "Customer"])]
    for i, (name, sub, cls) in enumerate(layers):
        ly = 174 + i * 148
        b.append(rect(56, ly, 980, 124, PANEL, 14, ACCENT if i == 0 else LINE))
        b.append(rect(56, ly, 5, 124, ACCENT, 3, op=1 - i * 0.16))
        b.append(text(84, ly + 42, name, 19, INK, 600))
        b.append(text(84, ly + 68, sub, 12.5, INK_3))
        cx = 440
        for c in cls:
            cw = 7.3 * len(c) + 24
            b.append(rect(cx, ly + 46, f"{cw:.0f}", 32, PANEL_2, 8, LINE))
            b.append(text(cx + 12, ly + 67, c, 12, INK_2, 500, MONO))
            cx += cw + 10
        if i < len(layers) - 1:
            b.append(f'<line x1="106" y1="{ly+124}" x2="106" y2="{ly+148}" stroke="{LINE}" stroke-width="2"/>')
            b.append(f'<circle cx="106" cy="{ly+136}" r="3.5" fill="{ACCENT}"/>')
    b += [table(1076, 174, 548, 420, ["operation", "montant", "état"],
                [["Virement interne", "150 000", "OK"],
                 ["Dépôt guichet", "80 000", "OK"],
                 ["Retrait DAB", "25 000", "OK"],
                 ["Virement externe", "320 000", "VÉRIF"],
                 ["Frais de tenue", "1 500", "OK"],
                 ["Dépôt mobile", "45 000", "OK"]],
                "Transactions", 2),
          kpi(1076, 622, 262, 132, "Couches", "5", "responsabilités isolées"),
          kpi(1362, 622, 262, 132, "Couplage", "faible", "interfaces only"),
          rect(1076, 786, 548, 126, PANEL, 12, LINE),
          text(1100, 824, "Pourquoi cette découpe", 13, INK, 600),
          text(1100, 852, "Chaque couche se teste seule, et remplacer", 12.5, INK_2),
          text(1100, 874, "la base ou l'API ne touche pas au metier.", 12.5, INK_2),
          ]
    return svg(w, h, browser(w, h, "IntelliJ IDEA · banking-core", "".join(b), "Java · Spring Data JPA"))


def shot_grades():
    w, h = 1680, 1000
    b = [text(56, 96, "Calcul des moyennes", 29, INK, 600),
         text(56, 124, "Front Angular · API Spring Boot · MySQL", 13.5, INK_2),
         rect(w - 212, 72, 172, 38, ACCENT, 10),
         text(w - 126, 97, "Ajouter une note", 14, BG, 600, anchor="middle"),
         kpi(56, 158, 300, 132, "Moyenne de classe", "13.6", "+0.8 vs. trimestre 1",
             [60, 63, 61, 68, 70, 72, 76]),
         kpi(374, 158, 300, 132, "Élèves", "42", "2 classes"),
         kpi(692, 158, 300, 132, "Matières", "9", "coefficients pondérés"),
         kpi(1010, 158, 300, 132, "Admis", "81%", "moyenne >= 10"),
         table(56, 314, 1000, 598, ["élève", "devoir", "composition", "moyenne", "mention"],
               [["Awa Traore", "16.0", "15.5", "15.7", "TB"],
                ["Moussa Kone", "12.5", "13.8", "13.4", "B"],
                ["Fatim Diallo", "17.0", "16.0", "16.3", "TB"],
                ["Yao Kouassi", "9.5", "11.0", "10.5", "PASS"],
                ["Aminata Sow", "14.0", "14.2", "14.1", "B"],
                ["Ibrahim Bah", "11.5", "13.0", "12.5", "ASSEZ B"],
                ["Mariam Cisse", "18.0", "16.5", "17.0", "TB"],
                ["Seydou Ouattara", "8.0", "12.0", "10.7", "PASS"],
                ["Rokia Sidibe", "13.5", "14.0", "13.8", "B"],
                ["Adama Zongo", "15.0", "15.2", "15.1", "TB"]],
               "Relevé du trimestre 2", 4),
         bars(1088, 314, 536, 290, [3, 8, 14, 11, 6], ["<10", "10-12", "12-14", "14-16", ">16"],
              "Distribution des moyennes", 2),
         flow(1088, 660, 536, [("Formulaire Angular", "signals · validation côté client"),
                               ("POST /api/grades", "Spring Boot · contrôle métier"),
                               ("MySQL", "moyenne pondérée recalculée")], "Chaîne de la note")]
    return svg(w, h, browser(w, h, "localhost:4200/notes", "".join(b), "Angular · Spring Boot"))


def shot_hr():
    w, h = 1680, 1000
    s = 232
    b = [sidebar(0, 44, s, h - 44,
                 ["Employés", "Départements", "Postes", "Rapports"], 0, "RH"),
         text(s + 36, 96, "Employés", 29, INK, 600),
         text(s + 36, 124, "Ajout, modification et consultation par les RH", 13.5, INK_2),
         rect(w - 224, 72, 184, 38, ACCENT, 10),
         text(w - 132, 97, "Nouvel employé", 14, BG, 600, anchor="middle"),
         kpi(s + 36, 158, 282, 132, "Effectif", "186", "+7 ce mois"),
         kpi(s + 336, 158, 282, 132, "Départements", "8", "répartis sur 3 sites"),
         kpi(s + 636, 158, 282, 132, "Ancienneté", "3.4 ans", "moyenne"),
         kpi(s + 936, 158, 282, 132, "Postes ouverts", "5", "en recrutement"),
         table(s + 36, 314, 822, 598, ["employé", "département", "poste", "statut"],
               [["Awa Traore", "Finance", "Comptable", "ACTIF"],
                ["Moussa Kone", "IT", "Développeur", "ACTIF"],
                ["Fatim Diallo", "RH", "Chargée RH", "ACTIF"],
                ["Yao Kouassi", "Logistique", "Magasinier", "CONGÉ"],
                ["Aminata Sow", "IT", "Data analyste", "ACTIF"],
                ["Ibrahim Bah", "Commercial", "Commercial", "ACTIF"],
                ["Mariam Cisse", "Finance", "Contrôleuse", "ACTIF"],
                ["Seydou Ouattara", "Logistique", "Chauffeur", "ACTIF"],
                ["Rokia Sidibe", "RH", "Assistante", "CONGÉ"],
                ["Adama Zongo", "IT", "Administrateur", "ACTIF"]],
               "Annuaire", 3),
         bars(s + 890, 314, 348, 290, [42, 31, 18, 26, 35, 14, 12, 8],
              ["IT", "FIN", "RH", "LOG", "COM", "QHS", "JUR", "DIR"],
              "Effectif par département", 0),
         rect(s + 890, 660, 348, 252, PANEL, 12, LINE),
         text(s + 914, 698, "Formulaire validé côté serveur", 13, INK, 600)]
    for i, (k, v) in enumerate([("Nom", "requis · 2 à 60 car."),
                                ("E-mail", "unique en base"),
                                ("Departement", "clé étrangère"),
                                ("Date d'entree", "pas dans le futur")]):
        ry = 736 + i * 40
        b.append(rect(s + 914, ry, 300, 30, PANEL_2, 7, LINE))
        b.append(text(s + 926, ry + 20, k, 11.5, INK_2, 600, MONO))
        b.append(text(s + 1030, ry + 20, v, 11.5, INK_3, family=MONO))
    return svg(w, h, browser(w, h, "localhost:8000/rh/employes", "".join(b), "Django · Python"))


def shot_micro():
    w, h = 1680, 1000
    b = [text(56, 96, "Plateforme de microfinance", 29, INK, 600),
         text(56, 124, "Microservices Spring Boot · bus RabbitMQ · front Angular", 13.5, INK_2),
         rect(w - 196, 72, 156, 38, ACCENT, 10, op=0.16),
         text(w - 118, 97, "EN COURS", 12, ACCENT, 700, MONO, anchor="middle"),
         kpi(56, 158, 300, 132, "Services", "5", "déployés en conteneurs"),
         kpi(374, 158, 300, 132, "Événements / j", "3 400", "via RabbitMQ",
             [30, 44, 52, 61, 58, 72, 80]),
         kpi(692, 158, 300, 132, "Couverture tests", "71%", "cible 85%"),
         kpi(1010, 158, 300, 132, "Images", "6", "Docker Compose")]
    svcs = [("api-gateway", ":8080", "routage, auth"),
            ("client-service", ":8081", "KYC, comptes"),
            ("loan-service", ":8082", "octroi, échéanciers"),
            ("payment-service", ":8083", "Mobile Money"),
            ("notification-service", ":8084", "SMS et e-mail")]
    for i, (name, port, role) in enumerate(svcs):
        ly = 320 + i * 118
        b.append(rect(56, ly, 620, 96, PANEL, 13, ACCENT if i == 0 else LINE))
        b.append(f'<circle cx="86" cy="{ly+48}" r="6" fill="{ACCENT}"/>')
        b.append(text(108, ly + 40, name, 16, INK, 600, MONO))
        b.append(text(108, ly + 66, role, 12.5, INK_3))
        b.append(text(652, ly + 46, port, 12.5, INK_2, 500, MONO, anchor="end"))
        b.append(f'<line x1="676" y1="{ly+48}" x2="760" y2="{ly+48}" stroke="{LINE}" stroke-width="2"/>')
        b.append(f'<circle cx="718" cy="{ly+48}" r="3.5" fill="{ACCENT}" opacity="0.8"/>')
    b += [rect(760, 320, 170, 686, PANEL, 14, ACCENT),
          text(845, 640, "RabbitMQ", 17, INK, 600, anchor="middle"),
          text(845, 666, "bus d'événements", 11.5, INK_3, family=MONO, anchor="middle"),
          area(968, 320, 656, 320, [22, 38, 30, 52, 44, 66, 58, 74, 68, 82],
               "Événements publiés", "7 jours"),
          table(968, 664, 656, 342, ["événement", "producteur", "abonnés"],
                [["client.created", "client-service", "2"],
                 ["loan.requested", "loan-service", "3"],
                 ["loan.approved", "loan-service", "2"],
                 ["payment.settled", "payment-service", "2"],
                 ["notification.sent", "notification", "1"]],
                "Contrats d'événements", 2)]
    return svg(w, h, browser(w, h, "localhost:4200 · microfinance", "".join(b), "Spring Boot · Angular"))


SHOTS = {
    "irrigation": shot_irrigation,
    "erp": shot_erp,
    "rabbitmq": shot_rabbit,
    "school": shot_school,
    "auth-mobile": shot_auth,
    "banking": shot_banking,
    "grades": shot_grades,
    "hr": shot_hr,
    "microfinance": shot_micro,
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in SHOTS.items():
        path = OUT / f"{name}.svg"
        path.write_text(fn(), encoding="utf-8")
        print(f"{path.relative_to(OUT.parent.parent)}  {path.stat().st_size // 1024} Ko")


def shot_xvibe():
    w, h = 1660, 996
    b = [text(56, 96, "XVibe · API de la plateforme", 29, INK, 600),
         text(56, 124, "Java 21 · Spring Boot 4.1.1 · MongoDB Atlas · documentée avec OpenAPI", 13.5, INK_2),
         rect(w - 212, 72, 172, 38, ACCENT, 10, op=0.16),
         text(w - 126, 97, "BUILD PASSING", 11, ACCENT, 700, MONO, anchor="middle"),
         kpi(56, 158, 300, 132, "Endpoints", "13", "documentés dans Swagger"),
         kpi(374, 158, 300, 132, "Auth", "JWT", "accès et rafraîchissement"),
         kpi(692, 158, 300, 132, "Collections", "6", "MongoDB Atlas"),
         kpi(1010, 158, 300, 132, "Déploiement", "CI/CD", "GitHub Actions + Docker")]
    eps = [("POST", "/api/auth/register", "201"), ("POST", "/api/auth/login", "200"),
           ("POST", "/api/auth/refresh", "200"), ("GET", "/api/users/me", "200"),
           ("GET", "/api/events", "200"), ("POST", "/api/events", "201"),
           ("GET", "/api/events/{id}", "200"), ("PATCH", "/api/events/{id}", "200"),
           ("DELETE", "/api/events/{id}", "204")]
    b.append(rect(56, 314, 936, 560, PANEL, 12, LINE))
    b.append(text(80, 352, "Reference des endpoints", 13, INK, 600))
    b.append(f'<line x1="56" y1="372" x2="992" y2="372" stroke="{LINE}" stroke-width="1"/>')
    for i, (verb, path, code) in enumerate(eps):
        ry = 404 + i * 52
        if i % 2 == 0:
            b.append(rect(68, ry - 22, 912, 42, PANEL_2, 8, op=0.5))
        vw = 8.4 * len(verb) + 22
        b.append(rect(84, ry - 15, f"{vw:.0f}", 26, ACCENT, 6, op=0.18))
        b.append(text(84 + vw / 2, ry + 3, verb, 11.5, ACCENT, 700, MONO, anchor="middle"))
        b.append(text(190, ry + 4, path, 14, INK, 500, MONO))
        b.append(text(700, ry + 4, "application/json", 12, INK_3, family=MONO))
        b.append(text(948, ry + 4, code, 12.5, INK_2, 600, MONO, anchor="end"))
    b += [flow(1024, 348, 580, [("Client", "front web ou mobile · porteur JWT"),
                                ("Spring Security", "filtre, validation du jeton"),
                                ("Services métier", "règles, DTO, mappers"),
                                ("MongoDB Atlas", "documents indexés")], "Chaîne d'une requête"),
          rect(1024, 724, 580, 150, PANEL, 12, LINE),
          text(1048, 762, "Pipeline de déploiement", 13, INK, 600)]
    for i, st in enumerate(["mvn verify", "docker build", "push registry", "deploy"]):
        bx = 1048 + i * 142
        b.append(rect(bx, 786, 118, 34, PANEL_2, 8, ACCENT if i < 4 else LINE))
        b.append(text(bx + 59, 808, st, 11, INK_2, 500, MONO, anchor="middle"))
        if i < 3:
            b.append(f'<line x1="{bx+118}" y1="803" x2="{bx+142}" y2="803" stroke="{LINE}" stroke-width="2"/>')
    b.append(text(1048, 852, "Workflow .github/workflows/deploy.yml", 11.5, INK_3, family=MONO))
    return svg(w, h, browser(w, h, "xvibe · /swagger-ui/index.html", "".join(b), "Java 21 · MongoDB"))


def shot_skulvi():
    w, h = 1660, 996
    s = 232
    b = [sidebar(0, 44, s, h - 44,
                 ["Offres", "Candidatures", "Classement", "Analyses", "Paramètres"], 2, "SK"),
         text(s + 36, 96, "Classement des candidats", 29, INK, 600),
         text(s + 36, 124, "Offre : développeur backend Java · 42 candidatures analysées", 13.5, INK_2),
         rect(w - 204, 72, 164, 38, ACCENT, 10),
         text(w - 122, 97, "Exporter", 14, BG, 600, anchor="middle"),
         kpi(s + 36, 158, 282, 132, "Candidatures", "42", "dont 3 en échec d'analyse"),
         kpi(s + 336, 158, 282, 132, "Priorité élevée", "7", "score >= 80"),
         kpi(s + 636, 158, 282, 132, "Durée d'analyse", "6 s", "par CV, en asynchrone"),
         kpi(s + 936, 158, 282, 132, "Modele", "v3", "prompt versionné"),
         table(s + 36, 314, 822, 560, ["candidat", "score", "obligatoires", "priorité"],
               [["Candidat #18", "92", "6 / 6", "ÉLEVÉE"],
                ["Candidat #04", "88", "6 / 6", "ÉLEVÉE"],
                ["Candidat #27", "84", "5 / 6", "ÉLEVÉE"],
                ["Candidat #11", "76", "5 / 6", "À EXAMINER"],
                ["Candidat #33", "71", "4 / 6", "À EXAMINER"],
                ["Candidat #09", "63", "4 / 6", "À EXAMINER"],
                ["Candidat #21", "54", "3 / 6", "SECONDAIRE"],
                ["Candidat #38", "47", "2 / 6", "SECONDAIRE"],
                ["Candidat #15", "31", "1 / 6", "FAIBLE"]],
               "Classé par score décroissant", 3),
         bars(s + 890, 314, 328, 268, [40, 18, 19, 9, 10], ["OBL", "SOUH", "EXP", "FORM", "PROJ"],
              "Points par catégorie", 0),
         flow(s + 890, 638, 328, [("Extraction PDF", "PDFBox · texte brut"),
                                  ("LLM", "profil structuré en JSON"),
                                  ("Verification", "la preuve est dans le CV"),
                                  ("Scoring Java", "déterministe, rejouable")], "Chaîne d'analyse")]
    return svg(w, h, browser(w, h, "skulvi · /recruteur/classement", "".join(b), "Spring Boot · Angular"))


def shot_tickets():
    w, h = 1660, 950
    b = [text(56, 96, "Tickets de support", 29, INK, 600),
         text(56, 124, "Chaque ticket validé déclenche un e-mail de confirmation", 13.5, INK_2),
         rect(w - 212, 72, 172, 38, ACCENT, 10, op=0.16),
         text(w - 126, 97, "SMTP CONNECTE", 11, ACCENT, 700, MONO, anchor="middle"),
         kpi(56, 158, 300, 132, "Tickets du jour", "38", "+6 vs. hier"),
         kpi(374, 158, 300, 132, "Confirmations", "38", "100% envoyées"),
         kpi(692, 158, 300, 132, "Délai moyen", "1.2 s", "validation + envoi"),
         kpi(1010, 158, 300, 132, "Rejets", "4", "validation métier"),
         table(56, 314, 936, 560, ["référence", "objet", "client", "etat"],
               [["TCK-1042", "Billet non reçu", "awa@exemple.ci", "CONFIRMÉ"],
                ["TCK-1041", "Changement de date", "moussa@exemple.ci", "CONFIRMÉ"],
                ["TCK-1040", "Double paiement", "fatim@exemple.ci", "CONFIRMÉ"],
                ["TCK-1039", "Accès refusé", "yao@exemple.ci", "CONFIRMÉ"],
                ["TCK-1038", "Remboursement", "aminata@exemple.ci", "CONFIRMÉ"],
                ["TCK-1037", "Champ e-mail vide", "-", "REJETÉ"],
                ["TCK-1036", "Facture en PDF", "ibrahim@exemple.ci", "CONFIRMÉ"],
                ["TCK-1035", "Mot de passe", "mariam@exemple.ci", "CONFIRMÉ"],
                ["TCK-1034", "Objet trop court", "-", "REJETÉ"]],
               "File des tickets", 3),
         flow(1024, 348, 580, [("POST /api/tickets", "validation des champs"),
                               ("Enregistrement", "JPA · Spring Boot 3"),
                               ("Spring Mail", "modèle de confirmation"),
                               ("Client", "e-mail reçu avec la référence")], "Du formulaire à l'e-mail"),
         rect(1024, 724, 580, 150, PANEL, 12, LINE),
         text(1048, 762, "Modèle d'e-mail", 13, INK, 600),
         text(1048, 792, "Objet : Votre ticket TCK-1042 est enregistré", 12.5, INK_2, family=MONO),
         text(1048, 818, "Bonjour, nous avons bien reçu votre demande.", 12.5, INK_3),
         text(1048, 842, "Référence : TCK-1042 · réponse sous 24 h.", 12.5, INK_3)]
    return svg(w, h, browser(w, h, "localhost:8080/support", "".join(b), "Spring Boot · Spring Mail"))


SHOTS.update({
    "xvibe": shot_xvibe,
    "skulvi": shot_skulvi,
    "tickets": shot_tickets,
})


def svc(x, y, w, h, name, port, lines, hi=False):
    p = [rect(x, y, w, h, PANEL, 12, ACCENT if hi else LINE),
         text(x + 16, y + 28, name, 14.5, INK, 600, MONO)]
    if port:
        p.append(text(x + w - 16, y + 28, port, 12, ACCENT if hi else INK_3, 500, MONO, anchor="end"))
    for i, ln in enumerate(lines):
        p.append(text(x + 16, y + 52 + i * 19, ln, 12, INK_3))
    return "".join(p)


def zone(x, y, w, h, label):
    return (rect(x, y, w, h, PANEL_2, 14, LINE, op=0.45) +
            text(x + 18, y + 26, label.upper(), 10, INK_3, 500, MONO))


def shot_cosis_archi():
    w, h = 1680, 1030
    b = [text(56, 96, "COSIS · plateforme micro-banking", 29, INK, 600),
         text(56, 124, "Microservices Spring Boot · Java 21 · JWT RS256 et JWKS · saga de crédit", 13.5, INK_2),
         rect(w - 228, 72, 188, 38, ACCENT, 10, op=0.18),
         text(w - 134, 97, "9 SERVICES ACTIFS", 11, ACCENT, 700, MONO, anchor="middle"),
         kpi(56, 158, 300, 124, "Services", "9", "découverts par Eureka"),
         kpi(374, 158, 300, 124, "Bases", "6", "PostgreSQL + Flyway"),
         kpi(692, 158, 300, 124, "Jeton", "RS256", "clé publique via JWKS"),
         kpi(1010, 158, 300, 124, "Événements", "topic", "cosis.events + DLQ"),
         kpi(1328, 158, 296, 124, "Traçage", "Zipkin", "corrélation des appels"),

         zone(56, 306, 492, 196, "Périphérie"),
         svc(74, 340, 456, 146, "gateway-service", ":8080",
             ["Spring Cloud Gateway (WebFlux)", "routage lb:// et validation du jeton",
              "CORS centralisé, aucune règle métier", "point d'entrée unique du front"], True),

         zone(56, 522, 492, 472, "Socle et infrastructure"),
         svc(74, 556, 456, 100, "registry-service", ":8761",
             ["Eureka · enregistrement et découverte", "chaque service s'y annonce au démarrage"]),
         svc(74, 668, 456, 100, "config-service", ":8888",
             ["Spring Cloud Config · dépôt config-repo/", "configuration externalisée par profil"]),
         svc(74, 780, 456, 100, "rabbitmq", ":5672",
             ["exchange topic cosis.events", "file de rebut (DLQ) pour les échecs"]),
         svc(74, 892, 456, 86, "cosis-platform", "jar",
             ["ApiError, PageResponse, DomainException", "JwtAuthFilter, EventEnvelope, publisher"]),

         zone(572, 306, 528, 688, "Services livrés · v1"),
         svc(590, 340, 492, 146, "iam-service", ":8081",
             ["authentification, RBAC et piste d'audit", "émet le JWT RS256, expose le JWKS",
              "cookie de rafraîchissement", "base cosis_iam"], True),
         svc(590, 502, 492, 146, "config-metier-service", ":8082",
             ["référentiels ORG : devise, fonds, agence,", "personnel, type de paiement",
              "référentiels ACC : plan comptable, codes", "base cosis_config"]),
         svc(590, 664, 492, 122, "party-service", "",
             ["identification du client et KYC", "interrogé par Feign depuis loan-service",
              "base cosis_party"]),
         svc(590, 802, 492, 176, "backoffice-web", "Angular",
             ["console d'administration", "consomme le gateway uniquement",
              "écrans IAM, référentiels et clients", "tests end-to-end dans tests/"]),

         zone(1124, 306, 500, 688, "Services v2 · en cours"),
         svc(1142, 340, 464, 146, "loan-service", "",
             ["cycle de vie du crédit, orchestré en saga", "publie loan.disbursed et repayment.posted",
              "compense sur accounting.rejected", "base cosis_loan"]),
         svc(1142, 502, 464, 122, "accounting-service", "",
             ["écritures du grand livre", "rejette une écriture non équilibrée",
              "base cosis_accounting"]),
         svc(1142, 640, 464, 122, "notification-service", "",
             ["e-mail et SMS, consommateur d'événements", "aucun appel synchrone entrant",
              "base cosis_notif"]),
         rect(1142, 778, 464, 200, PANEL, 12, LINE),
         text(1158, 812, "Pourquoi ce découpage", 13, INK, 600),
         text(1158, 842, "Le gateway ne connaît que des routes.", 12.3, INK_2),
         text(1158, 866, "L'IAM est la seule source du jeton ; les", 12.3, INK_2),
         text(1158, 890, "autres services ne font que le vérifier", 12.3, INK_2),
         text(1158, 914, "avec la clé publique. Les services v2", 12.3, INK_2),
         text(1158, 938, "communiquent par événements, donc une", 12.3, INK_2),
         text(1158, 962, "panne n'en bloque pas un autre.", 12.3, INK_2)]
    return svg(w, h, browser(w, h, "cosis · architecture v0", "".join(b), "Java 21 · Spring Cloud"))


def shot_cosis_saga():
    w, h = 1680, 950
    b = [text(56, 96, "Saga de décaissement d'un crédit", 29, INK, 600),
         text(56, 124, "Aucune transaction distribuée : des événements, et une compensation si le grand livre refuse", 13.5, INK_2),
         rect(w - 204, 72, 164, 38, ACCENT, 10, op=0.18),
         text(w - 122, 97, "DLQ VIDE", 11, ACCENT, 700, MONO, anchor="middle"),
         kpi(56, 158, 300, 124, "Décaissements", "126", "sur 7 jours"),
         kpi(374, 158, 300, 124, "Compensations", "3", "écriture refusée"),
         kpi(692, 158, 300, 124, "Messages en rebut", "0", "DLQ surveillée"),
         kpi(1010, 158, 300, 124, "Latence saga", "180 ms", "bout en bout"),
         flow(56, 338, 560, [("loan-service", "valide le dossier, vérifie le KYC par Feign"),
                             ("loan.disbursed", "publié sur l'exchange cosis.events"),
                             ("accounting-service", "écrit au grand livre, ou refuse"),
                             ("accounting.rejected", "déclenche la compensation du crédit"),
                             ("notification-service", "informe le client, e-mail ou SMS")],
              "Chemin nominal et compensation"),
         table(648, 338, 500, 544, ["événement", "consommateurs", "état"],
               [["loan.disbursed", "accounting, notif", "OK"],
                ["repayment.posted", "accounting", "OK"],
                ["accounting.rejected", "loan", "COMPENSE"],
                ["client.created", "notif", "OK"],
                ["client.updated", "notif", "OK"],
                ["audit.action", "iam", "OK"],
                ["loan.approved", "notif", "OK"]],
               "Contrats d'événements", 2),
         rect(1172, 338, 452, 262, PANEL, 12, LINE),
         text(1196, 376, "Garanties retenues", 13, INK, 600)]
    for i, (k, v) in enumerate([("Idempotence", "clé du message en base"),
                                ("Rejeu", "file de rebut relisible"),
                                ("Ordre", "routing key par agrégat"),
                                ("Traçage", "identifiant propagé à Zipkin"),
                                ("Audit", "chaque action écrite par l'IAM")]):
        ry = 412 + i * 36
        b.append(f'<circle cx="1208" cy="{ry}" r="4" fill="{ACCENT}"/>')
        b.append(text(1226, ry + 4, k, 12.3, INK_2, 600, MONO))
        b.append(text(1356, ry + 4, v, 12.3, INK_3))
    b += [rect(1172, 620, 452, 262, PANEL, 12, LINE),
          text(1196, 658, "docker compose ps", 13, INK, 600, MONO)]
    for i, (name, st) in enumerate([("gateway-service", "Up · :8080"),
                                    ("iam-service", "Up · :8081"),
                                    ("config-metier", "Up · :8082"),
                                    ("registry-service", "Up · :8761"),
                                    ("config-service", "Up · :8888"),
                                    ("rabbitmq", "Up · :5672"),
                                    ("zipkin", "Up · :9411")]):
        ry = 692 + i * 27
        b.append(f'<circle cx="1208" cy="{ry}" r="4.5" fill="{ACCENT}"/>')
        b.append(text(1226, ry + 4, name, 12.3, INK, 600, MONO))
        b.append(text(1430, ry + 4, st, 12, INK_3, family=MONO))
    return svg(w, h, browser(w, h, "cosis · saga de crédit", "".join(b), "RabbitMQ · saga"))


SHOTS.update({
    "cosis-archi": shot_cosis_archi,
    "cosis-saga": shot_cosis_saga,
})


if __name__ == "__main__":
    main()
