import json, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Polygon, FancyBboxPatch
from matplotlib.ticker import FuncFormatter
OUT = sys.argv[1]; GEO = sys.argv[2]
for f in fm.findSystemFonts():
    if 'Inter' in f: fm.fontManager.addfont(f)
plt.rcParams.update({'font.family': 'Inter', 'font.size': 11, 'axes.edgecolor': '#B9B2A3', 'axes.labelcolor': '#3A3A3A',
    'xtick.color': '#555', 'ytick.color': '#555', 'axes.spines.top': False, 'axes.spines.right': False, 'figure.dpi': 100})
G, O, INK, MUTE, GRID, BG, GREY = '#1E7A52', '#B8781C', '#222222', '#6B6B6B', '#E8E3D8', '#FFFFFF', '#CFCAC0'
def eur(x, _=None): return f"{x:,.0f} €".replace(',', ' ')
def keur(x, _=None): return f"{x/1000:,.0f} k€".replace(',', ' ')
def title(fig, t, s=None):
    fig.text(0.04, 0.955, t, fontsize=16, fontweight='bold', color=INK, ha='left', va='top')
    if s: fig.text(0.04, 0.895, s, fontsize=10.5, color=MUTE, ha='left', va='top')
def source(fig, t): fig.text(0.04, 0.025, t, fontsize=8.5, color=MUTE, ha='left', va='bottom')
def save(fig, name): fig.savefig(f'{OUT}/{name}.png', dpi=200, facecolor=BG); plt.close(fig); print('ok', name)
def grid(ax, axis='y'):
    ax.grid(axis=axis, color=GRID, linewidth=0.8); ax.set_axisbelow(True)

# 1. Carte de la zone de chalandise
d92 = json.load(open(f'{GEO}/communes-92-hauts-de-seine.geojson.json'))
par = json.load(open(f'{GEO}/paris_arr.json'))
prim = {'Boulogne-Billancourt'}; sec = {'Issy-les-Moulineaux', 'Meudon', 'Sèvres', 'Saint-Cloud'}
nv = {'Boulogne-Billancourt': '40 000 €', 'Issy-les-Moulineaux': '37 740 €', 'Meudon': '34 880 €', 'Sèvres': '37 950 €', 'Saint-Cloud': '45 740 €', 'Vaugirard': '37 160 €', 'Passy': '49 030 €'}
lab = {'Vaugirard': 'Paris 15e', 'Passy': 'Paris 16e'}
fig, ax = plt.subplots(figsize=(10, 8.2)); fig.subplots_adjust(left=0.02, right=0.98, top=0.86, bottom=0.08)
def rings(geom):
    if geom['type'] == 'Polygon': return [geom['coordinates'][0]]
    return [p[0] for p in geom['coordinates']]
def draw(name, geom, fc, ec='#FFFFFF', lw=1.2, z=1):
    pts = []
    for r in rings(geom):
        ax.add_patch(Polygon(r, closed=True, fc=fc, ec=ec, lw=lw, zorder=z)); pts += r
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return (sum(xs)/len(xs), sum(ys)/len(ys))
cent = {}
for f in d92['features']:
    n = f['properties']['nom']; fc = G if n in prim else ('#8FC3A6' if n in sec else '#ECE8DF')
    cent[n] = draw(n, f['geometry'], fc, z=2 if n in prim|sec else 1)
for f in par['features']:
    n = f['properties']['name']; fc = '#8FC3A6' if n in ('Vaugirard', 'Passy') else '#ECE8DF'
    cent[n] = draw(n, f['geometry'], fc, z=2 if n in ('Vaugirard', 'Passy') else 1)
off_map = {'Boulogne-Billancourt': (-0.001, -0.0075), 'Issy-les-Moulineaux': (0.012, -0.006), 'Sèvres': (-0.004, 0.0), 'Meudon': (0.0, -0.004)}
ax.text(2.2405, 48.8312, 'Boulogne-\nBillancourt', ha='center', va='center', fontsize=11, fontweight='bold', color='white', zorder=5)
ax.text(2.2405, 48.8268, '40 000 €', ha='center', va='center', fontsize=9.5, color='white', zorder=5)
for n in list(sec) + ['Vaugirard', 'Passy']:
    x, y = cent[n]; nm = lab.get(n, n); dx, dy = off_map.get(n, (0, 0)); x += dx; y += dy
    col = '#FFFFFF' if n in prim else INK
    ax.text(x, y + 0.004, nm, ha='center', va='bottom', fontsize=9.5 if n not in prim else 11, fontweight='bold', color=col, zorder=5)
    ax.text(x, y - 0.002, nv[n], ha='center', va='top', fontsize=9, color=col, zorder=5)
