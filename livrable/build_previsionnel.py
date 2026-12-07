import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
OUT = sys.argv[1]
wb = Workbook()
BLUE = Font(name='Arial', size=10, color='0000FF')
BLACK = Font(name='Arial', size=10, color='000000')
GREEN = Font(name='Arial', size=10, color='008000')
BOLD = Font(name='Arial', size=10, bold=True)
TITLE = Font(name='Arial', size=14, bold=True, color='1F3B2D')
HFILL = PatternFill('solid', fgColor='1F3B2D'); HFONT = Font(name='Arial', size=10, bold=True, color='FFFFFF')
SFILL = PatternFill('solid', fgColor='EFE5D2')
TFILL = PatternFill('solid', fgColor='F7F2E8')
EUR = '#,##0 €;-#,##0 €;"-"'; EUR2 = '#,##0.00 €;-#,##0.00 €;"-"'; PCT = '0.0%;-0.0%;"-"'; INT = '#,##0;-#,##0;"-"'
thin = Side(style='thin', color='BFBFBF')
def setw(ws, widths):
    for k, v in widths.items(): ws.column_dimensions[k].width = v
def header(ws, r, vals):
    for i, v in enumerate(vals):
        c = ws.cell(r, i + 1, v); c.font = HFONT; c.fill = HFILL; c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
def section(ws, r, text, ncol):
    for i in range(1, ncol + 1): ws.cell(r, i).fill = SFILL
    ws.cell(r, 1, text).font = BOLD
def put(ws, r, c, v, fmt=None, font=None):
    cell = ws.cell(r, c, v)
    if font is None: font = BLACK if (isinstance(v, str) and v.startswith('=')) else BLUE
    cell.font = font
    if fmt: cell.number_format = fmt
    return cell

# ---------------- Hypothèses ----------------
H = wb.active; H.title = 'Hypothèses'
H['A1'] = 'Maison Sensa – Hypothèses du prévisionnel'; H['A1'].font = TITLE
H['A2'] = 'Bleu : hypothèse modifiable. Noir : calcul. Les montants sont HT sauf mention contraire. Chaque hypothèse indique sa source ou sa justification en colonne E.'
H['A2'].font = Font(name='Arial', size=9, italic=True)
header(H, 4, ['Hypothèse', 'Année 1', 'Année 2', 'Année 3', 'Source ou justification'])
rows = {}
def hrow(r, key, label, b, c=None, d=None, fmt=EUR, src=''):
    rows[key] = r
    put(H, r, 1, label, font=BLACK)
    for col, v in ((2, b), (3, c), (4, d)):
        if v is not None: put(H, r, col, v, fmt)
    s = H.cell(r, 5, src); s.font = Font(name='Arial', size=9); s.alignment = Alignment(wrap_text=True, vertical='top')
