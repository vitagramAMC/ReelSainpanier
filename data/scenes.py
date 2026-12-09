# Scene plans for the SainPanier Reels. "at" values are passages of the narration
# (data/voice_texts.json); tools/build_reel.py turns them into times.

def H(title, pill):
    return {"type": "hook", "title": title, "pill": pill}

def Q(at, question, opts=(), cta="Réponds en commentaire"):
    return {"type": "quiz", "at": at, "question": question,
            "options": [{"text": t, "at": a} for t, a in opts], "ctaAt": cta}

def ST(at, title, pill=None, sub=None, subAt=None, stamp=None):
    d = {"type": "statement", "at": at, "title": title}
    if pill: d["pill"] = pill
    if sub: d["sub"] = sub
    if subAt: d["subAt"] = subAt
    if stamp: d["stamp"] = {"text": stamp[0], "at": stamp[1]}
    return d

def ANS(at, title, sub=None, subAt=None):
    return ST(at, title, pill="LA RÉPONSE", sub=sub, subAt=subAt)

def LIST(at, label, title, items, stamp=None):
    d = {"type": "tip", "at": at, "label": label, "title": title,
         "items": [{"text": t, "at": a} for t, a in items]}
    if stamp: d["stamp"] = {"text": stamp[0], "at": stamp[1]}
    return d

def BN(at, value, unit, sub, dec=0, card=None):
    d = {"type": "bignum", "at": at, "value": value, "unit": unit, "sub": sub, "decimals": dec}
    if card: d["card"] = {"top": card[0], "bottom": card[1], "at": card[2]}
    return d

def BARS(at, title, unit, rows):
    return {"type": "bars", "at": at, "title": title, "unit": unit,
            "rows": [dict(label=r[0], value=r[1], **({"at": r[2]} if len(r) > 2 and r[2] else {}), **({"hot": True} if len(r) > 3 and r[3] else {})) for r in rows]}

def CH(at, count, label, items, extra=None):
    d = {"type": "chips", "at": at, "count": count, "label": label,
         "items": [dict(name=i[1], at=i[2], **({"code": i[0]} if i[0] else {})) for i in items]}
    if extra: d["extra"] = {"text": extra[0], "at": extra[1]}
    return d

def SC(at, ns=None, nova=None, novaAt=None):
    d = {"type": "scores", "at": at}
    if ns: d["ns"] = ns
    if nova: d["nova"] = nova; d["novaAt"] = novaAt
    return d

def CU(at, title, count, cubesAt, note=None, pill=None):
    d = {"type": "cubes", "at": at, "title": title, "count": count, "cubesAt": cubesAt}
    if pill: d["pill"] = pill
    if note: d["note"] = note
    return d

def NU(at, ok, okAt, warn, warnAt, title=None):
    d = {"type": "nuance", "at": at, "ok": ok, "okAt": okAt, "warn": warn, "warnAt": warnAt}
    if title: d["title"] = title
    return d

def ALT(at, title, lines, stats=()):
    return {"type": "alt", "at": at, "title": title, "lines": list(lines),
            "stats": [{"text": t, "at": a} for t, a in stats]}

def ING(at, word, wordAt, label="INGRÉDIENT N°1"):
    return {"type": "ing1", "at": at, "word": word, "wordAt": wordAt, "label": label, "strikes": []}

N123 = [("1", "Un, deux"), ("2", "deux ou"), ("3", "ou trois")]

TIPS = {
    "ordre": LIST("Et retiens cette astuce", "💡 L'ASTUCE", "L'ORDRE DES INGRÉDIENTS",
                  [("1er = LE PLUS PRÉSENT", "du plus présent"), ("DERNIER = LE MOINS PRÉSENT", "au moins présent"),
                   ("SUCRE DANS LE TOP 3 ?", "Si le sucre arrive")], stamp=("= PRODUIT SUCRÉ", "c'est un produit sucré")),
    "sucres": LIST("Et retiens cette astuce", "💡 L'ASTUCE", "LES SUCRES CACHÉS",
                   [("SIROP DE GLUCOSE", "Sirop de glucose"), ("DEXTROSE", "dextrose"), ("FRUCTOSE", "fructose, malto"),
                    ("MALTODEXTRINE", "maltodextrine")], stamp=("= DU SUCRE", "ce sont tous des sucres")),
    "portion": LIST("Et retiens cette astuce", "💡 L'ASTUCE", "COMPARE POUR 100 g",
                    [("POUR 100 g : OUI", "pour cent grammes"), ("PAR PORTION : NON", "jamais pour une portion"),
                     ("LA PORTION = CHOIX DE LA MARQUE", "c'est la marque")], stamp=("SOUVENT TROP PETITE", "souvent plus petite")),
    "nutriscore": LIST("Et retiens cette astuce", "💡 L'ASTUCE", "LE NUTRI-SCORE COMPARE UN RAYON",
                       [("BONNE NOTE = MIEUX QUE LE RAYON", "mieux que les autres")], stamp=("≠ FORCÉMENT SAIN", "pas forcément sain")),
    "nova": LIST("Et retiens cette astuce", "💡 L'ASTUCE", "NOVA = LA TRANSFORMATION",
                 [("PAS LES CALORIES", "ne regarde pas les calories"), ("NOVA 4 =", "Un produit NOVA quatre"),
                  ("ARÔMES", "cuisine : arômes"), ("AMIDONS MODIFIÉS", "amidons modifiés"), ("ADDITIFS", "modifiés, additifs")]),
    "codes_e": LIST("Et retiens cette astuce", "💡 L'ASTUCE", "CODES E = ADDITIFS",
                    [("PAS TOUS DANGEREUX", "Tous ne sont pas dangereux"), ("LISTE LONGUE = TRANSFORMÉ", "plus la liste est longue")],
                    stamp=("MOINS DE E = BON SIGNE", "Moins de codes E")),
    "marketing": LIST("Et retiens cette astuce", "💡 L'ASTUCE", "RETOURNE LE PAQUET",
                      [("DEVANT : LA PUB", "le devant du paquet"), ("DOS : LES INGRÉDIENTS", "Le dos du paquet"),
                       ("+ LE TABLEAU NUTRITIONNEL", "tableau nutritionnel")], stamp=("ÇA, C'EST LA LOI", "ce que la loi oblige")),
    "eau": LIST("Et retiens cette astuce", "💡 L'ASTUCE", "LIS LES MINÉRAUX (mg/L)",
                [("CALCIUM · MAGNÉSIUM", "regarde le calcium"), ("SODIUM · NITRATES", "le sodium et les nitrates"),
                 ("SODIUM < 20 : PAUVRE EN SEL", "Moins de vingt de sodium"), ("CALCIUM > 150 : CALCIQUE", "Plus de cent cinquante")]),
}

S = {}
S[2] = [H("UNE MARQUE, PLUSIEURS EAUX", "CRISTALINE"),
        ST("Cristaline, c'est une eau de source", "+ DE 20 SOURCES", pill="1 MARQUE", sub="LA COMPOSITION CHANGE", subAt="la composition change"),
        BARS("Sur cette fiche", "SUR CETTE FICHE (PAR LITRE)", "mg", [("CALCIUM", 39, "trente-neuf"), ("MAGNÉSIUM", 25, "vingt-cinq"), ("SODIUM", 19, "dix-neuf"), ("NITRATES", 1, "un milligramme de nitrates")]),
        Q("À ton avis", "COMMENT SAVOIR DE QUELLE SOURCE VIENT TA BOUTEILLE ?"),
        ANS("La réponse", "C'EST ÉCRIT SUR L'ÉTIQUETTE", sub="À CÔTÉ DU TABLEAU DES MINÉRAUX", subAt="juste à côté"),
        NU("Ce n'est pas une mauvaise eau", "PAS UNE MAUVAISE EAU", "Ce n'est pas une mauvaise", "RÉGIME SANS SEL, BIBERONS : LIS LA SOURCE", "si tu suis", title="ALORS ?"),
        ST("L'astuce : choisis", "TOUJOURS LA MÊME SOURCE", pill="LE BON RÉFLEXE", sub="VÉRIFIE SES CHIFFRES UNE FOIS", subAt="vérifie ses chiffres")]
S[3] = [H("ZÉRO SUCRE ≠ ZÉRO SOUCI", "COCA-COLA SANS SUCRES"),
        CH("Dans un Coca-Cola sans sucres", 6, "ADDITIFS", [(None, "Colorant caramel", "colorant caramel"), (None, "Acide phosphorique", "acide phosphorique"), (None, "Correcteur d'acidité", "correcteur"), (None, "Aspartame", "aspartame"), (None, "Acésulfame K", "acésulfame"), (None, "Stévia", "stévia")]),
        Q("À ton avis", "COMBIEN D'ÉDULCORANTS DANS UNE CANETTE ?", N123),
        ANS("C'est trois", "3 ÉDULCORANTS", sub="ASPARTAME · ACÉSULFAME K · STÉVIA"),
        ST("Pour l'aspartame", "CANCÉROGÈNE POSSIBLE (CIRC, 2023)", pill="ASPARTAME", sub="DOSE JOURNALIÈRE ADMISSIBLE MAINTENUE", subAt="tout en gardant"),
        ST("Et l'acide phosphorique", "ATTAQUE L'ÉMAIL DES DENTS", pill="ACIDE PHOSPHORIQUE"),
        NU("Une canette de temps en temps", "DE TEMPS EN TEMPS : PAS UN DRAME", "Une canette", "TOUS LES JOURS : CHANGE", "Mais si tu en bois", title="ON ARRÊTE TOUT ?"),
        ALT("essaie une eau pétillante", "EAU PÉTILLANTE", ["+ un trait de citron pressé"], [("LES BULLES", "les bulles"), ("0 ADDITIF", "sans aucun additif")])]