ax.plot(2.2399, 48.8355, marker='*', ms=20, color=O, mec='white', mew=1.5, zorder=6)
ax.annotate('Maison Sensa\n(secteur Hôtel de Ville /\nLes Passages)', (2.2399, 48.8355), xytext=(2.138, 48.848), fontsize=9.5, color=INK,
            arrowprops=dict(arrowstyle='-', color=O, lw=1.2), zorder=6, bbox=dict(boxstyle='round,pad=0.3', fc='white', ec='none', alpha=0.9))
ax.set_xlim(2.13, 2.36); ax.set_ylim(48.79, 48.885); ax.set_aspect(1 / 0.658); ax.axis('off')
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
ax.legend(handles=[Patch(fc=G, label='Zone primaire (moins de 15 min)'), Patch(fc='#8FC3A6', label='Zone secondaire (15 à 35 min)'),
                   Patch(fc='#ECE8DF', ec='#CFCAC0', label='Zone tertiaire et hors zone'),
                   Line2D([], [], marker='*', ls='', ms=14, color=O, label='Emplacement visé')], loc='upper left', frameon=False, fontsize=9.5)
title(fig, 'Zone de chalandise de Maison Sensa', 'Niveau de vie médian 2023 par commune : France métropolitaine 25 920 €. Zones indicatives (temps de trajet estimés, non mesurés).')
source(fig, 'Sources : Insee, dossiers complets 2023 (consultés le 7 décembre 2026) ; contours : france-geojson et click_that_hood (OpenStreetMap). Emplacement approximatif.')
save(fig, '01_zone_chalandise')

# 2. Niveau de vie médian
data = [('Paris 16e', 49030), ('Saint-Cloud', 45740), ('Boulogne-Billancourt', 40000), ('Sèvres', 37950), ('Issy-les-Moulineaux', 37740),
        ('Paris 15e', 37160), ('Meudon', 34880), ('Hauts-de-Seine', 33790), ('France métropolitaine', 25920)]
fig, ax = plt.subplots(figsize=(10, 6)); fig.subplots_adjust(left=0.24, right=0.93, top=0.82, bottom=0.12)
names = [a for a, _ in data][::-1]; vals = [b for _, b in data][::-1]
cols = [GREY if n in ('France métropolitaine', 'Hauts-de-Seine') else (G if n == 'Boulogne-Billancourt' else '#8FC3A6') for n in names]
bars = ax.barh(names, vals, color=cols, height=0.62)
for b, v, n in zip(bars, vals, names):
    pct = '' if n == 'France métropolitaine' else f'  (+{round((v/25920-1)*100)} %)'
    ax.text(v + 400, b.get_y() + b.get_height()/2, eur(v) + pct, va='center', fontsize=10, color=INK, fontweight='bold' if n == 'Boulogne-Billancourt' else 'normal')
ax.axvline(25920, color=MUTE, lw=1, ls='--'); ax.set_xlim(0, 60000)
ax.xaxis.set_major_formatter(FuncFormatter(keur)); grid(ax, 'x'); ax.tick_params(axis='y', length=0)
for t in ax.get_yticklabels():
    if t.get_text() == 'Boulogne-Billancourt': t.set_fontweight('bold')
title(fig, 'Un niveau de vie de 35 à 89 % au-dessus de la France', 'Niveau de vie médian 2023, par an et par unité de consommation ; écart avec la France métropolitaine entre parenthèses')
source(fig, 'Source : Insee, dossiers complets des communes, arrondissements, département et France métropolitaine, données 2023.')
save(fig, '02_niveau_de_vie')

# 3. Du potentiel de la zone au chiffre d'affaires
fig = plt.figure(figsize=(11, 4.6)); title(fig, 'Du potentiel de Boulogne au chiffre d’affaires de Maison Sensa', 'Méthode vue en séance 6 : ménages × dépense moyenne, puis part captée et vérification par les tickets')
steps = [('59 703', 'ménages à\nBoulogne-Billancourt', 'Insee 2023'), ('× 112 €', 'de parfum par ménage\net par an', '3,4 Md€ ÷ 30,5 M ménages'),
         ('6,7 M€', 'de potentiel annuel\ndans la commune', 'tous circuits confondus'), ('2,2 %', 'captés par\nMaison Sensa', '147 900 € TTC ÷ 6,7 M€'),
         ('≈ 5', 'tickets par jour\nd’ouverture', '1 300 tickets ÷ 250 jours')]