r = 5; section(H, r, 'Ventes', 5)
hrow(6, 'tva', 'Taux de TVA', 0.2, fmt=PCT, src='Taux normal de TVA, appliqué à toutes les ventes (simplification du dossier).')
hrow(7, 'prix', 'Prix de l’Atelier Signature TTC', 149, fmt=EUR2, src='Prix fixé par l’équipe (partie 3.6) : environ 50 € au-dessus des ateliers collectifs (89 à 98 €).')
hrow(8, 'cvat', 'Coût variable d’un atelier HT', 32, fmt=EUR2, src='Estimation de l’équipe (bases, flacon de 50 ml, étiquette, consommables), à confirmer par devis du laboratoire.')
hrow(9, 'creneaux', 'Créneaux d’atelier par semaine', 22, fmt=INT, src='Planning type : 4 créneaux du mardi au vendredi et 6 le samedi (partie 5.4).')
hrow(10, 'semaines', 'Semaines d’ouverture retenues par an', 48, fmt=INT, src='4 semaines par mois × 12 mois, comme dans le prévisionnel initial (88 créneaux par mois).')
hrow(11, 'capa', 'Capacité annuelle de l’atelier', '=B9*B10', fmt=INT, src='Calcul : créneaux par semaine × semaines.')
hrow(12, 'ateliers', 'Ateliers réalisés', 793, 950, 1000, fmt=INT, src='Année 1 : prévisionnel initial (montée de 45 % à 100 % de remplissage). Années 2 et 3 : hypothèse de l’équipe (90 % puis 95 % de remplissage), la clientèle étant installée.')
hrow(13, 'boutique', 'Ventes en boutique HT (bougies, recharges, formats voyage, coffrets)', 24791, '=B13*(1+C14)', '=C13*(1+D14)', src='Année 1 : prévisionnel initial (123 258 € de CA dont 98 467 € d’ateliers). Années suivantes : croissance ci-dessous.')
hrow(14, 'croissb', 'Croissance des ventes en boutique', None, 0.20, 0.15, fmt=PCT, src='Hypothèse : plus de clients ayant fait l’atelier, donc plus de recharges (7 % des ateliers en année 1) et de ventes associées.')
hrow(15, 'cvb1', 'Coût variable des ventes en boutique, année 1', 8398, src='Prévisionnel initial : 33 774 € de coûts variables, dont 25 376 € pour les ateliers (793 × 32 €).')
hrow(16, 'soirees', 'Soirées entreprises', 0, 10, 20, fmt=INT, src='Hypothèse : offre lancée en année 2 auprès des entreprises et comités sociaux et économiques de Boulogne (94 175 emplois sur la commune, Insee 2023).')
hrow(17, 'partic', 'Participants par soirée', 10, fmt=INT, src='Hypothèse : une équipe de 10 personnes, 15 à 20 minutes chacune (découverte express).')
hrow(18, 'prixp', 'Prix par participant HT', 45, fmt=EUR2, src='Hypothèse : découverte express facturée à l’entreprise, sans flacon de 50 ml.')
hrow(19, 'cvp', 'Coût variable par participant HT', 10, fmt=EUR2, src='Hypothèse : mouillettes, petit format offert, consommables.')
section(H, 21, 'Charges fixes', 5)
hrow(22, 'loyer', 'Loyer mensuel hors charges', 1700, src='Annonce « Ancienne Mairie », 68 m² dont une pièce indépendante, relevée le 27 octobre 2026 (local retenu).')
hrow(23, 'chloc', 'Charges locatives et taxe foncière refacturée, par mois', 250, src='Hypothèse : environ 15 % du loyer, à confirmer auprès du bailleur.')
hrow(24, 'smic', 'Salaire brut mensuel du conseiller (SMIC, 35 h)', 1897.35, fmt=EUR2, src='SMIC au 1er décembre 2026 : 1 897,35 € brut par mois (code.travail.gouv.fr).')
hrow(25, 'patr', 'Charges patronales après réduction générale (RGDU)', 0.08, fmt=PCT, src='Environ 8 % du brut au niveau du SMIC en 2026 selon les simulateurs de coût employeur ; à vérifier avec le simulateur de l’Urssaf.')
hrow(26, 'mitemps', 'Salarié à mi-temps (1 = oui, 0 = non)', 0, 1, 1, fmt=INT, src='Hypothèse : en année 1, les associés assurent la seconde présence ; à partir de l’année 2, un mi-temps au SMIC les remplace le samedi et en fin d’année.')
hrow(27, 'remun', 'Rémunération des associés (total annuel, charges comprises)', 0, 0, 0, src='Choix de l’équipe : associés non rémunérés au démarrage (partie 7.2).')
hrow(28, 'compta', 'Expert-comptable, par mois', 150, src='Fourchette de 100 à 300 € HT par mois pour une petite SAS (sites spécialisés, 2026).')
hrow(29, 'assur', 'Assurance multirisque et responsabilité civile, par mois', 70, src='Environ 840 € par an, dans la fourchette de 300 à 1 800 € par an pour un commerce (comparateurs, 2026) ; devis à demander.')
hrow(30, 'energie', 'Électricité et eau, par mois', 150, src='Hypothèse de l’équipe pour 68 m² (éclairage, chauffage, climatisation) ; à remplacer par les charges réelles du local.')
hrow(31, 'banque', 'Banque, terminal de paiement et commissions, par mois', 150, src='Compte professionnel, abonnement de caisse (19 à 79 € par mois) et commissions de 0,9 à 1,75 % sur les paiements par carte (offres publiques, 2026).')
hrow(32, 'logiciel', 'Logiciel de réservation, site et nom de domaine, par mois', 50, src='Hypothèse : abonnement de réservation en ligne et hébergement du site.')
hrow(33, 'telecom', 'Téléphone et internet, par mois', 40, src='Offre professionnelle courante.')
hrow(34, 'entretien', 'Entretien, fournitures et petit matériel, par mois', 100, src='Hypothèse de l’équipe.')
hrow(35, 'formation', 'Formation et documentation, par mois', 50, src='Hypothèse : formation olfactive des conseillers, abonnement à la revue Nez.')
hrow(36, 'comm', 'Communication (total annuel)', 7000, 4000, 4000, src='Année 1 : plan de communication (parties 6.3 C et D : environ 2 050 à 4 000 € de lancement et 1 000 à 2 000 € d’événementiel), plus une campagne de fin d’année. Années 2 et 3 : budget d’entretien.')
hrow(37, 'cfe', 'Cotisation foncière des entreprises (CFE)', 0, 300, 600, src='Pas de CFE l’année de création, base réduite de moitié la deuxième année ; montant à confirmer auprès de la commune.')
hrow(38, 'infl', 'Hausse annuelle des charges fixes', 0.02, fmt=PCT, src='Hypothèse d’inflation de 2 % par an sur le loyer, les salaires et les services.')
section(H, 40, 'Investissements de départ', 5)
header(H, 41, ['Emploi', 'Montant', 'Durée d’amortissement (ans)', '', 'Source ou justification'])
def irow(r, key, label, amount, dur, src):
    rows[key] = r
    put(H, r, 1, label, font=BLACK); put(H, r, 2, amount, EUR)
    if dur is not None: put(H, r, 3, dur, INT)
    s = H.cell(r, 5, src); s.font = Font(name='Arial', size=9); s.alignment = Alignment(wrap_text=True, vertical='top')