S[4] = [H("NUTRI-SCORE B… MAIS ?", "CHOCAPIC"),
        SC("Bonne nouvelle ?", ns="B"),
        ST("Le Nutri-Score profite", "GRÂCE AU BLÉ COMPLET", pill="POURQUOI B ?"),
        LIST("Mais regarde le reste", "MAIS…", "REGARDE LE RESTE", [("≈ 20 g DE SUCRE / 100 g", "presque vingt"), ("SIROP DE GLUCOSE", "sirop de glucose"), ("ULTRA-TRANSFORMÉ", "ultra-transformé")]),
        Q("À ton avis", "LA PORTION PRÉVUE PAR LA MARQUE ?", [("30 g", "Trente,"), ("60 g", "soixante"), ("90 g", "quatre-vingt-dix")]),
        ANS("C'est trente grammes", "30 g", sub="PÈSE TON BOL UN MATIN", subAt="Pèse ton bol"),
        ST("Le Nutri-Score compare", "NUTRI-SCORE ≠ SAIN", pill="À RETENIR", sub="IL COMPARE UN MÊME RAYON"),
        ALT("L'alternative", "FLOCONS D'AVOINE", ["+ 1 cuillère de cacao non sucré"], [("≈ 1 g DE SUCRE / 100 g", "Environ un gramme"), ("NUTRI-SCORE A", "Nutri-Score A"), ("1 SEUL INGRÉDIENT", "un seul ingrédient")])]
S[5] = [H("UNE DANETTE = ? SUCRES", "DANETTE CHOCOLAT"),
        Q("Combien de morceaux", "COMBIEN DE MORCEAUX DE SUCRE DANS UN POT ?", [("2", "Deux,"), ("3", "trois ou"), ("4", "ou quatre")]),
        CU("La réponse", "PLUS DE 4 MORCEAUX", 4, "plus de quatre", note="1 POT (125 g) ≈ 22 g DE SUCRE"),
        BN("Dix-sept virgule cinq", 17.5, "g", "DE SUCRE POUR 100 g", dec=1),
        CH("Et ce n'est pas tout", 2, "ADDITIFS", [(None, "Amidon transformé", "amidon transformé"), ("E407", "Carraghénanes", "carraghénanes")], extra=("FAIT DÉBAT", "fait débat")),
        BN("Le chocolat, lui", 2.2, "%", "DE CHOCOLAT", dec=1),
        ST("Résultat", "ULTRA-TRANSFORMÉ", pill="RÉSULTAT"),
        NU("Une Danette, c'est un dessert", "UN DESSERT : OUI", "c'est un dessert", "PAS UN LAITAGE DU QUOTIDIEN", "pas un laitage", title="ALORS ?"),
        ALT("Pour tous les jours", "YAOURT NATURE", ["+ cacao non sucré", "+ un peu de miel"], [("≈ 2× MOINS DE SUCRE", "Environ deux fois"), ("0 ADDITIF", "aucun additif")])]
S[6] = [BN(None, 18, "g", "DE SEL POUR 100 g"),
        ST("C'est la sauce", "DANS TOUS LES BOUILLONS", pill="ARÔME MAGGI"),
        Q("Selon toi", "SON 1er INGRÉDIENT ?", [("SOJA", "le soja"), ("SEL", "le sel"), ("ARÔMES", "ou des arômes")], cta="Dis-le en commentaire"),
        ANS("Réponse : des arômes", "DES ARÔMES", sub="À BASE DE PROTÉINES DE BLÉ", subAt="faits à partir"),
        CH("Ensuite, deux exhausteurs", 2, "EXHAUSTEURS DE GOÛT", [("E621", "Glutamate", "E621"), ("E631", "Inosinate", "E631")], extra=("POUR QU'ON EN VEUILLE PLUS", "pour qu'on en veuille")),
        ST("Une cuillère à café", "≈ 1/5 DU SEL DE LA JOURNÉE", pill="1 CUILLÈRE À CAFÉ"),
        ST("Quelques gouttes", "QUELQUES GOUTTES ? PAS UN DRAME"),
        ALT("L'alternative", "TAMARI", ["Sauce soja fermentée", "Eau, soja, riz, sel"], [("PAS MOINS SALÉ", "Elle n'est pas moins salée"), ("4 INGRÉDIENTS", "que quatre ingrédients"), ("0 EXHAUSTEUR", "Zéro exhausteur")])]
S[7] = [H("18 % DE BŒUF", "BOLOGNAISE PUR BŒUF PANZANI"),
        BN("Dans ce pot Panzani", 18, "%", "DE VIANDE DANS LE POT"),
        LIST("Le reste ?", "LE RESTE ?", "LE RESTE DU POT", [("TOMATES, CAROTTES, OIGNONS", "Des tomates"), ("SUCRE AJOUTÉ", "sucre ajouté"), ("AMIDON TRANSFORMÉ", "amidon transformé"), ("ARÔMES", "et des arômes")]),
        Q("À ton avis", "LA PART DE VIANDE DANS LE POT ?", [("18 %", "Dix-huit,"), ("30 %", "trente"), ("50 %", "cinquante")]),
        ANS("C'est dix-huit", "18 %"),
        ST("Avec l'amidon transformé", "ULTRA-TRANSFORMÉE", pill="AMIDON + ARÔMES"),
        NU("Ce n'est pas le pire", "PAS LE PIRE DU RAYON", "Ce n'est pas le pire", "PAS LA SAUCE DE MAMIE", "pas la sauce de mamie", title="LE PIRE ?"),
        ALT("L'astuce : une sauce tomate", "SAUCE TOMATE BARILLA PROVENÇALE", ["+ ta propre viande hachée"], [("NUTRI-SCORE A", "Nutri-Score A"), ("0 ADDITIF", "sans additif"), ("TU CHOISIS LE BŒUF", "Tu contrôles")])]
S[8] = [H("7 % D'ARÔME", "THÉ VERT MENTHE TWININGS"),
        BARS("Dans ce sachet", "DANS LE SACHET", "%", [("THÉ VERT", 73, "soixante-treize"), ("MENTHE", 20, "vingt pour cent de feuilles"), ("ARÔME MENTHE", 7, "sept pour cent", True)]),
        Q("À ton avis", "POURQUOI DE L'ARÔME S'IL Y A DÉJÀ DE LA MENTHE ?"),
        ANS("La réponse", "UN GOÛT PLUS FORT, TOUJOURS IDENTIQUE", sub="QUELLE QUE SOIT LA RÉCOLTE", subAt="quelle que soit"),
        ST("Et c'est cet arôme", "ULTRA-TRANSFORMÉ", pill="À CAUSE DE L'ARÔME"),
        ST("Pas de panique", "SANS SUCRE, SANS CALORIE", pill="PAS DE PANIQUE", sub="BIEN MEILLEUR QU'UN SODA", subAt="bien meilleur"),
        ALT("Mais si tu veux un thé", "100 % NATUREL", ["Thé vert nature", "+ feuilles de menthe fraîche"], [("2 INGRÉDIENTS", "tient en deux mots")])]
S[9] = [H("VOLVIC : TRÈS PEU MINÉRALISÉE ?", "EAU VOLVIC"),
        BARS("Par litre", "PAR LITRE", "mg", [("CALCIUM", 12, "douze milligrammes"), ("MAGNÉSIUM", 8, "huit de magnésium"), ("SODIUM", 12, "douze de sodium"), ("NITRATES", 7, "sept milligrammes")]),
        ST("C'est une eau peu minéralisée", "EAU PEU MINÉRALISÉE", pill="VOLCANS D'AUVERGNE"),
        Q("À ton avis", "SODIUM MAX. POUR « PAUVRE EN SEL » ?", [("20 mg/L", "Vingt,"), ("50 mg/L", "cinquante"), ("100 mg/L", "cent milligrammes")]),
        ANS("C'est vingt", "20 mg/L", sub="VOLVIC (12) EST EN DESSOUS", subAt="Volvic est donc"),
        NU("Son point fort", "POINT FORT : LA SILICE", "Son point fort", "POINT FAIBLE : PEU DE CALCIUM", "Son point faible", title="VOLVIC"),
        ST("Si tu manques de calcium", "CHANGE D'EAU DE TEMPS EN TEMPS", pill="LE BON RÉFLEXE", sub="ALTERNE AVEC UNE EAU PLUS RICHE", subAt="alterne avec")]
S[10] = [H("26 % DE SUCRE", "TRÉSOR KELLOGG'S"),
         ST("Dans les Trésor", "SUCRE + HUILES (DONT PALME)", pill="LE FOURRAGE", sub="SEULEMENT 3,5 % DE CHOCOLAT", subAt="avec seulement"),
         Q("À ton avis", "COMBIEN DE GRAS POUR 100 g ?", [("5 g", "Cinq,"), ("10 g", "dix ou"), ("14 g", "quatorze ?")]),
         ANS("C'est quatorze", "14 g DE GRAS"),
         SC("Ajoute quatre additifs", ns="E", nova=4, novaAt="ultra-transformé"),
         ST("Au petit-déjeuner", "PLUS PROCHE D'UN BISCUIT QUE DE CÉRÉALES"),
         ALT("Les Fourrées de Funkie", "FUNKIE LES FOURRÉES", ["Beurre de cacahuète & cacao"], [("2× MOINS DE SUCRE", "deux fois moins"), ("0 ADDITIF", "aucun additif"), ("NUTRI-SCORE B", "Nutri-Score B")])]