w = 0.168; x0 = 0.04
for i, (big, lbl, sub) in enumerate(steps):
    x = x0 + i * (w + 0.02)
    hl = i in (2, 3)
    fig.patches.append(FancyBboxPatch((x, 0.2), w, 0.56, boxstyle='round,pad=0,rounding_size=0.015', transform=fig.transFigure,
                       fc=G if hl else '#F2EFE7', ec='none'))
    c = 'white' if hl else INK
    fig.text(x + w/2, 0.6, big, ha='center', va='center', fontsize=24, fontweight='bold', color=c)
    fig.text(x + w/2, 0.42, lbl, ha='center', va='center', fontsize=10.5, color=c)
    fig.text(x + w/2, 0.27, sub, ha='center', va='center', fontsize=8.5, color='#D8EBDF' if hl else MUTE)
    if i < len(steps) - 1: fig.text(x + w + 0.01, 0.48, '›', ha='center', va='center', fontsize=26, color=O)
source(fig, 'Sources : Insee (recensement 2023) ; Euromonitor, Fragrances in France (2025) ; prévisionnel Maison Sensa, année 1.')
save(fig, '03_potentiel_zone')

# 4. Mapping concurrentiel : prix et durée
pts = [('Galimard Paris', 1.75, 89, 'c'), ('Candora', 2.0, 98, 'c'), ('Molinard', 1.0, 89, 'n'), ('Cinquième Sens', 3.0, 150, 'n'),
       ('Galimard Studio n°1', 2.0, 299, 'p'), ('Maison Sensa', 0.875, 149, 's')]
fig, ax = plt.subplots(figsize=(10, 6.4)); fig.subplots_adjust(left=0.1, right=0.95, top=0.82, bottom=0.14)
sty = {'c': dict(marker='o', color=GREY, label='Atelier collectif'), 'n': dict(marker='s', color=GREY, label='Format non précisé'),
       'p': dict(marker='D', color=O, label='Atelier privé'), 's': dict(marker='*', color=G, label='Maison Sensa : tête-à-tête')}
seen = set()
for n, x, y, k in pts:
    st = sty[k]; ax.scatter(x, y, s=320 if k == 's' else 110, marker=st['marker'], color=st['color'], edgecolor='white', linewidth=1.5, zorder=3,
                            label=st['label'] if k not in seen else None); seen.add(k)
    off = {'Galimard Paris': (-8, 10), 'Candora': (8, 0), 'Molinard': (8, -14), 'Cinquième Sens': (-10, 10), 'Galimard Studio n°1': (10, -4), 'Maison Sensa': (12, 6)}[n]
    ax.annotate(f'{n}\n{y} €', (x, y), xytext=off, textcoords='offset points', fontsize=9.5, color=INK, fontweight='bold' if k == 's' else 'normal',
                ha='right' if off[0] < 0 else 'left')
ax.axhspan(89, 98, color='#F2EFE7', zorder=0); ax.text(3.15, 93.5, 'cœur du marché\n89 à 98 €', fontsize=8.5, color=MUTE, va='center', ha='right')
ax.set_xlim(0.5, 3.3); ax.set_ylim(50, 330)
ax.set_xlabel('Durée de l’atelier (heures)'); ax.set_ylabel('Prix par personne (TTC)')
ax.yaxis.set_major_formatter(FuncFormatter(eur)); grid(ax, 'both')
ax.legend(loc='upper left', frameon=False, fontsize=9.5, scatterpoints=1)
title(fig, 'Le seul atelier en tête-à-tête, à mi-chemin entre collectif et privé', 'Prix et durée des ateliers de création de parfum à Paris et à Boulogne')
source(fig, 'Source : sites des enseignes et plateformes de réservation, relevés du 27 octobre au 17 novembre 2026.')
save(fig, '04_mapping_concurrentiel')