irow(42, 'travaux', 'Travaux et agencement du local (pièce d’atelier, vitrine, éclairage)', 55000, 10, 'Hypothèse de l’équipe, à remplacer par les devis (séance 8).')
irow(43, 'mobilier', 'Mobilier, orgue à parfums, matériel d’atelier', 25000, 5, 'Hypothèse de l’équipe, à remplacer par les devis (séance 8).')
irow(44, 'info', 'Informatique, caisse, site', 5000, 3, 'Hypothèse de l’équipe.')
irow(45, 'stock', 'Stock initial (bases, flacons, bougies, coffrets)', 12000, None, 'Hypothèse de l’équipe ; non amorti, il est vendu.')
irow(46, 'depot', 'Dépôt de garantie (3 mois de loyer)', '=3*B22', None, 'Usage courant pour un bail commercial ; non amorti, il est rendu en fin de bail.')
irow(47, 'etab', 'Frais d’établissement (statuts, annonce légale, immatriculation, marque)', 3000, None, 'Hypothèse ; comptés en charge la première année.')
irow(48, 'imprevus', 'Réserve pour imprévus', '=B49-SUM(B42:B47)', None, 'Solde du budget d’investissement de 115 000 € (partie 4.5).')
irow(49, 'emplois', 'Total des investissements de départ', 115000, None, 'Partie 4.5 : 180 000 € de besoin, dont 65 000 € de trésorerie de sécurité.')
H.cell(49, 1).font = BOLD
section(H, 51, 'Financement', 5)
def frow(r, key, label, v, fmt, src):
    rows[key] = r
    put(H, r, 1, label, font=BLACK); put(H, r, 2, v, fmt)
    s = H.cell(r, 5, src); s.font = Font(name='Arial', size=9); s.alignment = Alignment(wrap_text=True, vertical='top')