S[11] = [H("PAS QU'UN YAOURT", "ACTIVIA CÉRÉALES"),
         LIST("Dans Activia Céréales", "DANS LE POT", "AUSSI DANS LE POT", [("SUCRE", "aussi du sucre"), ("AMIDON MODIFIÉ", "amidon modifié"), ("ARÔMES", "des arômes")]),
         BN("Quatorze grammes", 14, "g", "DE SUCRES POUR 100 g"),
         Q("À ton avis", "COMBIEN DE MORCEAUX DE SUCRE DANS UN POT DE 125 g ?", N123),
         CU("Environ trois et demi", "≈ 3,5 MORCEAUX", 3, "Environ trois", note="UNE BONNE PARTIE AJOUTÉE"),
         ST("Résultat", "ULTRA-TRANSFORMÉ", pill="RÉSULTAT"),
         ST("Les ferments, eux", "LES FERMENTS : GARDE-LES", sub="SANS LE RESTE", subAt="mais sans le reste"),
         ALT("Prends un Activia nature", "ACTIVIA NATURE", ["+ 1 cuillère de flocons d'avoine"], [("4 g DE SUCRES (DU LAIT)", "seulement quatre"), ("NON TRANSFORMÉ", "classé non transformé"), ("RIEN DE CACHÉ", "rien de caché")])]
S[12] = [H("3 INGRÉDIENTS… NUTRI-SCORE D", "CHIPS LAY'S PAYSANNE"),
         LIST("Pommes de terre, huile, sel", "LA LISTE", "3 INGRÉDIENTS", [("POMMES DE TERRE", "Pommes de terre"), ("HUILE", "huile, sel"), ("SEL", "sel. Et")]),
         SC("Et pourtant", ns="D"),
         Q("À ton avis", "COMBIEN DE GRAS POUR 100 g ?", [("10 g", "Dix,"), ("20 g", "vingt ou"), ("30 g", "trente grammes")]),
         ANS("C'est trente grammes", "30 g DE GRAS", sub="+ 1,3 g DE SEL", subAt="Ajoute un virgule"),
         ST("Le problème n'est pas", "LE PROBLÈME : LA QUANTITÉ", pill="LA LISTE EST PROPRE", sub="UN PAQUET OUVERT PART VITE", subAt="un paquet ouvert"),
         ALT("Si tu veux un peu mieux", "BRETS LA PAYSANNE", ["Pommes de terre, tournesol, sel de Guérande"], [("UN PEU MOINS DE SEL", "un peu moins de sel"), ("NUTRI-SCORE C", "Nutri-Score C"), ("TA PORTION DANS UN BOL", "verse ta portion")])]
S[13] = [H("SEL : PRESQUE TA JOURNÉE", "PIZZA BUITONI BOLOGNAISE"),
         BARS("Dans cette Buitoni", "DANS LA PIZZA", "%", [("FARINE", 31, "trente et un"), ("BŒUF", 8.6, "huit virgule six"), ("MOZZARELLA", 2.7, "deux virgule sept")]),
         Q("À ton avis", "COMBIEN DE SEL DANS LA PIZZA ENTIÈRE ?", [("1 g", "Un, deux"), ("2 g", "deux ou"), ("≈ 4 g", "presque quatre")]),
         ANS("Presque quatre grammes. L'Organisation", "≈ 4 g DE SEL", sub="L'OMS CONSEILLE MOINS DE 5 g PAR JOUR", subAt="L'Organisation mondiale"),
         ST("Ajoute un amidon modifié", "ULTRA-TRANSFORMÉ", pill="+ AMIDON MODIFIÉ"),
         ALT("Mais fais-la toi-même", "PIZZA MAISON EN 10 MIN", ["Pâte + sauce tomate + mozzarella"], [("TU CHOISIS LE SEL", "Tu choisis le sel")])]
S[14] = [H("2 EXHAUSTEURS DE GOÛT", "CHEETOS CRISPY BALL"),
         CH("Le glutamate", 2, "EXHAUSTEURS", [("E621", "Glutamate", "Le glutamate"), ("E631", "Inosinate disodique", "inosinate")], extra=("DUR DE S'ARRÊTER", "du mal à s'arrêter")),
         Q("À ton avis", "COMBIEN DE GRAS POUR 100 g ?", [("10 g", "Dix,"), ("20 g", "vingt ou"), ("28 g", "vingt-huit grammes ?")]),
         ANS("C'est vingt-huit", "28 g DE GRAS", sub="+ 1,7 g DE SEL, COLORANT, ARÔMES", subAt="Ajoute un virgule"),
         SC("Nutri-Score D", ns="D", nova=4, novaAt="produit ultra-transformé"),
         ALT("Pour l'apéro", "POP-CORN MAISON", ["Maïs à éclater + filet d'huile + pincée de sel"], [("3 INGRÉDIENTS", "Trois ingrédients"), ("TU CHOISIS LE SEL", "tu choisis")])]
S[15] = [H("0,12 % DE THÉ", "LIPTON ICE TEA PÊCHE"),
         BN("Sur la liste", 0.12, "%", "D'EXTRAIT DE THÉ NOIR", dec=2),
         Q("Et le jus de pêche", "ET LE JUS DE PÊCHE ?", [("1 %", "Un pour cent"), ("5 %", "cinq pour cent"), ("0,1 %", "ou zéro virgule")]),
         ANS("C'est zéro virgule un", "0,1 % DE PÊCHE"),
         LIST("Le reste :", "LE RESTE", "LE RESTE", [("EAU, SUCRE, FRUCTOSE", "de l'eau"), ("ACIDIFIANTS, ARÔMES", "des acidifiants"), ("+ STÉVIA (ÉDULCORANT)", "la stévia")], stamp=("SUCRE + ÉDULCORANT", "Sucre et édulcorant")),
         ST("Au total", "5 ADDITIFS", sub="ULTRA-TRANSFORMÉ", subAt="ultra-transformé"),
         ALT("Si tu aimes le thé glacé", "THÉ GLACÉ MAISON", ["Thé noir infusé à froid toute la nuit", "+ tranches de pêche"], [("DU VRAI THÉ", "Du vrai thé"), ("TU CHOISIS LE SUCRE", "tu choisis le sucre")])]
S[16] = [H("15 % DE SUCRE", "SPECIAL K NATURE"),
         LIST("Dans Special K nature", "LA LISTE", "LE SUCRE EN 3e", [("3e : SUCRE", "le sucre arrive"), ("APRÈS LE RIZ", "après le riz"), ("ET LE BLÉ COMPLET", "blé complet")]),
         ST("Bonne nouvelle", "AUCUN ADDITIF", pill="BONNE NOUVELLE"),
         Q("Mais à ton avis", "COMBIEN DE SEL POUR 100 g ?", [("0,1 g", "Zéro virgule un"), ("0,5 g", "zéro virgule cinq"), ("1 g", "ou un gramme")]),
         ANS("C'est un gramme", "1 g DE SEL", sub="AUTANT QUE CERTAINES CHIPS", subAt="Autant que"),
         SC("Nutri-Score C", ns="C"),
         ST("Ce n'est pas un mauvais produit", "PAS L'ALIMENT MINCEUR QU'ON IMAGINE"),
         ALT("L'alternative", "WEETABIX", ["+ fruits rouges"], [("4,2 g DE SUCRE", "Quatre virgule deux"), ("95 % BLÉ COMPLET", "quatre-vingt-quinze"), ("NUTRI-SCORE A", "Nutri-Score A")])]
S[17] = [H("4 ADDITIFS POUR ENFANTS", "DANONINO AUX FRUITS"),
         LIST("Du lait, du sucre", "LA LISTE", "LIS BIEN LA LISTE", [("LAIT, SUCRE, CRÈME", "Du lait"), ("6 % DE FRUITS", "six pour cent"), ("+ ÉPAISSISSANTS", "des épaississants")]),
         CH("Deux amidons transformés", 4, "ADDITIFS", [(None, "Amidons transformés ×2", "Deux amidons"), ("E412", "Gomme de guar", "gomme de guar"), ("E330", "Acide citrique", "acide citrique")]),
         Q("À ton avis", "COMBIEN D'ADDITIFS DANS CE PETIT POT ?", [("2", "Deux, trois"), ("3", "trois ou"), ("4", "ou quatre")]),
         ANS("C'est quatre", "4 ADDITIFS"),
         CU("Et un pot de cinquante", "1 POT (50 g) = 6 g DE SUCRES", 1, "plus d'un morceau", note="DONT UNE BONNE PARTIE AJOUTÉE", pill="EN SUCRE"),
         ST("Résultat", "ULTRA-TRANSFORMÉ", pill="RÉSULTAT"),
         ST("Le calcium", "LE CALCIUM VIENT DU LAIT", sub="GARDE LE LAIT, LAISSE LE RESTE", subAt="Alors garde"),
         ALT("Un skyr", "SKYR OU FROMAGE BLANC NATURE", ["+ fruits frais écrasés"], [("NUTRI-SCORE A", "Nutri-Score A"), ("0 ADDITIF", "aucun additif")])]