# 5. Compte de résultat sur 3 ans
yrs = ['Année 1', 'Année 2', 'Année 3']
ca = [123255, 152208, 167378]; charges = [123255 - 5936, 152208 - 20061, 167378 - 30307]; rai = [5936, 20061, 30307]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 5.4), gridspec_kw={'width_ratios': [1.6, 1]}); fig.subplots_adjust(left=0.08, right=0.97, top=0.78, bottom=0.14, wspace=0.28)
import numpy as np
x = np.arange(3); bw = 0.36
b1 = a1.bar(x - bw/2 - 0.01, ca, bw, color=G, label='Chiffre d’affaires HT'); b2 = a1.bar(x + bw/2 + 0.01, charges, bw, color=O, label='Total des charges')
for b, v in list(zip(b1, ca)) + list(zip(b2, charges)): a1.text(b.get_x() + b.get_width()/2, v + 2000, keur(v), ha='center', fontsize=9, color=INK)
a1.set_xticks(x, yrs); a1.yaxis.set_major_formatter(FuncFormatter(keur)); grid(a1); a1.legend(frameon=False, loc='upper left', fontsize=9.5); a1.set_ylim(0, 200000)
a1.set_title('Chiffre d’affaires et charges', fontsize=11, loc='left', color=INK)
b3 = a2.bar(x, rai, 0.55, color=G)
for b, v in zip(b3, rai): a2.text(b.get_x() + b.get_width()/2, v + 600, eur(v), ha='center', fontsize=10, fontweight='bold', color=INK)
a2.set_xticks(x, yrs); a2.yaxis.set_major_formatter(FuncFormatter(keur)); grid(a2); a2.set_ylim(0, 36000)
a2.set_title('Résultat avant impôt', fontsize=11, loc='left', color=INK)
title(fig, 'Rentable dès la première année, puis en nette progression', 'Prévisionnel revu en séance 7 ; charges = coûts variables, charges fixes, amortissements, intérêts et frais d’établissement')
source(fig, 'Source : tableur « Maison Sensa – Prévisionnel sur 3 ans (calculs) », hypothèses détaillées en partie 9.2 du cahier des charges.')
save(fig, '05_compte_resultat')

# 6. Seuil de rentabilité année 1
CF = 83545; t = 0.726; SR = CF / t
xs = np.linspace(0, 160000, 200)
fig, ax = plt.subplots(figsize=(10, 6.4)); fig.subplots_adjust(left=0.11, right=0.95, top=0.8, bottom=0.16)
ax.plot(xs, xs * t, color=G, lw=2.2, label='Marge sur coûts variables (72,6 % du CA)')
ax.plot(xs, [CF] * len(xs), color=O, lw=2.2, label='Charges à couvrir (83 545 €)')
ax.fill_between(xs, xs * t, CF, where=xs * t < CF, color='#F3E3CC', alpha=0.7, lw=0)
ax.fill_between(xs, xs * t, CF, where=xs * t >= CF, color='#CFE6D8', alpha=0.8, lw=0)
ax.axvline(SR, color=MUTE, ls='--', lw=1); ax.axvline(123255, color=G, ls=':', lw=1.5)
ax.annotate('Seuil de rentabilité\n115 078 € HT', (SR, CF), xytext=(SR - 52000, CF + 18000), fontsize=10, color=INK, arrowprops=dict(arrowstyle='-', color=MUTE))
ax.annotate('CA prévu : 123 255 €\nmarge de sécurité 8 177 € (7 %)', (123255, 123255 * t), xytext=(126000, 45000), fontsize=10, color=INK, arrowprops=dict(arrowstyle='-', color=G))
ax.text(40000, 60000, 'Zone de perte', fontsize=11, color=O, fontweight='bold'); ax.text(132000, 99000, 'Bénéfice', fontsize=11, color=G, fontweight='bold')
ax.set_xlim(0, 160000); ax.set_ylim(0, 125000)
ax.xaxis.set_major_formatter(FuncFormatter(keur)); ax.yaxis.set_major_formatter(FuncFormatter(keur)); grid(ax, 'both')
ax.set_xlabel('Chiffre d’affaires HT de l’année 1'); ax.legend(frameon=False, loc='upper left', fontsize=9.5)
title(fig, 'Seuil de rentabilité de l’année 1 : 115 078 € de chiffre d’affaires', 'Au-delà, la marge couvre toutes les charges ; le chiffre d’affaires prévu le dépasse de 7 %')
source(fig, 'Calcul : 83 545 € de charges à couvrir (charges fixes, frais d’établissement, amortissements, intérêts) ÷ 72,6 % de taux de marge. Source : prévisionnel Maison Sensa.')
save(fig, '06_seuil_rentabilite')