frow(52, 'capital', 'Apports des associés (capital)', 30000, EUR, 'Partie 4.5.')
frow(53, 'honneur', 'Prêt d’honneur (apporté par les associés)', 20000, EUR, 'Hauts-de-Seine Initiative, 2 000 à 20 000 € par porteur de projet ; prêt personnel remboursé par l’associé, pas par la société.')
frow(54, 'invest', 'Investisseurs et proches', 37000, EUR, 'Partie 4.5.')
frow(55, 'emprunt', 'Emprunt bancaire', 93000, EUR, 'Partie 4.5.')
frow(56, 'taux', 'Taux annuel de l’emprunt', 0.05, PCT, 'Hypothèse de l’équipe pour un prêt professionnel sur 5 ans.')
frow(57, 'duree', 'Durée de l’emprunt (mois)', 60, INT, 'Partie 4.5.')
frow(58, 'ressources', 'Total des ressources', '=SUM(B52:B55)', EUR, 'Calcul.')
frow(59, 'treso0', 'Trésorerie de départ', '=B58-B49', EUR, 'Calcul : ressources moins investissements.')
section(H, 61, 'Impôt et scénario prudent', 5)
frow(62, 'isr', 'Taux réduit d’impôt sur les sociétés', 0.15, PCT, 'Taux réduit des PME, sous conditions (capital entièrement libéré et détenu à 75 % au moins par des personnes physiques).')
frow(63, 'isp', 'Plafond du taux réduit', 42500, EUR, 'Bénéfice imposé à 15 % jusqu’à 42 500 €.')
frow(64, 'isn', 'Taux normal d’impôt sur les sociétés', 0.25, PCT, 'Au-delà du plafond.')
frow(65, 'baisse', 'Baisse des ventes dans le scénario prudent', 0.20, PCT, 'Hypothèse de l’équipe pour tester la solidité du projet.')
setw(H, {'A': 58, 'B': 14, 'C': 16, 'D': 14, 'E': 70})
H.freeze_panes = 'B5'
for rr in range(5, 66): H.row_dimensions[rr].height = None

# ---------------- Emprunt ----------------
E = wb.create_sheet('Emprunt')
E['A1'] = 'Tableau de remboursement de l’emprunt'; E['A1'].font = TITLE
E['A2'] = 'Mensualités constantes ; les intérêts sont calculés chaque mois sur le capital restant dû.'; E['A2'].font = Font(name='Arial', size=9, italic=True)
E['A3'] = 'Mensualité'; E['A3'].font = BOLD
put(E, 3, 2, "=PMT('Hypothèses'!B56/12,'Hypothèses'!B57,-'Hypothèses'!B55)", EUR2)
header(E, 5, ['Mois', 'Année', 'Capital en début de mois', 'Intérêts', 'Capital remboursé', 'Capital restant dû'])
for m in range(1, 61):
    r = 5 + m
    put(E, r, 1, m, INT, BLACK)
    put(E, r, 2, f'=ROUNDUP(A{r}/12,0)', INT)
    put(E, r, 3, "='Hypothèses'!B55" if m == 1 else f'=F{r-1}', EUR2, GREEN if m == 1 else BLACK)
    put(E, r, 4, f"=C{r}*'Hypothèses'!$B$56/12", EUR2)
    put(E, r, 5, f'=$B$3-D{r}', EUR2)
    put(E, r, 6, f'=C{r}-E{r}', EUR2)
setw(E, {'A': 8, 'B': 8, 'C': 22, 'D': 14, 'E': 18, 'F': 20})
E.freeze_panes = 'A6'