S[18] = [BN(None, 54, "g", "DE GRAS POUR 100 g"),
         ST("Mais attention", "PAS FORCÉMENT UNE MAUVAISE NOUVELLE", pill="MAIS ATTENTION"),
         LIST("Les cacahuètes sont naturellement", "LA LISTE", "BONNES GRAISSES, LISTE COURTE", [("CACAHUÈTES", "cacahuètes, huile"), ("HUILE DE TOURNESOL", "huile de tournesol"), ("SEL", "sel. Le vrai")]),
         Q("Le vrai problème", "LE VRAI PROBLÈME ?", [("LE GRAS", "le gras"), ("LE SEL", "le sel, ou"), ("LA QUANTITÉ", "ou la quantité")]),
         ANS("C'est surtout la quantité", "LA QUANTITÉ… ET LE SEL", sub="1 g DE SEL POUR 100 g", subAt="Un gramme de sel"),
         SC("Nutri-Score C", ns="C"),
         ALT("Le bon réflexe", "BÉNÉNUTS NON SALÉES", ["Mêmes cacahuètes, zéro sel ajouté"], [("NUTRI-SCORE A", "Nutri-Score A"), ("UNE PETITE POIGNÉE", "une petite poignée")])]
S[19] = [H("VÉGÉTAL ≠ NATUREL", "KNACKI VEGGIE"),
         ING("Dans les Knacki Veggie", "EAU", "c'est l'eau"),
         LIST("Ensuite, de l'huile", "ENSUITE", "ENSUITE", [("HUILE DE COLZA", "huile de colza"), ("GLUTEN DE BLÉ", "gluten"), ("BLANC D'ŒUF EN POUDRE", "blanc d'œuf")]),
         LIST("Et une longue série", "+ ADDITIFS", "UNE LONGUE SÉRIE", [("CONSERVATEURS", "conservateurs"), ("GÉLIFIANTS", "gélifiants"), ("ÉPAISSISSANTS", "épaississants"), ("COLORANT", "colorant.")]),
         Q("À ton avis", "COMBIEN D'ADDITIFS EN TOUT ?", [("3", "Trois,"), ("5", "cinq ou"), ("7", "ou sept")]),
         ANS("C'est sept", "7 ADDITIFS", sub="ULTRA-TRANSFORMÉ", subAt="Produit ultra"),
         NU("Remplacer la viande", "BONNE IDÉE", "c'est une bonne idée", "PAS PAR UNE SAUCISSE DE LABO", "Mais pas forcément", title="REMPLACER LA VIANDE ?"),
         ALT("Si tu veux une saucisse", "MERGUEZ AU BLÉ EVERNAT", ["Seitan, tournesol, tomates, épices"], [("0 ADDITIF", "Aucun additif"), ("NUTRI-SCORE A", "Nutri-Score A"), ("OU LENTILLES & POIS CHICHES", "des lentilles")])]
S[20] = [H("LE PIRE VS LE MEILLEUR", "CÉRÉALES DU PETIT-DÉJ"),
         BARS("En bas du classement", "SUCRE POUR 100 g", "g", [("FROSTIES", 37, "trente-sept", True), ("MIEL POPS", 22, "Miel Pops")]),
         Q("À ton avis", "COMBIEN DE SUCRE DANS LES WEETABIX ?", [("4 g", "Quatre,"), ("12 g", "douze ou"), ("20 g", "vingt grammes")]),
         ANS("C'est quatre virgule deux", "4,2 g", sub="95 % BLÉ COMPLET · NUTRI-SCORE A", subAt="Quatre-vingt-quinze"),
         ST("Et en tête du classement", "FLOCONS D'AVOINE", pill="N°1 DU CLASSEMENT", sub="1 INGRÉDIENT · 1 g DE SUCRE · NON TRANSFORMÉS", subAt="Un seul ingrédient"),
         BARS("Entre les Frosties", "+ DE 30× PLUS DE SUCRE", "g", [("FROSTIES", 37, None, True), ("MIEL POPS", 22), ("WEETABIX", 4.2), ("FLOCONS D'AVOINE", 1.1)]),
         ALT("Le meilleur bol", "LE MEILLEUR BOL", ["Flocons d'avoine + lait + fruits"])]
S[21] = [H("10 % D'ORANGE", "ORANGINA"),
         Q("À ton avis", "COMBIEN DE JUS D'ORANGE DANS LA BOUTEILLE ?", [("10 %", "Dix,"), ("30 %", "trente ou"), ("50 %", "cinquante")]),
         ANS("C'est dix pour cent", "10 % DE JUS D'ORANGE", sub="12 % D'AGRUMES, À BASE DE CONCENTRÉS", subAt="Douze pour cent"),
         LIST("Le reste, c'est", "LE RESTE", "LE RESTE", [("EAU GAZEUSE", "eau gazeuse"), ("SUCRE", "du sucre"), ("UN PEU DE PULPE", "un peu de pulpe")]),
         NU("Bonne nouvelle", "AUCUN ADDITIF", "aucun additif", "≈ 9 g DE SUCRE / 100 ml", "Mauvaise nouvelle", title="LE BILAN"),
         CU("Une canette de trente-trois", "1 CANETTE (33 cl)", 6, "près de six", note="≈ 6 MORCEAUX DE SUCRE", pill="EN SUCRE"),
         SC("Nutri-Score E", ns="E"),
         ALT("Si tu veux des bulles", "JUS D'ORANGE PRESSÉ", ["+ eau pétillante"], [("PLUS DE VRAI FRUIT", "Plus de vrai fruit"), ("TU CHOISIS LA DOSE", "tu choisis la dose")])]
S[22] = [BN(None, 80, "mg", "DE CALCIUM PAR LITRE"),
         ST("Évian est l'une", "FAIBLEMENT MINÉRALISÉE", pill="ÉVIAN", sub="SELON LA RÉGLEMENTATION", subAt="Selon la réglementation"),
         BARS("Par litre, on trouve", "PAR LITRE", "mg", [("CALCIUM", 80), ("MAGNÉSIUM", 26, "vingt-six"), ("SODIUM", 6.5, "six virgule cinq"), ("NITRATES", 3.8, "trois virgule huit")]),
         Q("À ton avis", "CALCIUM MIN. POUR UNE EAU « CALCIQUE » ?", [("50 mg/L", "Cinquante,"), ("150 mg/L", "cent cinquante ou"), ("500 mg/L", "cinq cents")]),
         ANS("C'est cent cinquante", "150 mg/L", sub="ÉVIAN N'EST PAS CALCIQUE", subAt="Évian n'est donc"),
         ST("Peu de sodium", "ÉQUILIBRÉE POUR TOUS LES JOURS", pill="PEU DE SODIUM, PEU DE NITRATES"),
         ST("Pour les biberons", "VÉRIFIE LA MENTION", pill="BIBERONS", sub="« CONVIENT À LA PRÉPARATION DES ALIMENTS DES NOURRISSONS »", subAt="convient à la")]
S[23] = [H("2 MORCEAUX DE SUCRE", "ACTIMEL ORIGINAL"),
         ING("Le troisième ingrédient", "SUCRE", "c'est le sucre", label="INGRÉDIENT N°3"),
         BN("Dix virgule huit", 10.8, "g", "DE SUCRE POUR 100 g", dec=1),
         Q("À ton avis", "COMBIEN DE MORCEAUX DE SUCRE DANS UNE BOUTEILLE ?", N123),
         CU("Plus de deux", "PLUS DE 2 MORCEAUX", 2, "Plus de deux", note="POUR UN GESTE SANTÉ…"),
         ST("Et l'allégation", "GRÂCE AUX VITAMINES B6 ET D", pill="DÉFENSES IMMUNITAIRES ?", sub="PAS AUX FERMENTS", subAt="pas sur les ferments"),
         SC("Nutri-Score E", ns="E", nova=4, novaAt="produit ultra"),
         ALT("Les ferments, eux", "YAOURT NATURE", ["Activia nature, par exemple"], [("4 g DE SUCRES (DU LAIT)", "quatre grammes"), ("NON TRANSFORMÉ", "non transformé"), ("LES FERMENTS, SANS LE SUCRE", "Les ferments, sans")])]
S[24] = [H("ROUGE… GRÂCE À UN INSECTE", "FRAISES TAGADA"),
         ST("Sur la liste, on lit", "EXTRAIT DE COCHENILLE", pill="« CARMINS »", sub="UN PETIT INSECTE", subAt="un petit insecte"),
         LIST("À côté", "COLORANTS", "AUSSI", [("CURCUMINE", "curcumine"), ("CAROTÈNES", "carotènes")]),
         Q("À ton avis", "COMBIEN DE SUCRE POUR 100 g ?", [("50 g", "Cinquante,"), ("60 g", "soixante ou"), ("74 g", "soixante-quatorze grammes ?")]),
         BN("C'est soixante-quatorze", 74, "g", "DE SUCRE POUR 100 g"),
         LIST("Sucre, sirop de glucose", "LA LISTE", "SANS FRAISE", [("SUCRE", "Sucre, sirop"), ("SIROP DE GLUCOSE", "sirop de glucose"), ("GÉLATINE ANIMALE", "gélatine"), ("0 FRAISE, 1 ARÔME", "Pas une seule fraise")]),
         SC("Nutri-Score E", ns="E", nova=4, novaAt="ultra-transformé"),
         ALT("Un bonbon reste", "ENVIE DE SUCRÉ ?", ["Fraises fraîches en saison", "ou quelques abricots secs"], [("DES FIBRES, DE VRAIS FRUITS", "avec des fibres")])]