# 7. Charges fixes : première estimation et charges détaillées
fig, ax = plt.subplots(figsize=(10, 4.6)); fig.subplots_adjust(left=0.2, right=0.96, top=0.74, bottom=0.2)
parts = [('Loyer et charges', 23400, G), ('Salaire du conseiller', 24590, '#4E9A75'), ('Services et frais généraux', 9120, '#8FC3A6'), ('Communication', 7000, O)]
left = 0
for n, v, c in parts:
    ax.barh(['Charges détaillées\n(séance 7)'], [v], left=left, color=c, height=0.5, edgecolor='white', linewidth=2, label=f'{n} : {eur(v)}')
    ax.text(left + v/2, 0, keur(v), ha='center', va='center', fontsize=9, color='white' if c != '#8FC3A6' else INK); left += v
ax.text(left + 1500, 0, f'{eur(left)}', va='center', fontsize=10.5, fontweight='bold', color=INK)
ax.barh(['Première estimation\n(séances 1 à 4)'], [144000], color=GREY, height=0.5)
ax.text(144000 + 1500, 1, '144 000 €', va='center', fontsize=10.5, fontweight='bold', color=INK)
ax.text(72000, 1, '12 000 € par mois, sans détail', ha='center', va='center', fontsize=9.5, color=INK)
ax.set_xlim(0, 170000); ax.xaxis.set_major_formatter(FuncFormatter(keur)); grid(ax, 'x'); ax.tick_params(axis='y', length=0)
ax.legend(loc='lower right', frameon=False, fontsize=9, bbox_to_anchor=(1.0, 0.02))
title(fig, 'Des charges fixes divisées par plus de deux', 'Charges fixes annuelles de l’année 1 : première estimation globale et calcul poste par poste avec le local retenu')
source(fig, 'Sources : annonce de l’Ancienne Mairie (27 octobre 2026) ; SMIC au 1er décembre 2026 ; comparateurs 2026 ; plan de communication.')
save(fig, '07_charges_fixes')

# 8. Trésorerie
fig, ax = plt.subplots(figsize=(10, 5.6)); fig.subplots_adjust(left=0.1, right=0.95, top=0.8, bottom=0.13)
lbl = ['Départ', 'Fin année 1', 'Fin année 2', 'Fin année 3']; tv = [65000, 68421, 79989, 99363]
bb = ax.bar(lbl, tv, 0.55, color=[GREY, G, G, G])
for b, v in zip(bb, tv): ax.text(b.get_x() + b.get_width()/2, v + 1500, eur(v), ha='center', fontsize=10, fontweight='bold', color=INK)
ax.scatter([1], [50525], marker='D', s=80, color=O, zorder=3, edgecolor='white', linewidth=1.2)
ax.annotate('Scénario prudent (ventes −20 %) :\n50 525 € en fin d’année 1', (1, 50525), xytext=(1.32, 24000), fontsize=9.5, color=INK, arrowprops=dict(arrowstyle='-', color=O), bbox=dict(boxstyle='round,pad=0.4', fc='white', ec=O, lw=0.8))
ax.yaxis.set_major_formatter(FuncFormatter(keur)); grid(ax); ax.set_ylim(0, 115000)
title(fig, 'Une trésorerie qui ne passe jamais sous le niveau de départ', 'Trésorerie en fin d’année, après remboursement de l’emprunt (calcul annuel simplifié, hors décalages de TVA)')
source(fig, 'Source : prévisionnel Maison Sensa (partie 9.4) ; trésorerie de départ = 180 000 € de ressources − 115 000 € d’investissements.')
save(fig, '08_tresorerie')

# 9. Chiffres clés (diapositive)
fig = plt.figure(figsize=(11, 3.6)); title(fig, 'Maison Sensa en quatre chiffres (année 1)')
kp = [('149 €', 'l’Atelier Signature\n45 à 60 min, flacon de 50 ml'), ('123 k€', 'de chiffre d’affaires HT\n793 ateliers'),
      ('+5,9 k€', 'de résultat avant impôt\nrentable dès l’année 1'), ('7 %', 'de marge de sécurité\nseuil : 115 k€ de CA')]
w = 0.215
for i, (big, lbl) in enumerate(kp):
    x = 0.04 + i * (w + 0.02)
    fig.patches.append(FancyBboxPatch((x, 0.12), w, 0.62, boxstyle='round,pad=0,rounding_size=0.02', transform=fig.transFigure, fc='#F2EFE7', ec='none'))
    fig.text(x + w/2, 0.53, big, ha='center', va='center', fontsize=30, fontweight='bold', color=G if i != 3 else O)
    fig.text(x + w/2, 0.27, lbl, ha='center', va='center', fontsize=10.5, color=INK)
save(fig, '09_chiffres_cles')