# ---------------- Prévisionnel ----------------
P = wb.create_sheet('Prévisionnel')
P['A1'] = 'Maison Sensa – Compte de résultat, trésorerie et seuil de rentabilité sur 3 ans'; P['A1'].font = TITLE
P['A2'] = 'Toutes les cellules sont des calculs à partir des onglets Hypothèses et Emprunt. Montants HT.'; P['A2'].font = Font(name='Arial', size=9, italic=True)
header(P, 4, ['Poste', 'Année 1', 'Année 2', 'Année 3', 'Calcul et lecture'])
h = lambda key, col='B', abs_=False: f"'Hypothèses'!{'$' if abs_ else ''}{col}{'$' if abs_ else ''}{rows[key]}"
prow = {}
def line(r, key, label, f, fmt=EUR, note='', bold=False, total=False):
    prow[key] = r
    c = put(P, r, 1, label, font=BOLD if bold else BLACK)
    for i, col in enumerate('BCD'):
        v = f(col, i)
        if v is not None:
            cell = put(P, r, i + 2, v, fmt)
            if bold: cell.font = Font(name='Arial', size=10, bold=True)
            if total: cell.fill = TFILL
    if total: P.cell(r, 1).fill = TFILL
    n = P.cell(r, 5, note); n.font = Font(name='Arial', size=9); n.alignment = Alignment(wrap_text=True, vertical='top')