S[25] = [H("NITRITE OU PAS ?", "JAMBON SUPÉRIEUR FLEURY MICHON"),
         CH("Regarde la fin", 2, "EN FIN DE LISTE", [("E301", "Ascorbate de sodium", "ascorbate"), ("E250", "Nitrite de sodium", "nitrite de sodium")]),
         Q("À ton avis", "À QUOI SERT LE NITRITE ?", [("LA CONSERVATION", "À la conservation"), ("LA COULEUR ROSE", "la couleur rose"), ("LES DEUX", "ou les deux")]),
         ANS("Les deux. Sans nitrite", "LES DEUX", sub="SANS NITRITE, LE JAMBON SERAIT GRIS", subAt="Sans nitrite"),
         ST("Le problème", "NITRITES : LIEN AVEC LE CANCER COLORECTAL CONFIRMÉ", pill="ANSES, 2022", sub="RÉDUIRE L'EXPOSITION", subAt="recommande"),
         ALT("La bonne nouvelle", "LE SUPÉRIEUR SANS NITRITE", ["Fleury Michon", "Vinaigre et bouillons de légumes"], [("MÊME RAYON, MÊME MARQUE", "Même rayon")])]
S[26] = [BN(None, 94.5, "%", "DE SUCRE", dec=1),
         ST("Un Tic Tac", "PRESQUE DU SUCRE PUR", pill="TIC TAC MENTHE"),
         LIST("Le premier ingrédient", "LA LISTE", "3 SUCRES EN TÊTE", [("1. SUCRE", "le sucre. Ensuite"), ("2. MALTODEXTRINE", "maltodextrine"), ("3. FRUCTOSE", "fructose")]),
         Q("À ton avis", "POURQUOI « MOINS DE 2 CALORIES » PAR PASTILLE ?"),
         ANS("Parce qu'une pastille", "1 PASTILLE < 0,5 g", sub="PERSONNE N'EN MANGE UNE SEULE", subAt="personne n'en"),
         CH("Ajoute trois additifs", 3, "ADDITIFS", [("E903", "Cire de carnauba", "cire de carnauba")]),
         SC("Nutri-Score E", ns="E"),
         ALT("Si tu veux de la fraîcheur", "RICOLA MENTHE SANS SUCRE", ["À l'isomalt et aux plantes"], [("NUTRI-SCORE B", "Nutri-Score B"), ("LAXATIF EN GRANDE QUANTITÉ", "Attention")])]
S[27] = [H("PAS UN JUS DE FRUITS", "CAPRI-SUN MULTIVITAMIN"),
         Q("À ton avis", "COMBIEN DE JUS DANS LA POCHE ?", [("12 %", "Douze,"), ("50 %", "cinquante ou"), ("100 %", "cent pour cent")]),
         ANS("C'est douze pour cent", "12 % DE JUS", sub="À BASE DE CONCENTRÉS", subAt="à base de"),
         LIST("Le premier ingrédient", "LA LISTE", "DANS L'ORDRE", [("1. EAU DE SOURCE", "l'eau de source"), ("2. JUS", "le jus"), ("3. SUCRE", "puis du sucre"), ("+ VITAMINES AJOUTÉES", "vitamines ajoutées")]),
         CU("Une poche de vingt", "1 POCHE (20 cl) = 14 g DE SUCRE", 3, "près de trois", note="≈ 3 MORCEAUX", pill="EN SUCRE"),
         ST("Les vitamines ajoutées donnent", "LES VITAMINES NE COMPENSENT PAS LE SUCRE"),
         SC("Nutri-Score D", ns="D", nova=4, novaAt="ultra-transformé"),
         ALT("Pour la gourde", "100 % PUR JUS", ["coupé à moitié avec de l'eau"], [("2× MOINS DE SUCRE", "deux fois moins"), ("AUCUN AJOUT", "aucun ajout")])]
S[28] = [H("« DETOX » ?", "KUSMI TEA DETOX"),
         LIST("Dans la boîte", "DANS LA BOÎTE", "UNE INFUSION AGRÉABLE", [("MATÉ", "du maté"), ("THÉ VERT CITRON", "thé vert"), ("CITRONNELLE", "citronnelle"), ("0 ADDITIF", "pas d'additif")]),
         Q("À ton avis", "QUELS ORGANES DÉTOXIFIENT TON CORPS ?"),
         ANS("Le foie et les reins", "LE FOIE ET LES REINS"),
         ST("Aucune allégation", "AUCUNE ALLÉGATION « DÉTOX » VALIDÉE", pill="UNION EUROPÉENNE", sub="« DETOX » = UN NOM, PAS UNE PROMESSE", subAt="« Detox », ici"),
         ST("Et le maté", "À ÉVITER LE SOIR", pill="CAFÉINE"),
         ALT("Si tu aimes ce goût", "GARDE LE THÉ POUR LE GOÛT", ["Pour ton corps : eau, légumes, sommeil"], [("C'EST CE QUI MARCHE", "c'est ce qui marche")])]
S[29] = [H("32 % DE CRÈME", "KIRI CRÈME"),
         BARS("Regarde la liste", "LA LISTE", "%", [("LAIT", 53, "cinquante-trois"), ("CRÈME", 32, "trente-deux", True)]),
         Q("À ton avis", "GRAISSES SATURÉES POUR 100 g ?", [("5 g", "Cinq,"), ("10 g", "dix ou"), ("≈ 20 g", "presque vingt")]),
         BN("Dix-neuf virgule cinq", 19.5, "g", "DE GRAISSES SATURÉES / 100 g", dec=1),
         ST("Bonne nouvelle", "AUCUN ADDITIF", pill="BONNE NOUVELLE"),
         SC("Mais Nutri-Score D", ns="D", nova=4, novaAt="classé ultra-transformé"),
         NU("Un Kiri dans la boîte", "DE TEMPS EN TEMPS : PAS GRAVE", "Un Kiri", "TOUS LES JOURS : PLUS LÉGER", "Pour tous les jours", title="ALORS ?"),
         ALT("comme un fromage blanc", "FROMAGE BLANC NATURE", ["Il se tartine aussi"], [("BEAUCOUP MOINS GRAS", "beaucoup moins gras"), ("NUTRI-SCORE A", "Nutri-Score A")])]
S[30] = [H("4 ADDITIFS", "PAINS AU CHOCOLAT PASQUIER"),
         LIST("Un vrai pain au chocolat", "UN VRAI PAIN AU CHOCOLAT", "LA RECETTE DE BASE", [("FARINE", "de la farine"), ("BEURRE", "du beurre"), ("CHOCOLAT", "du chocolat, de la"), ("LEVURE", "de la levure")]),
         CH("Dans celui de Pasquier", 4, "ADDITIFS", [("E471", "Émulsifiants", "E471"), ("E412", "Gomme de guar", "gomme de guar"), ("E300", "Acide ascorbique", "acide ascorbique")], extra=("+ HUILE DE COLZA", "huile de colza")),
         Q("À ton avis", "GRAISSES SATURÉES DANS 1 PAIN AU CHOCOLAT ?", [("2 g", "Deux,"), ("4 g", "quatre ou"), ("8 g", "huit grammes")]),
         ANS("Environ quatre virgule cinq", "≈ 4,5 g", sub="+ DE 6 g DE SUCRE", subAt="Et plus de six"),
         ST("Les mono- et diglycérides", "ASSOCIÉ À UN RISQUE CARDIOVASCULAIRE", pill="E471", sub="ÉTUDE FRANÇAISE, 2023", subAt="dans une étude"),
         ALT("Pour le week-end", "BOULANGERIE ARTISANALE", ["Recette souvent plus courte"], [("DEMANDE COMMENT ILS LES FONT", "Et demande-leur")])]
S[31] = [H("LE JAUNE ? DES COLORANTS", "MAYONNAISE AMORA"),
         BN("Dans la mayonnaise", 5.1, "%", "DE JAUNE D'ŒUF", dec=1),
         Q("Et à la fin de la liste", "2 COLORANTS : LESQUELS ?"),
         CH("La lutéine", 2, "COLORANTS", [("E161b", "Lutéine", "La lutéine"), ("E160c", "Extrait de paprika", "paprika")], extra=("LA BELLE COULEUR JAUNE", "Ils donnent")),
         LIST("Ajoute du sucre", "ET AUSSI", "ET AUSSI", [("SUCRE", "du sucre"), ("ARÔME", "un arôme"), ("GOMME XANTHANE", "gomme xanthane")]),
         BN("Soixante-dix grammes", 70, "g", "DE GRAS : NORMAL, C'EST DE L'HUILE"),
         ST("Mais trois additifs", "3 ADDITIFS", sub="ULTRA-TRANSFORMÉ", subAt="produit ultra"),
         ALT("La mayonnaise maison", "MAYO MAISON EN 2 MIN", ["Jaune d'œuf + moutarde + huile"], [("3 INGRÉDIENTS", "Trois ingrédients"), ("LA COULEUR VIENT DE L'ŒUF", "la couleur vient")])]
S[32] = [H("PAS DE CRÈME DANS LA CRÈME", "OREO ORIGINAL"),
         LIST("Elle est faite", "LA « CRÈME »", "SUCRE + HUILES", [("SUCRE", "de sucre"), ("HUILE DE PALME", "de palme"), ("HUILE DE PALMISTE", "palmiste"), ("0 GOUTTE DE LAIT", "Pas une goutte")]),
         Q("À ton avis", "COMBIEN DE CACAO DANS LE BISCUIT ?", [("4 %", "Quatre,"), ("10 %", "dix ou"), ("20 %", "vingt pour cent")]),
         ANS("C'est quatre virgule six", "4,6 % DE CACAO", sub="DU CACAO MAIGRE", subAt="du cacao maigre"),
         BN("Trente-cinq grammes", 35, "g", "DE SUCRE POUR 100 g", card=("+ SIROP DE GLUCOSE-FRUCTOSE", "+ 4 ADDITIFS", "du sirop")),
         CU("Trois Oreo", "3 OREO", 2, "plus de deux", note="PLUS DE 2 MORCEAUX DE SUCRE", pill="EN SUCRE"),
         SC("Nutri-Score E", ns="E", nova=4, novaAt="ultra-transformé"),
         ALT("Envie d'un biscuit", "GERBLÉ GINGEMBRE CITRON", ["Farine complète, sucre de canne"], [("1 SEUL ADDITIF", "un seul additif"), ("NUTRI-SCORE B", "Nutri-Score B"), ("MOINS DE SUCRE, + DE FIBRES", "Moins de sucre")])]
S[33] = [H("L'ÉNERGIE VIENT D'OÙ ?", "RED BULL"),
         Q("À ton avis", "D'OÙ VIENT L'ÉNERGIE ?", [("TAURINE", "de la taurine"), ("SUCRE", "du sucre, ou"), ("CAFÉINE", "de la caféine ?")]),
         ANS("Surtout du sucre", "SUCRE + CAFÉINE"),
         CU("Onze grammes", "1 CANETTE (25 cl)", 5, "plus de cinq", note="11 g DE SUCRE / 100 ml", pill="EN SUCRE"),
         ST("Et environ quatre-vingts", "≈ 80 mg", pill="CAFÉINE", sub="≈ UN EXPRESSO", subAt="à peu près"),
         SC("Ajoute des acidifiants", ns="E", nova=4, novaAt="ultra-transformé"),
         ST("La canette indique", "DÉCONSEILLÉ AUX ENFANTS ET AUX FEMMES ENCEINTES", pill="SUR LA CANETTE"),
         ALT("Si tu as besoin", "UN EXPRESSO", ["+ un grand verre d'eau"], [("MÊME CAFÉINE", "La même caféine"), ("0 MORCEAU DE SUCRE", "sans les cinq")])]
S[34] = [BN(None, 2.4, "mg", "DE CALCIUM PAR LITRE", dec=1),
         ST("Mont Roucous est", "L'UNE DES MOINS MINÉRALISÉES DE FRANCE", pill="MONT ROUCOUS"),
         BARS("Par litre", "PAR LITRE", "mg", [("CALCIUM", 2.4), ("MAGNÉSIUM", 0.5, "zéro virgule cinq"), ("SODIUM", 3, "trois de sodium"), ("NITRATES", 3, "trois de nitrates")]),
         Q("À ton avis", "POUR QUI EST-ELLE LA PLUS ADAPTÉE ?", [("LES SPORTIFS", "Les sportifs"), ("LES BÉBÉS", "les bébés"), ("MANQUE DE CALCIUM", "les personnes")]),
         ANS("Les bébés. Une", "LES BÉBÉS", sub="POUR LES BIBERONS (AVEC LA MENTION)", subAt="Une eau très peu"),
         NU("Pour un adulte", "TRÈS LÉGÈRE", "très légère", "PRESQUE PAS DE MINÉRAUX", "elle n'apporte", title="ET POUR UN ADULTE ?"),
         ST("Le bon réflexe", "BÉBÉ : MONT ROUCOUS", pill="LE BON RÉFLEXE", sub="TOI : ALTERNE AVEC UNE EAU PLUS RICHE", subAt="et pour toi")]
S[35] = [H("PAS SI MAL, EN FAIT", "MINI BABYBEL"),
         LIST("Regarde la liste", "LA LISTE", "4 INGRÉDIENTS, 0 ADDITIF", [("LAIT (98 %)", "lait pasteurisé"), ("SEL", "sel, ferments"), ("FERMENTS LACTIQUES", "ferments lactiques"), ("COAGULANT", "coagulant")]),
         Q("À ton avis", "ALORS POURQUOI NUTRI-SCORE D ?"),
         ANS("À cause des graisses", "GRAISSES SATURÉES ET SEL", sub="COMME LA PLUPART DES FROMAGES", subAt="comme la plupart"),
         BARS("Quinze virgule cinq", "POUR 100 g", "g", [("GRAISSES SATURÉES", 15.5), ("SEL", 1.7, "un virgule sept")]),
         ST("Le vrai point faible", "EMBALLAGE, CIRE, PRIX AU KILO", pill="LE VRAI POINT FAIBLE"),
         ALT("Garde-le pour", "FROMAGE À LA COUPE", ["Pareil, sans emballage"], [("EN PETITE PORTION", "en petite portion")])]
S[36] = [H("2 STABILISANTS", "CRÈME DE COCO KARA"),
         BN("Dans la Kara", 99.7, "%", "DE CRÈME DE COCO", dec=1),
         CH("et deux additifs", 2, "ADDITIFS", [("E466", "Carboxyméthylcellulose", "E466"), ("E415", "Gomme xanthane", "E415")]),
         Q("À ton avis", "À QUOI SERVENT-ILS ?"),
         ANS("À garder une texture", "UNE TEXTURE LISSE", sub="LA GRAISSE NE REMONTE PAS", subAt="pour que la graisse"),
         ST("Résultat", "ULTRA-TRANSFORMÉ", pill="RÉSULTAT"),
         ST("Côté nutrition", "NORMAL POUR DE LA COCO", pill="25 g DE GRAISSES SATURÉES"),
         ALT("La crème de coco Real Thai", "REAL THAI", ["Extrait de noix de coco + eau"], [("0 ADDITIF", "Aucun additif"), ("NON TRANSFORMÉE", "non transformée"), ("NUTRI-SCORE B", "Nutri-Score B")]),
         ST("Si la graisse remonte", "SECOUE LA BOÎTE", pill="LA GRAISSE REMONTE ?", sub="LE SIGNE QU'IL N'Y A RIEN D'AJOUTÉ", subAt="C'est le signe")]
S[37] = [H("NUTRI-SCORE B… ET ?", "PASTA BOX SODEBO"),
         SC("Alors, c'est sain", ns="B"),
         Q("À ton avis", "POURQUOI EST-ELLE ULTRA-TRANSFORMÉE ?"),
         CH("À cause de ses conservateurs", 2, "CONSERVATEURS", [("E202", "Sorbate de potassium", "sorbate"), (None, "Acétates", "acétates")], extra=("DES SEMAINES AU FRAIS", "Ils permettent")),
         LIST("Le Nutri-Score regarde", "LE NUTRI-SCORE", "IL REGARDE…", [("SUCRE, SEL, GRAS, FIBRES", "le sucre, le sel"), ("PAS LES ADDITIFS", "Il ne regarde pas")], stamp=("REGARDE LES DEUX", "C'est pour ça")),
         ST("Une box, c'est aussi", "1,8 g DE SEL", pill="1 BOX"),
         ALT("Pour un repas rapide", "CÉRÉAL BIO FAÇON CHILI", ["Haricots rouges, soja, tomate"], [("0 ADDITIF", "sans additif"), ("NUTRI-SCORE A", "Nutri-Score A"), ("OU TES PÂTES DE LA VEILLE", "Ou tes propres")])]
S[38] = [H("8 MORCEAUX DE SUCRE", "MONSTER ENERGY"),
         BN("Monster Energy, c'est", 8.4, "g", "DE SUCRE / 100 ml", dec=1, card=("1 CANETTE = 50 cl", "+ DE 40 g DE SUCRE", "Plus de quarante")),
         Q("À ton avis", "COMBIEN D'ADDITIFS ?", [("3", "Trois,"), ("5", "cinq ou"), ("7", "ou sept")]),
         ANS("C'est sept", "7 ADDITIFS"),
         LIST("Des conservateurs", "DONT", "DONT", [("CONSERVATEURS", "Des conservateurs"), ("ACIDIFIANTS", "des acidifiants"), ("COLORANT", "un colorant"), ("SUCRALOSE (ÉDULCORANT)", "le sucralose")], stamp=("+ DU SUCRE", "en plus du sucre")),
         ST("Ajoute environ", "≈ 160 mg", pill="CAFÉINE", sub="= 2 EXPRESSOS", subAt="l'équivalent"),
         SC("Nutri-Score E", ns="E", nova=4, novaAt="ultra-transformé"),
         ST("La canette est déconseillée", "DÉCONSEILLÉ AUX ENFANTS ET AUX FEMMES ENCEINTES", pill="SUR LA CANETTE"),
         ALT("Si tu as besoin de tenir", "UN CAFÉ + DE L'EAU", ["2 expressos = même caféine"], [("0 MORCEAU DE SUCRE", "sans les huit")])]

LABELS = {2: "Cristaline", 20: "Frosties, Miel Pops, Weetabix, flocons d'avoine Quaker"}
S2 = {}
S2[39] = [H("B… MAIS SUCRÉ", "CRUESLI CHOCOLAT NOISETTE"),
          LIST("Dans le Cruesli", "LA LISTE", "DANS L'ORDRE", [("1. AVOINE COMPLÈTE", "l'avoine complète"), ("2. BLÉ", "juste après le blé"), ("SIROP DE GLUCOSE", "sirop de glucose"), ("HUILE, SUCRE", "de l'huile, du sucre"), ("CHOCOLAT FOURRÉ PRALINÉ", "chocolat fourré")]),
          Q("À ton avis", "COMBIEN DE SUCRE POUR 100 g ?", [("5 g", "Cinq,"), ("13 g", "treize ou"), ("20 g", "vingt grammes")]),
          ANS("C'est treize grammes", "13 g DE SUCRE"),
          ST("Ajoute trois additifs", "3 ADDITIFS", sub="ULTRA-TRANSFORMÉ", subAt="ultra-transformé"),
          ST("Or, dans la grande étude", "ÉMULSIFIANTS ET MALADIES CARDIOVASCULAIRES", pill="ÉTUDE NUTRINET-SANTÉ, 2023", sub="RISQUE ACCRU OBSERVÉ CHEZ 95 000 ADULTES", subAt="associée à un risque"),
          ST("Le Nutri-Score B, il le doit", "LE B ? GRÂCE AUX FIBRES", pill="NUTRI-SCORE B"),
          ALT("L'alternative maison", "VERSION MAISON EN 30 S", ["Flocons d'avoine + noisettes concassées", "+ 2 carrés de chocolat noir râpé"], [("MÊME CROQUANT", "Le même croquant"), ("SANS SIROP NI ADDITIF", "sans sirop")])]