Y = lambda col: {'B': 1, 'C': 2, 'D': 3}[col]
section(P, 5, 'Activité', 5)
line(6, 'at', 'Ateliers réalisés', lambda c, i: f"={h('ateliers', c)}", INT, 'Hypothèses, ligne 12.')
line(7, 'rempl', 'Taux de remplissage de l’atelier', lambda c, i: f"={c}6/{h('capa', 'B', True)}", PCT, 'Ateliers réalisés ÷ capacité annuelle (1 056 créneaux).')
line(8, 'pht', 'Prix de l’atelier HT', lambda c, i: f"={h('prix','B',True)}/(1+{h('tva','B',True)})", EUR2, 'Prix TTC ÷ 1,2.')
section(P, 9, 'Chiffre d’affaires', 5)
line(10, 'caat', 'Ateliers', lambda c, i: f'={c}6*{c}8', note='Ateliers × prix HT.')
line(11, 'cab', 'Ventes en boutique', lambda c, i: f"={h('boutique', c)}", note='Hypothèses, ligne 13.')
line(12, 'cas', 'Soirées entreprises', lambda c, i: f"={h('soirees', c)}*{h('partic','B',True)}*{h('prixp','B',True)}", note='Soirées × participants × prix par participant.')
line(13, 'ca', 'Chiffre d’affaires total HT', lambda c, i: f'=SUM({c}10:{c}12)', bold=True, total=True, note='Somme des trois lignes.')
section(P, 14, 'Coûts variables', 5)
line(15, 'cvat', 'Ateliers', lambda c, i: f"={c}6*{h('cvat','B',True)}", note='Ateliers × 32 €.')
line(16, 'cvb', 'Ventes en boutique', lambda c, i: f"={c}11*{h('cvb1','B',True)}/{h('boutique','B',True)}", note='Même taux de coût qu’en année 1 (8 398 € ÷ 24 791 €, soit 34 %).')
line(17, 'cvs', 'Soirées entreprises', lambda c, i: f"={h('soirees', c)}*{h('partic','B',True)}*{h('cvp','B',True)}", note='Soirées × participants × coût par participant.')
line(18, 'cv', 'Total des coûts variables', lambda c, i: f'=SUM({c}15:{c}17)', bold=True, note='')
line(19, 'mcv', 'Marge sur coûts variables', lambda c, i: f'={c}13-{c}18', bold=True, total=True, note='Ce qui reste pour payer les charges fixes.')
line(20, 'tmcv', 'Taux de marge sur coûts variables', lambda c, i: f'=IF({c}13=0,0,{c}19/{c}13)', PCT, note='Marge ÷ chiffre d’affaires.')
section(P, 21, 'Charges fixes', 5)
line(22, 'idx', 'Indice de prix (inflation)', lambda c, i: '=1' if c == 'B' else f"={chr(ord(c)-1)}22*(1+{h('infl','B',True)})", '0.000', note='+2 % par an à partir de l’année 2.')
line(23, 'cfl', 'Loyer et charges locatives', lambda c, i: f"=({h('loyer','B',True)}+{h('chloc','B',True)})*12*{c}22", note='(1 700 € + 250 €) × 12 mois.')
line(24, 'cfs', 'Salaire chargé du conseiller (temps plein)', lambda c, i: f"={h('smic','B',True)}*(1+{h('patr','B',True)})*12*{c}22", note='SMIC brut × 1,08 × 12 mois.')
line(25, 'cfm', 'Salaire chargé du mi-temps', lambda c, i: f"={h('mitemps', c)}*{h('smic','B',True)}/2*(1+{h('patr','B',True)})*12*{c}22", note='Moitié du SMIC, à partir de l’année 2.')
line(26, 'cfa', 'Rémunération des associés', lambda c, i: f"={h('remun', c)}", note='Aucune au démarrage (choix de l’équipe).')
line(27, 'cfg', 'Services et frais généraux', lambda c, i: f"=SUM({h('compta','B',True)}:{h('formation','B',True).split('!')[1]})*12*{c}22", note='Expert-comptable, assurance, énergie, banque, logiciels, téléphone, entretien, formation (lignes 28 à 35) × 12 mois.')
line(28, 'cfc', 'Communication', lambda c, i: f"={h('comm', c)}", note='Plan de communication (partie 6.3).')
line(29, 'cfe', 'CFE', lambda c, i: f"={h('cfe', c)}", note='')
line(30, 'cf', 'Total des charges fixes', lambda c, i: f'=SUM({c}23:{c}29)', bold=True, total=True, note='')
line(31, 'ebe', 'Excédent brut d’exploitation', lambda c, i: f'={c}19-{c}30', bold=True, note='Ce que l’activité dégage avant amortissements, intérêts et impôt.')
section(P, 32, 'Du résultat d’exploitation au résultat net', 5)
line(33, 'etab', 'Frais d’établissement', lambda c, i: f"={h('etab','B',True)}" if c == 'B' else '=0', note='Comptés en charge la première année.')
amort = "+".join(f"{h(k,'B',True)}/{h(k,'C',True)}" for k in ('travaux', 'mobilier', 'info'))
line(34, 'amort', 'Dotations aux amortissements', lambda c, i: '=' + amort, note='Travaux ÷ 10 ans + mobilier ÷ 5 ans + informatique ÷ 3 ans.')
line(35, 'rex', 'Résultat d’exploitation', lambda c, i: f'={c}31-{c}33-{c}34', bold=True, note='')
line(36, 'int', 'Charges d’intérêts', lambda c, i: f"=SUMIFS(Emprunt!$D$6:$D$65,Emprunt!$B$6:$B$65,{Y(c)})", note='Somme des intérêts de l’année (onglet Emprunt).')
line(37, 'rai', 'Résultat avant impôt', lambda c, i: f'={c}35-{c}36', bold=True, total=True, note='')
line(38, 'defd', 'Déficit reporté en début d’année', lambda c, i: '=0' if c == 'B' else f'={chr(ord(c)-1)}40', note='Une perte se déduit des bénéfices des années suivantes.')
line(39, 'base', 'Bénéfice imposable', lambda c, i: f'=MAX(0,{c}37-{c}38)', note='')
line(40, 'deff', 'Déficit reporté en fin d’année', lambda c, i: f'=MAX(0,{c}38-{c}37)', note='')
line(41, 'is', 'Impôt sur les sociétés', lambda c, i: f"=MIN({c}39,{h('isp','B',True)})*{h('isr','B',True)}+MAX(0,{c}39-{h('isp','B',True)})*{h('isn','B',True)}", note='15 % jusqu’à 42 500 €, 25 % au-delà.')
line(42, 'rn', 'Résultat net', lambda c, i: f'={c}37-{c}41', bold=True, total=True, note='')
section(P, 43, 'Trésorerie (simplifiée, sans décalages de TVA ni de paiement)', 5)
line(44, 'td', 'Trésorerie en début d’année', lambda c, i: f"={h('treso0','B',True)}" if c == 'B' else f'={chr(ord(c)-1)}48', note='Année 1 : ressources − investissements (65 000 €).')
line(45, 'caf', 'Capacité d’autofinancement', lambda c, i: f'={c}42+{c}34+{c}33', note='Résultat net + amortissements + frais d’établissement (déjà payés au départ).')
line(46, 'remb', 'Remboursement du capital de l’emprunt', lambda c, i: f"=SUMIFS(Emprunt!$E$6:$E$65,Emprunt!$B$6:$B$65,{Y(c)})", note='Onglet Emprunt.')
line(47, 'var', 'Variation de trésorerie', lambda c, i: f'={c}45-{c}46', note='')
line(48, 'tf', 'Trésorerie en fin d’année', lambda c, i: f'={c}44+{c}47', bold=True, total=True, note='')
section(P, 49, 'Seuil de rentabilité', 5)
line(50, 'chc', 'Charges à couvrir', lambda c, i: f'={c}30+{c}33+{c}34+{c}36', note='Charges fixes + frais d’établissement + amortissements + intérêts.')
line(51, 'sr', 'Seuil de rentabilité (chiffre d’affaires HT)', lambda c, i: f'=IF({c}20=0,0,{c}50/{c}20)', bold=True, note='Charges à couvrir ÷ taux de marge.')
line(52, 'srm', 'Seuil de rentabilité mensuel', lambda c, i: f'={c}51/12', note='')
line(53, 'ms', 'Marge de sécurité', lambda c, i: f'={c}13-{c}51', note='Chiffre d’affaires − seuil : de combien les ventes peuvent baisser avant de perdre de l’argent.')
line(54, 'ims', 'Indice de sécurité', lambda c, i: f'=IF({c}13=0,0,{c}53/{c}13)', PCT, note='Marge de sécurité ÷ chiffre d’affaires.')
line(55, 'mat', 'Marge par atelier HT', lambda c, i: f"={c}8-{h('cvat','B',True)}", EUR2, note='Prix HT − coût variable.')
line(56, 'ateq', 'Ateliers nécessaires à l’équilibre', lambda c, i: f'=({c}50-({c}19-{c}6*{c}55))/{c}55', INT, note='(Charges à couvrir − marge des autres ventes) ÷ marge par atelier.')
line(57, 'rempeq', 'Remplissage nécessaire à l’équilibre', lambda c, i: f"={c}56/{h('capa','B',True)}", PCT, note='Ateliers nécessaires ÷ 1 056 créneaux.')
section(P, 58, 'Scénario prudent', 5)
line(59, 'rp', 'Résultat avant impôt si les ventes baissent de 20 %', lambda c, i: f"={c}37-{c}19*{h('baisse','B',True)}", bold=True, note='Toutes les marges baissent de 20 %, les charges fixes restent identiques.')
line(60, 'tp', 'Trésorerie en fin d’année 1 dans ce scénario', lambda c, i: f"={c}48-{c}19*{h('baisse','B',True)}" if c == 'B' else None, note='Avant impôt (pas d’impôt en cas de perte).')
setw(P, {'A': 50, 'B': 15, 'C': 15, 'D': 15, 'E': 70})
P.freeze_panes = 'B5'
for ws in (H, P):
    for row in ws.iter_rows(min_row=4, max_row=ws.max_row, max_col=5):
        for c in row: c.border = Border(bottom=thin)
wb.move_sheet('Prévisionnel', offset=-2)
wb.move_sheet('Hypothèses', offset=0)
wb.active = 0
wb.save(OUT)
print('saved', OUT)