S2[40] = [H("UN FROMAGE… REFONDU", "LA VACHE QUI RIT"),
          ING("Le premier ingrédient", "LAIT ÉCRÉMÉ RÉHYDRATÉ", "lait écrémé"),
          LIST("Ensuite, des fromages", "ENSUITE", "ENSUITE", [("DES FROMAGES", "des fromages"), ("BEURRE", "du beurre"), ("PROTÉINES DE LAIT", "protéines de lait")]),
          Q("À ton avis", "QU'EST-CE QUI FAIT TOUT FONDRE ENSEMBLE ?"),
          CH("Des sels de fonte", 1, "SEL DE FONTE", [("E452", "Polyphosphates", "polyphosphates")], extra=("PHOSPHATES AJOUTÉS", "phosphates ajoutés")),
          ST("L'Agence européenne", "ENFANTS : LA DOSE SÛRE PEUT ÊTRE DÉPASSÉE", pill="EFSA, 2019", sub="REINS FRAGILES : PRUDENCE", subAt="Et pour les reins"),
          SC("Un virgule sept gramme", ns="D", nova=4, novaAt="Nutri-Score D"),
          NU("Les enfants l'adorent", "DE TEMPS EN TEMPS : ÇA VA", "une portion", "TOUS LES JOURS : AUTRE CHOSE", "Pour tous les jours", title="ALORS ?"),
          ALT("un morceau de comté", "COMTÉ OU EMMENTAL", ["Lait, sel, ferments, présure"], [("LE FROMAGE, TOUT SIMPLEMENT", "Le fromage, tout")])]
S2[41] = [H("3 mg DE SODIUM", "EAU WATTWILLER"),
          ST("C'est une eau minérale d'Alsace", "AU PIED DES VOSGES", pill="EAU MINÉRALE D'ALSACE"),
          BARS("Selon sa fiche", "PAR LITRE", "mg", [("CALCIUM", 35, "trente-cinq"), ("MAGNÉSIUM", 11, "onze de magnésium"), ("SODIUM", 3, "trois de sodium", True), ("NITRATES", 0.5, "quasiment pas")]),
          Q("À ton avis", "TRÈS PAUVRE EN SODIUM : POUR QUI ?"),
          ANS("Pour les personnes", "CEUX QUI DOIVENT LIMITER LE SEL", sub="SUR CONSEIL DE LEUR MÉDECIN", subAt="sur conseil"),
          ST("Trop de sodium fait", "TROP DE SEL FAIT MONTER LA TENSION", pill="SANTÉ", sub="RISQUE D'AVC ET D'INFARCTUS", subAt="un facteur majeur"),
          ST("Wattwiller est très en dessous", "BIEN SOUS LES 20 mg/L"),
          LIST("Pour finir cette série", "FIN DE LA SÉRIE EAU", "PAS DE MEILLEURE EAU POUR TOUS", [("BÉBÉ : TRÈS PEU MINÉRALISÉE", "Bébé"), ("SANS SEL : PEU DE SODIUM", "Régime sans sel"), ("CALCIUM, MAGNÉSIUM : EAU RICHE", "Besoin de calcium")], stamp=("LIS LE TABLEAU, ALTERNE", "Le bon réflexe"))]
S2[42] = [H("9 ADDITIFS", "FANTA ORANGE"),
          BN("Et seulement cinq", 5, "%", "DE JUS D'ORANGE"),
          Q("À ton avis", "COMBIEN D'ÉDULCORANTS EN PLUS DU SUCRE ?", [("0", "Zéro,"), ("1", "un ou"), ("2", "ou deux")]),
          CH("C'est deux", 2, "ÉDULCORANTS", [("E950", "Acésulfame K", "acésulfame"), ("E955", "Sucralose", "sucralose")], extra=("+ DU SUCRE", "Du sucre et")),
          ST("Dans l'étude NutriNet-Santé", "ÉDULCORANTS ET MALADIES DU CŒUR", pill="ÉTUDE NUTRINET-SANTÉ, 2022", sub="RISQUE CORONARIEN PLUS ÉLEVÉ", subAt="associés à un risque"),
          LIST("Ajoute des acidifiants", "+ AUSSI", "ET ENCORE", [("ACIDIFIANTS", "des acidifiants"), ("CONSERVATEUR", "un conservateur"), ("COLORANT", "un colorant"), ("ÉPAISSISSANT", "un épaississant")]),
          CU("Huit grammes", "1 CANETTE", 5, "plus de cinq", note="8 g DE SUCRE / 100 ml", pill="EN SUCRE"),
          SC("Nutri-Score E", ns="E", nova=4, novaAt="ultra-transformé"),
          ALT("Mais pour le goût", "ORANGE PRESSÉE", ["+ eau pétillante"], [("DU VRAI FRUIT", "Du vrai fruit"), ("0 ADDITIF", "zéro additif")])]
S2[43] = [H("PAS QUE DES FRAISES", "CONFITURE BONNE MAMAN"),
          BN("Cinquante-neuf pour cent", 59, "%", "DE SUCRE"),
          LIST("Et dans les trois premiers", "TOP 3", "2 SUCRES DANS LE TOP 3", [("SUCRE", "du sucre, et"), ("SUCRE ROUX DE CANNE", "sucre roux")]),
          Q("Combien de cuillères", "COMBIEN DE CUILLÈRES À SOUPE POUR LA LIMITE DE L'OMS ?"),
          CU("Deux. Une cuillère", "2 CUILLÈRES", 3, "deux morceaux et demi", note="1 CUILLÈRE ≈ 12 g DE SUCRE"),
          ST("Selon l'OMS, trop", "CARIES, PRISE DE POIDS, DIABÈTE", pill="OMS"),
          NU("Une tartine le dimanche", "LE DIMANCHE : ÇA VA", "Une tartine", "TOUS LES MATINS : AUTRE CHOSE", "Tous les matins", title="ALORS ?"),
          ALT("L'alternative", "ANDROS 100 % ISSU DES FRUITS", ["36 g de sucre au lieu de 59"], [("≈ 40 % DE SUCRE EN MOINS", "quarante pour cent"), ("ÇA RESTE SUCRÉ", "ça reste sucré")])]
S2[44] = [H("7,9 % DE SUCRE AJOUTÉ", "PETITS FILOUS À BOIRE"),
          ING("C'est écrit en deuxième", "SUCRE", "en deuxième", label="INGRÉDIENT N°2"),
          Q("À ton avis", "SUCRES AU TOTAL POUR 100 g ?", [("5 g", "Cinq,"), ("8 g", "huit ou"), ("10,5 g", "dix grammes et demi")]),
          CU("Dix virgule cinq", "10,5 g / 100 g", 2, "Plus de deux", note="PLUS DE 2 MORCEAUX"),
          SC("Ajoute un arôme", ns="D", nova=4, novaAt="ultra-transformé"),
          ST("Chez l'enfant, l'excès", "CARIES ET SURPOIDS", pill="CHEZ L'ENFANT"),
          ST("La vitamine D ajoutée", "LA VITAMINE D NE COMPENSE PAS LE SUCRE"),
          ALT("Pour un goûter laitier", "YAOURT NATURE + BANANE", ["Mixés, à boire à la paille"], [("SUCRÉ NATURELLEMENT", "sucré naturellement"), ("LES ENFANTS ADORENT", "les enfants")])]
S2[45] = [H("THÉINE = CAFÉINE ?", "THÉ LIPTON YELLOW LABEL"),
          Q("Théine et caféine", "THÉINE ET CAFÉINE : LA MÊME MOLÉCULE ?", [("OUI", "la même molécule"), ("NON", "ou pas")]),
          ANS("C'est exactement", "LA MÊME MOLÉCULE"),
          ST("Le thé noir, comme", "MOINS QU'UN CAFÉ… PAS ZÉRO", pill="CAFÉINE", sub="LE THÉ NOIR EN CONTIENT", subAt="contient de la caféine"),
          ST("Deuxième chose", "LES TANINS FREINENT LE FER", pill="À SAVOIR", sub="MANQUE DE FER : THÉ LOIN DES REPAS", subAt="Si tu manques"),
          ST("Côté sachet", "DES FRAGMENTS DE FEUILLES", pill="DANS LE SACHET", sub="INFUSENT VITE ET PLUS FORT", subAt="qui infusent"),
          ALT("Le thé reste", "THÉ EN VRAC", ["Feuilles entières, plus de goût"], [("SANS SUCRE NI CALORIE", "sans sucre ni")])]
S2[46] = [BN(None, 18, "%", "DE SUCRE"),
          ST("Le petit Gerblé nature", "UN BISCUIT « DIÉTÉTIQUE » ?", pill="PETIT GERBLÉ NATURE"),
          LIST("c'est de la farine", "LA LISTE", "UNE RECETTE ASSEZ SIMPLE", [("FARINE", "de la farine"), ("SUCRE NON RAFFINÉ", "sucre non raffiné"), ("HUILE DE COLZA", "huile de colza"), ("BLÉ COMPLET, GERME DE BLÉ", "flocons de blé"), ("1 ADDITIF : POUDRE À LEVER", "un seul additif")]),
          Q("À ton avis", "LE SUCRE NON RAFFINÉ, MOINS SUCRÉ ?", [("OUI", "moins sucré"), ("NON", "que le sucre blanc")]),
          ANS("Non. Pour ton corps", "NON", sub="C'EST DU SUCRE, PRESQUE PAREIL", subAt="c'est du sucre"),
          ST("Et l'excès de sucre, sous", "PRISE DE POIDS ET DIABÈTE DE TYPE 2", pill="SANTÉ"),
          SC("Nutri-Score C", ns="C"),
          ST("C'est l'un des biscuits", "L'UN DES PLUS CORRECTS DU RAYON", sub="MAIS UN BISCUIT RESTE UN BISCUIT", subAt="Mais un biscuit"),
          ALT("Pour une collation", "UNE POMME + DES AMANDES", ["Une petite poignée"], [("FIBRES, BONNES GRAISSES", "Des fibres"), ("0 SUCRE AJOUTÉ", "aucun sucre ajouté")])]
S2[47] = [H("99,7 % POMME… MAIS", "POM'POTES POMME"),
          LIST("Pom'Potes pomme, c'est", "LA FICHE", "PLUTÔT BIEN", [("99,7 % DE POMME", "quatre-vingt-dix-neuf"), ("SANS SUCRE AJOUTÉ", "sans sucre ajouté"), ("NUTRI-SCORE A", "Nutri-Score A")]),
          Q("À ton avis", "POURQUOI ULTRA-TRANSFORMÉE ?"),
          ANS("À cause de l'arôme", "L'ARÔME DE POMME AJOUTÉ"),
          ST("Une grande synthèse", "ULTRA-TRANSFORMÉ : 32 PROBLÈMES DE SANTÉ ASSOCIÉS", pill="BMJ, 2024", sub="ICI, LE RISQUE RESTE FAIBLE", subAt="Ici, le risque"),
          ST("Et une compote lisse", "ÇA SE BOIT EN QUELQUES SECONDES", pill="COMPOTE LISSE", sub="LE SUCRE PASSE PLUS VITE", subAt="le sucre de la pomme"),
          ST("On ne mâche pas", "ON NE MÂCHE PAS = MOINS RASSASIÉ"),
          NU("Pour un goûter en balade", "EN BALADE : PRATIQUE", "Pour un goûter", "À LA MAISON : LA POMME ENTIÈRE", "Mais à la maison", title="ALORS ?"),
          ALT("Croquée, avec sa peau", "LA POMME ENTIÈRE", ["Croquée, avec la peau"], [("ELLE RASSASIE VRAIMENT", "rassasie vraiment")])]
S2[48] = [H("TA VANILLE EST-ELLE VANILLE ?", "EXTRAIT DE VANILLE"),
          LIST("Sur les étiquettes", "4 MENTIONS", "ELLES NE DISENT PAS LA MÊME CHOSE", [("EXTRAIT DE VANILLE : GOUSSES", "« Extrait de vanille » :"), ("ARÔME NATUREL DE VANILLE : ≥ 95 %", "« Arôme naturel de vanille »"), ("ARÔME NATUREL : PAS FORCÉMENT VANILLE", "« Arôme naturel » tout court"), ("VANILLINE : UNE MOLÉCULE", "Et « vanilline »")]),
          Q("À ton avis", "DANS LE NUTELLA : VANILLE OU VANILLINE ?", [("VANILLE", "De la vanille"), ("VANILLINE", "ou de la vanilline")]),
          ANS("De la vanilline. Pour", "DE LA VANILLINE"),
          ALT("Pour tes gâteaux", "« EXTRAIT DE VANILLE »", ["Comme Dr. Oetker, ou une gousse"], [("LE GOÛT N'A RIEN À VOIR", "Le goût n'a rien")])]
S2[49] = [H("13 % DE NOISETTES", "NUTELLA"),
          Q("À ton avis", "COMBIEN DE NOISETTES ?", [("13 %", "treize,"), ("30 %", "trente ou"), ("50 %", "cinquante pour cent")]),
          ANS("C'est treize pour cent", "13 % DE NOISETTES"),
          BARS("Le premier ingrédient", "DANS LE POT", "%", [("SUCRE", 56, "cinquante-six", True), ("NOISETTES", 13, "Le deuxième"), ("CACAO MAIGRE", 7.4, "sept virgule quatre")]),
          ST("L'huile de palme est riche", "GRAISSES SATURÉES : MAUVAIS CHOLESTÉROL", pill="HUILE DE PALME", sub="FACTEUR DE RISQUE CARDIOVASCULAIRE", subAt="un facteur de risque"),
          CU("Une portion de quinze", "1 PORTION (15 g)", 2, "un morceau et demi", note="+ D'1,5 MORCEAU DE SUCRE", pill="EN SUCRE"),
          SC("Nutri-Score E", ns="E"),
          ALT("Pour une version maison", "VERSION MAISON", ["Purée de noisettes 100 %", "+ cacao non sucré + un peu de miel"], [("+ DE NOISETTES QUE DE SUCRE", "Plus de noisettes"), ("0 HUILE DE PALME", "zéro huile de palme")])]
S2[50] = [H("LE PIRE VS LE MEILLEUR", "YAOURTS POUR ENFANTS"),
          BN("C'est ce qu'on trouve", 7.9, "%", "DE SUCRE AJOUTÉ DANS LE YOP VANILLE", dec=1),
          SC("Classé ultra-transformé", ns="E", nova=4, novaAt="Classé ultra"),
          ST("Or, chez l'enfant", "CARIES ET SURPOIDS", pill="CHEZ L'ENFANT"),
          ST("Au milieu du rayon", "DANONINO AUX FRUITS", pill="AU MILIEU", sub="SUCRE + 4 ADDITIFS", subAt="avec du sucre"),
          Q("À ton avis", "SUCRES DANS UN YAOURT NATURE AU LAIT ENTIER ?", [("0 g", "Zéro,"), ("4 g", "quatre ou"), ("10 g", "dix grammes")]),
          ANS("Quatre grammes, et ce sont", "4 g", sub="LES SUCRES NATURELS DU LAIT", subAt="les sucres naturels"),
          LIST("Lait entier, poudre de lait", "LE MEILLEUR", "YAOURT NATURE", [("3 INGRÉDIENTS", "trois ingrédients"), ("0 ADDITIF", "aucun additif"), ("NUTRI-SCORE B", "Nutri-Score B")]),
          ALT("Et pour le goût", "+ BANANE ÉCRASÉE OU COMPOTE", ["Ajoutée par toi"], [("TU DÉCIDES DU SUCRE", "Tu décides du sucre")])]
S.update(S2)
LABELS.update({20: "Frosties, Miel Pops, Weetabix, flocons d'avoine Quaker", 50: "Yop vanille, Danonino, yaourt nature"})

HOOK2 = {
    25: {"hook2": "CE PRODUIT ET LE CANCER COLORECTAL : CE QUE DIT L'ANSES", "pill2": "JAMBON FLEURY MICHON"},
    39: {"hook2": "ÉMULSIFIANTS ET MALADIES CARDIOVASCULAIRES", "reveal": "céréales Cruesli", "pill2": "CRUESLI CHOCOLAT NOISETTE"},
    40: {"hook2": "PHOSPHATES AJOUTÉS : L'EUROPE ALERTE POUR LES ENFANTS", "reveal": "dans La Vache", "pill2": "LA VACHE QUI RIT"},
    41: {"hook2": "HYPERTENSION : REGARDE LE SODIUM DE TON EAU", "reveal": "même ton eau", "pill2": "EAU WATTWILLER"},
    42: {"hook2": "ÉDULCORANTS ET MALADIES CORONARIENNES", "reveal": "dans le Fanta", "pill2": "FANTA ORANGE"},
    43: {"hook2": "SUCRES AJOUTÉS : CARIES, SURPOIDS, DIABÈTE", "reveal": "confiture Bonne", "pill2": "CONFITURE BONNE MAMAN"},
    44: {"hook2": "CARIES ET SURPOIDS CHEZ L'ENFANT", "reveal": "ces Petits", "pill2": "PETITS FILOUS À BOIRE"},
    45: {"hook2": "TON THÉ ET LE MANQUE DE FER", "reveal": "Même ce Lipton", "pill2": "THÉ LIPTON YELLOW LABEL"},
    46: {"hook2": "SUCRE ET DIABÈTE : MÊME DANS UN BISCUIT « DIÉTÉTIQUE »", "reveal": "biscuit Gerblé", "pill2": "PETIT GERBLÉ NATURE"},
    47: {"hook2": "ULTRA-TRANSFORMÉS : 32 PROBLÈMES DE SANTÉ (BMJ, 2024)", "reveal": "même cette compote", "pill2": "POM'POTES POMME"},
    48: {"hook2": "TA VANILLE N'A JAMAIS VU UNE GOUSSE ?", "reveal": "une gousse", "pill2": "EXTRAIT DE VANILLE"},
    49: {"hook2": "HUILE DE PALME ET CHOLESTÉROL", "reveal": "beaucoup dans le", "pill2": "NUTELLA"},
    50: {"hook2": "CARIES, SURPOIDS : LE PIRE YAOURT DU RAYON", "reveal": "le pire et", "pill2": "YOP VANILLE"},
}
SCENES = {n: {"scenes": v, "label": LABELS.get(n), **HOOK2.get(n, {})} for n, v in S.items()}
for n in SCENES:
    if SCENES[n]["label"] is None: del SCENES[n]["label"]
