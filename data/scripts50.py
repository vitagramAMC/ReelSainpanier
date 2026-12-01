# -*- coding: utf-8 -*-
# Scripts des 50 Shorts SainPanier. Chiffres : Open Food Facts (fiches citées dans "sources").
# 1 morceau de sucre = 5 g. Repères : OMS sucres ajoutés idéalement < 25 g/jour ; sel < 5 g/jour.
# La fin (CTA) est ajoutée selon le réseau : Instagram (commentaire -> guide en DM), TikTok (lien en bio), YouTube (lien sur la chaîne).

S = [
dict(n=1, produit="Kinder Délice", accroche="Question", ecran="GOÛTER… OU BONBON ?",
 voix="Tu donnes des Kinder Délice au goûter ? Regarde bien le premier ingrédient. C'est le sucre. Avant la farine, avant les œufs. Quarante et un grammes pour cent grammes. À ton avis, combien de morceaux de sucre dans un seul gâteau ? Un, deux ou trois ? Réponds en commentaire. La réponse : plus de trois morceaux. Ensuite, cinq additifs, de l'huile de palme, un Nutri-Score E, et c'est classé ultra-transformé. On ne dit pas de ne plus jamais en manger. On dit : sache ce que tu donnes. Pour le goûter, une tranche de pain complet et deux carrés de chocolat noir à soixante-dix pour cent : environ quatre fois moins de sucre, et zéro additif.",
 quiz="Combien de morceaux de sucre dans un Kinder Délice ? 1, 2 ou 3 ? → plus de 3 (16 g)",
 alternative="Pain complet + 2 carrés de chocolat noir 70 %", alt_code="", sources=["8000500411537"]),

dict(n=2, produit="Eau Cristaline (série Eau 1/5)", accroche="Chiffre choc", ecran="UNE MARQUE, PLUSIEURS EAUX",
 voix="Une seule marque… mais plus de vingt sources différentes. Cristaline, c'est une eau de source, mise en bouteille dans plusieurs régions de France. Résultat : selon la bouteille, la composition change. Sur cette fiche, on lit trente-neuf milligrammes de calcium par litre, vingt-cinq de magnésium, dix-neuf de sodium, et environ un milligramme de nitrates. À ton avis, comment savoir de quelle source vient ta bouteille ? Réponds en commentaire. La réponse : c'est écrit sur l'étiquette, juste à côté du tableau des minéraux. Ce n'est pas une mauvaise eau, loin de là. Mais si tu suis un régime pauvre en sel, ou si tu prépares des biberons, lis la source à chaque achat. L'astuce : choisis toujours la même source, et vérifie ses chiffres une fois pour toutes.",
 quiz="Comment savoir de quelle source vient ta Cristaline ? → le nom de la source est écrit sur l'étiquette",
 alternative="Toujours vérifier le nom de la source et ses minéraux sur l'étiquette", alt_code="", sources=["3268840001008"]),

dict(n=3, produit="Coca-Cola sans sucres", accroche="Négation", ecran="ZÉRO SUCRE ≠ ZÉRO SOUCI",
 voix="Non, zéro sucre ne veut pas dire zéro souci. Dans un Coca-Cola sans sucres, il y a six additifs. Un colorant caramel, de l'acide phosphorique, un correcteur d'acidité, et trois édulcorants : aspartame, acésulfame K et stévia. À ton avis, combien d'édulcorants différents dans une canette ? Un, deux ou trois ? Réponds en commentaire. C'est trois. Pour l'aspartame, le Centre international de recherche sur le cancer l'a classé en 2023 comme cancérogène possible, tout en gardant la dose journalière admissible, très au-dessus d'une consommation normale. Et l'acide phosphorique attaque l'émail des dents. Une canette de temps en temps, ce n'est pas un drame. Mais si tu en bois tous les jours, essaie une eau pétillante avec un trait de citron pressé : les bulles, sans aucun additif.",
 quiz="Combien d'édulcorants dans un Coca sans sucres ? → 3 (aspartame, acésulfame K, stévia)",
 alternative="Eau pétillante + citron pressé", alt_code="", sources=["5449000214799"]),

dict(n=4, produit="Chocapic", accroche="Révélation", ecran="NUTRI-SCORE B… MAIS ?",
 voix="Chocapic affiche un Nutri-Score B. Bonne nouvelle ? Pas si vite. Le Nutri-Score profite du blé complet. Mais regarde le reste : presque vingt grammes de sucre pour cent grammes, du sirop de glucose, et un classement ultra-transformé. À ton avis, quelle quantité de céréales est prévue pour une portion ? Trente, soixante ou quatre-vingt-dix grammes ? Réponds en commentaire. C'est trente grammes. Pèse ton bol un matin : la plupart des gens en mettent bien plus. Le Nutri-Score compare des produits d'un même rayon, il ne dit pas qu'un produit est sain. L'alternative : des flocons d'avoine avec une cuillère de cacao non sucré. Environ un gramme de sucre pour cent grammes d'avoine, Nutri-Score A, et un seul ingrédient.",
 quiz="Portion prévue pour Chocapic ? 30, 60 ou 90 g → 30 g",
 alternative="Flocons d'avoine + cacao non sucré (Quaker flocons d'avoine : NS A, NOVA 1)", alt_code="3168930009078", sources=["3387390123210","3168930009078"]),

dict(n=5, produit="Danette chocolat", accroche="Question", ecran="UNE DANETTE = ? SUCRES",
 voix="Tu manges une Danette au chocolat après le repas ? Combien de morceaux de sucre dans un pot, selon toi ? Deux, trois ou quatre ? Réponds en commentaire. La réponse : plus de quatre. Dix-sept virgule cinq grammes pour cent grammes, et un pot fait cent vingt-cinq grammes. Et ce n'est pas tout. Pour la texture crémeuse, il y a de l'amidon transformé et des carraghénanes, un épaississant extrait d'algues qui fait débat chez les chercheurs. Le chocolat, lui, ne pèse que deux virgule deux pour cent. Résultat : produit ultra-transformé. Une Danette, c'est un dessert, pas un laitage du quotidien. Pour tous les jours : un yaourt nature, une cuillère de cacao non sucré et un peu de miel. Environ deux fois moins de sucre, et aucun additif.",
 quiz="Combien de morceaux de sucre dans une Danette chocolat (125 g) ? → plus de 4 (≈ 22 g)",
 alternative="Yaourt nature + cacao non sucré + un peu de miel (yaourt nature au lait entier : NS B, 0 additif)", alt_code="3560070845408", sources=["3033491279713","3560070845408"]),

dict(n=6, produit="Arôme Maggi", accroche="Chiffre choc", ecran="18 G DE SEL",
 voix="Dix-huit grammes de sel pour cent grammes. C'est la sauce que tout le monde met dans son bouillon. Selon toi, son premier ingrédient : le soja, le sel, ou des arômes ? Dis-le en commentaire. Réponse : des arômes, faits à partir de protéines de blé. Ensuite, deux exhausteurs de goût, E621 et E631. Le premier, c'est le glutamate. Ils rendent le goût plus intense, pour qu'on en veuille plus. Une cuillère à café, c'est déjà environ un cinquième du sel conseillé pour toute une journée. Quelques gouttes de temps en temps, ce n'est pas un drame. L'alternative : le tamari, une sauce soja fermentée. Elle n'est pas moins salée, mais elle n'a que quatre ingrédients : eau, soja, riz, sel. Zéro exhausteur de goût.",
 quiz="1er ingrédient de l'Arôme Maggi : soja, sel ou arômes ? → arômes (protéines de blé)",
 alternative="Tamari Autour du Riz (NOVA 1, 0 additif)", alt_code="3760275570789", sources=["3033710084913","3760275570789"]),

dict(n=7, produit="Sauce bolognaise pur bœuf Panzani", accroche="Négation", ecran="18 % DE BŒUF",
 voix="Non, une sauce bolognaise pur bœuf, ce n'est pas surtout du bœuf. Dans ce pot Panzani, la viande pèse dix-huit pour cent. Le reste ? Des tomates surtout, des carottes, des oignons… mais aussi du sucre ajouté, de l'amidon transformé et des arômes. À ton avis, quelle est la part de viande dans le pot ? Dix-huit, trente ou cinquante pour cent ? Réponds en commentaire. C'est dix-huit. Avec l'amidon transformé et les arômes, la sauce est classée ultra-transformée. Ce n'est pas le pire du rayon, mais ce n'est pas la sauce de mamie. L'astuce : une sauce tomate simple, comme la Provençale de Barilla, Nutri-Score A et sans additif, et tu ajoutes ta propre viande hachée. Tu contrôles la quantité de bœuf, et il n'y a rien de caché.",
 quiz="Part de viande dans la bolognaise Panzani ? 18, 30 ou 50 % → 18 %",
 alternative="Sauce tomate Barilla Provençale (NS A, NOVA 3, 0 additif) + ta viande hachée", alt_code="8076809543934", sources=["3038359007620","8076809543934"]),

dict(n=8, produit="Thé vert menthe Twinings (série Thés 1/3)", accroche="Révélation", ecran="7 % D'ARÔME",
 voix="Ton thé vert à la menthe… contient de l'arôme. Dans ce sachet Twinings, il y a soixante-treize pour cent de thé vert, vingt pour cent de feuilles de menthe, et sept pour cent d'arôme menthe. À ton avis, pourquoi ajouter de l'arôme alors qu'il y a déjà de la menthe ? Réponds en commentaire. La réponse : pour un goût plus fort et toujours identique, quelle que soit la récolte. Et c'est cet arôme qui fait classer le thé en ultra-transformé. Pas de panique : c'est sans sucre, sans calorie, et bien meilleur qu'un soda. Mais si tu veux un thé à la menthe cent pour cent naturel, c'est simple. Du thé vert nature, et quelques feuilles de menthe fraîche dans la tasse. Le goût est plus doux, et la liste d'ingrédients tient en deux mots.",
 quiz="Pourquoi ajouter de l'arôme menthe ? → goût plus fort et constant",
 alternative="Thé vert nature + feuilles de menthe fraîche", alt_code="", sources=["5055953900117"]),

dict(n=9, produit="Eau Volvic (série Eau 2/5)", accroche="Question", ecran="VOLVIC : TRÈS PEU MINÉRALISÉE ?",
 voix="Tu bois de la Volvic ? Sais-tu ce qu'il y a dedans ? Par litre : douze milligrammes de calcium, huit de magnésium, douze de sodium, et environ sept milligrammes de nitrates. C'est une eau peu minéralisée, qui vient des volcans d'Auvergne. À ton avis, au-dessous de quelle quantité de sodium une eau peut être dite adaptée à un régime pauvre en sel ? Vingt, cinquante ou cent milligrammes par litre ? Réponds en commentaire. C'est vingt. Volvic est donc en dessous. Son point fort : la silice, un minéral qu'on trouve dans les eaux volcaniques. Son point faible : très peu de calcium et de magnésium. Si tu manques de calcium, alterne avec une eau plus riche. Le bon réflexe : changer d'eau de temps en temps plutôt que boire toujours la même.",
 quiz="Seuil de sodium pour « régime pauvre en sodium » ? 20, 50 ou 100 mg/L → 20 mg/L",
 alternative="Alterner avec une eau plus riche en calcium si besoin", alt_code="", sources=["3057640257773"]),

dict(n=10, produit="Trésor Kellogg's", accroche="Chiffre choc", ecran="26 % DE SUCRE",
 voix="Vingt-six pour cent de sucre. Plus d'un quart du paquet. Dans les Trésor chocolat noisettes, le fourrage est fait de sucre et d'huiles, dont l'huile de palme, avec seulement trois virgule cinq pour cent de chocolat. À ton avis, combien de grammes de gras pour cent grammes de céréales ? Cinq, dix ou quatorze ? Réponds en commentaire. C'est quatorze. Ajoute quatre additifs, un Nutri-Score E, et un classement ultra-transformé. Au petit-déjeuner, c'est plus proche d'un biscuit que de céréales. Si tes enfants adorent les céréales fourrées, il existe mieux. Les Fourrées de Funkie, beurre de cacahuète et cacao : deux fois moins de sucre, aucun additif, Nutri-Score B. Le croustillant et le fondant, sans la liste à rallonge.",
 quiz="Grammes de gras pour 100 g de Trésor ? 5, 10 ou 14 → 14 g",
 alternative="Funkie Les Fourrées beurre de cacahuète & cacao (NS B, NOVA 3, 0 additif, 13 g de sucre)", alt_code="3770008009882", sources=["5050083535079","3770008009882"]),

dict(n=11, produit="Activia Céréales", accroche="Négation", ecran="PAS QU'UN YAOURT",
 voix="Non, un yaourt aux céréales, ce n'est pas juste du yaourt et des céréales. Dans Activia Céréales, il y a aussi du sucre, de l'amidon modifié et des arômes. Quatorze grammes de sucres pour cent grammes. À ton avis, combien de morceaux de sucre dans un pot de cent vingt-cinq grammes ? Un, deux ou trois ? Réponds en commentaire. Environ trois et demi. Une partie vient du lait, mais une bonne partie est ajoutée. Résultat : produit ultra-transformé. Les ferments, eux, sont toujours là. Alors garde-les, mais sans le reste. Prends un Activia nature : seulement quatre grammes de sucres, ceux du lait, et classé non transformé. Ajoute toi-même une cuillère de flocons d'avoine. Le croquant, les ferments, et rien de caché.",
 quiz="Morceaux de sucre dans un Activia Céréales (125 g) ? 1, 2 ou 3 → environ 3,5",
 alternative="Activia nature (NS B, NOVA 1) + flocons d'avoine", alt_code="3033491147067", sources=["6111032002208","3033491147067"]),

dict(n=12, produit="Chips recette paysanne Lay's", accroche="Révélation", ecran="3 INGRÉDIENTS… NUTRI-SCORE D",
 voix="Ces chips n'ont que trois ingrédients. Pommes de terre, huile, sel. Et pourtant, Nutri-Score D. Comment c'est possible ? À ton avis, combien de gras pour cent grammes ? Dix, vingt ou trente grammes ? Réponds en commentaire. C'est trente grammes. Près d'un tiers du paquet. Ajoute un virgule trois gramme de sel. Le problème n'est pas la liste d'ingrédients, qui est plutôt propre. C'est la quantité : un paquet ouvert devant la télé part vite. Ces chips sont même parmi les plus simples du rayon. Si tu veux un peu mieux, regarde les chips de Brets, La Paysanne : pommes de terre, huile de tournesol et sel de Guérande, un peu moins de sel, Nutri-Score C. Et le vrai secret : verse ta portion dans un bol, et range le paquet.",
 quiz="Gras pour 100 g de chips Lay's paysanne ? 10, 20 ou 30 g → 30 g",
 alternative="Brets La Paysanne (NS C, NOVA 3, 0 additif) + une portion dans un bol", alt_code="3497917000136", sources=["3168930009030","3497917000136"]),

dict(n=13, produit="Pizza Four à Pierre bolognaise Buitoni", accroche="Question", ecran="SEL : PRESQUE TA JOURNÉE",
 voix="Tu sais ce qu'il y a vraiment dans ta pizza surgelée ? Dans cette Buitoni bolognaise, la farine représente trente et un pour cent, le bœuf huit virgule six pour cent, et la mozzarella deux virgule sept pour cent. Mais le chiffre qui compte, c'est le sel. À ton avis, combien de sel dans la pizza entière ? Un, deux ou presque quatre grammes ? Réponds en commentaire. Presque quatre grammes. L'Organisation mondiale de la santé conseille moins de cinq grammes par jour. Une pizza, et ta journée est presque pleine. Ajoute un amidon modifié : produit ultra-transformé. Une pizza le vendredi soir, pourquoi pas. Mais fais-la toi-même en dix minutes : une pâte, une sauce tomate, une mozzarella. Tu choisis le sel, et la garniture.",
 quiz="Sel dans une pizza Buitoni bolognaise entière (345 g) ? → presque 4 g",
 alternative="Pizza maison : pâte + sauce tomate + mozzarella", alt_code="", sources=["7613039967904"]),

dict(n=14, produit="Cheetos Crispy Ball fromage", accroche="Chiffre choc", ecran="2 EXHAUSTEURS DE GOÛT",
 voix="Deux exhausteurs de goût. C'est le secret des Cheetos Crispy Ball. Le glutamate et l'inosinate disodique. Ils rendent le goût plus intense, et c'est en partie pour ça qu'on a du mal à s'arrêter. À ton avis, combien de gras pour cent grammes ? Dix, vingt ou vingt-huit grammes ? Réponds en commentaire. C'est vingt-huit grammes. Ajoute un virgule sept gramme de sel, un colorant à l'extrait de paprika, et des arômes. Nutri-Score D, produit ultra-transformé. Pour l'apéro, une alternative croustillante qui coûte presque rien : le pop-corn maison. Du maïs à éclater, un filet d'huile, une pincée de sel. Trois ingrédients, et tu choisis toi-même la quantité de sel.",
 quiz="Gras pour 100 g de Cheetos Crispy Ball ? 10, 20 ou 28 g → 28 g",
 alternative="Pop-corn maison : maïs, un filet d'huile, une pincée de sel", alt_code="", sources=["3168930177852"]),

dict(n=15, produit="Lipton Ice Tea saveur pêche", accroche="Négation", ecran="0,12 % DE THÉ",
 voix="Non, ton Ice Tea pêche ne contient presque pas de thé. Sur la liste, l'extrait de thé noir pèse zéro virgule douze pour cent. Et le jus de pêche ? À ton avis, combien ? Un pour cent, cinq pour cent, ou zéro virgule un pour cent ? Réponds en commentaire. C'est zéro virgule un pour cent. Le reste : de l'eau, du sucre, du fructose, des acidifiants, des arômes… et un édulcorant, la stévia. Sucre et édulcorant dans la même bouteille. Au total, cinq additifs, et un produit ultra-transformé. Si tu aimes le thé glacé, fais-le toi-même. Un sachet de thé noir dans une carafe d'eau froide toute la nuit, quelques tranches de pêche, et c'est prêt. Du vrai thé, de vrais fruits, et tu choisis le sucre.",
 quiz="Part de jus de pêche dans Lipton Ice Tea pêche ? 1 %, 5 % ou 0,1 % → 0,1 %",
 alternative="Thé noir infusé à froid + tranches de pêche", alt_code="", sources=["3502110005403"]),

dict(n=16, produit="Special K nature Kellogg's", accroche="Révélation", ecran="15 % DE SUCRE",
 voix="Les céréales qu'on associe à la ligne… contiennent quinze pour cent de sucre. Dans Special K nature, le sucre arrive en troisième ingrédient, juste après le riz et le blé complet. Bonne nouvelle : aucun additif. Mais à ton avis, combien de sel pour cent grammes ? Zéro virgule un, zéro virgule cinq, ou un gramme ? Réponds en commentaire. C'est un gramme. Autant que dans certaines chips. Nutri-Score C. Ce n'est pas un mauvais produit, mais ce n'est pas l'aliment minceur qu'on imagine. L'alternative : les Weetabix. Quatre virgule deux grammes de sucre, quatre-vingt-quinze pour cent de blé complet, Nutri-Score A. Ajoute des fruits rouges pour le goût, et tu as un vrai petit-déjeuner qui tient au corps.",
 quiz="Sel pour 100 g de Special K nature ? 0,1, 0,5 ou 1 g → 1 g",
 alternative="Weetabix (NS A, NOVA 3, 0 additif, 4,2 g de sucre)", alt_code="5010029000023", sources=["5050083739811","5010029000023"]),

dict(n=17, produit="Danonino aux fruits", accroche="Question", ecran="4 ADDITIFS POUR ENFANTS",
 voix="Tu donnes des Danonino aux fruits à tes enfants ? Lis bien la liste. Du lait, du sucre, de la crème, six pour cent de fruits… et des épaississants. Deux amidons transformés, de la gomme de guar, de l'acide citrique. À ton avis, combien d'additifs dans ce petit pot ? Deux, trois ou quatre ? Réponds en commentaire. C'est quatre. Et un pot de cinquante grammes contient six grammes de sucres, plus d'un morceau, dont une bonne partie ajoutée. Résultat : produit ultra-transformé. Le calcium, il est surtout apporté par le lait. Alors garde le lait, et laisse le reste. Un skyr ou un fromage blanc nature, avec des fruits frais écrasés : Nutri-Score A, aucun additif, et les enfants adorent mélanger eux-mêmes.",
 quiz="Combien d'additifs dans un Danonino aux fruits ? 2, 3 ou 4 → 4",
 alternative="Skyr nature (Yoplait : NS A, NOVA 1) + fruits frais écrasés", alt_code="3329770077003", sources=["3033491225284","3329770077003"]),

dict(n=18, produit="Cacahuètes grillées salées Bénénuts", accroche="Chiffre choc", ecran="54 G DE GRAS",
 voix="Cinquante-quatre grammes de gras pour cent grammes. Plus de la moitié du paquet. Mais attention, ce n'est pas forcément une mauvaise nouvelle. Les cacahuètes sont naturellement riches en bonnes graisses, et la liste est courte : cacahuètes, huile de tournesol, sel. Le vrai problème, à ton avis : le gras, le sel, ou la quantité ? Réponds en commentaire. C'est surtout la quantité, et le sel. Un gramme de sel pour cent grammes, et un paquet ouvert à l'apéro, ça part vite. Nutri-Score C. Le bon réflexe ? Garde les cacahuètes, mais enlève le sel. Les Bénénuts grillées non salées : mêmes cacahuètes, zéro sel ajouté, Nutri-Score A. Et sers-toi une petite poignée dans un bol.",
 quiz="Le vrai problème des cacahuètes salées : gras, sel ou quantité ? → surtout la quantité et le sel",
 alternative="Bénénuts grillées non salées (NS A, NOVA 3)", alt_code="3168930003984", sources=["3168930007340","3168930003984"]),

dict(n=19, produit="Knacki Veggie Herta", accroche="Négation", ecran="VÉGÉTAL ≠ NATUREL",
 voix="Non, végétal ne veut pas dire naturel. Dans les Knacki Veggie, le premier ingrédient, c'est l'eau. Ensuite, de l'huile de colza, du gluten de blé, du blanc d'œuf en poudre. Et une longue série d'additifs : conservateurs, gélifiants, épaississants, colorant. À ton avis, combien d'additifs en tout ? Trois, cinq ou sept ? Réponds en commentaire. C'est sept. Produit ultra-transformé. Remplacer la viande, c'est une bonne idée. Mais pas forcément par une saucisse de laboratoire. Si tu veux une saucisse végétale plus simple, regarde les merguez au blé d'Evernat : du seitan, de l'huile de tournesol, des tomates et des épices. Aucun additif, Nutri-Score A. Ou tout simplement, des lentilles et des pois chiches.",
 quiz="Combien d'additifs dans les Knacki Veggie ? 3, 5 ou 7 → 7",
 alternative="Merguez au blé Evernat (NS A, NOVA 3, 0 additif)", alt_code="3396410254025", sources=["7613035937420","3396410254025"]),

dict(n=20, produit="Le pire vs le meilleur : céréales du petit-déj", accroche="Révélation", ecran="LE PIRE VS LE MEILLEUR",
 voix="Céréales du petit-déjeuner : le pire et le meilleur du rayon. En bas du classement : les Frosties. Le sucre est le deuxième ingrédient : trente-sept grammes pour cent grammes. Ensuite, Miel Pops : vingt-deux grammes, et ultra-transformé. À ton avis, combien de sucre dans les Weetabix ? Quatre, douze ou vingt grammes ? Réponds en commentaire. C'est quatre virgule deux grammes. Quatre-vingt-quinze pour cent de blé complet, Nutri-Score A. Et en tête du classement : les flocons d'avoine. Un seul ingrédient, un gramme de sucre, et classés non transformés. Entre les Frosties et les flocons d'avoine, il y a plus de trente fois plus de sucre. Le meilleur bol du matin : des flocons d'avoine, du lait et des fruits.",
 quiz="Sucre pour 100 g de Weetabix ? 4, 12 ou 20 g → 4,2 g",
 alternative="Flocons d'avoine Quaker (NS A, NOVA 1, 1,1 g de sucre)", alt_code="3168930009078", sources=["5059319023342","5059319023762","5010029000023","3168930009078"]),

dict(n=21, produit="Orangina et sa pulpe", accroche="Question", ecran="10 % D'ORANGE",
 voix="Tu bois de l'Orangina pour l'orange ? À ton avis, combien de jus d'orange dans la bouteille ? Dix, trente ou cinquante pour cent ? Réponds en commentaire. C'est dix pour cent. Douze pour cent de jus d'agrumes en tout, à base de concentrés. Le reste, c'est de l'eau gazeuse, du sucre, et un peu de pulpe. Bonne nouvelle : aucun additif. Mauvaise nouvelle : presque neuf grammes de sucre pour cent millilitres. Une canette de trente-trois centilitres, c'est près de six morceaux de sucre. Nutri-Score E. C'est une boisson plaisir, pas un jus de fruits. Si tu veux des bulles et de l'orange : un vrai jus d'orange pressé, coupé avec de l'eau pétillante. Plus de vrai fruit, et tu choisis la dose.",
 quiz="Part de jus d'orange dans Orangina ? 10, 30 ou 50 % → 10 %",
 alternative="Jus d'orange pressé coupé d'eau pétillante", alt_code="", sources=["3124480184344"]),

dict(n=22, produit="Eau Évian (série Eau 3/5)", accroche="Chiffre choc", ecran="80 MG DE CALCIUM",
 voix="Quatre-vingts milligrammes de calcium par litre. Évian est l'une des eaux plates les plus connues. Selon la réglementation, c'est une eau faiblement minéralisée. Par litre, on trouve aussi vingt-six milligrammes de magnésium, six virgule cinq de sodium et trois virgule huit de nitrates. À ton avis, à partir de combien de calcium une eau peut-elle s'appeler calcique ? Cinquante, cent cinquante ou cinq cents milligrammes par litre ? Réponds en commentaire. C'est cent cinquante. Évian n'est donc pas une eau calcique, mais elle en apporte un peu. Peu de sodium, peu de nitrates : c'est une eau équilibrée pour tous les jours. Pour les biberons, vérifie toujours la mention « convient à la préparation des aliments des nourrissons » sur la bouteille, quelle que soit la marque.",
 quiz="À partir de combien de calcium une eau est-elle « calcique » ? 50, 150 ou 500 mg/L → 150 mg/L",
 alternative="Pour les biberons : vérifier la mention « convient à la préparation des aliments des nourrissons »", alt_code="", sources=["3068320080000"]),

dict(n=23, produit="Actimel original", accroche="Négation", ecran="2 MORCEAUX DE SUCRE",
 voix="Non, un Actimel, ce n'est pas juste du lait et des ferments. Le troisième ingrédient, c'est le sucre. Dix virgule huit grammes pour cent grammes. À ton avis, combien de morceaux de sucre dans une petite bouteille ? Un, deux ou trois ? Réponds en commentaire. Plus de deux. Pour un geste santé du matin, ça fait beaucoup. Et l'allégation sur les défenses immunitaires ? Elle repose sur les vitamines B6 et D ajoutées, pas sur les ferments eux-mêmes. Nutri-Score E, produit ultra-transformé. Les ferments, eux, tu les trouves aussi dans un simple yaourt nature. Un Activia nature, par exemple : quatre grammes de sucres, ceux du lait, et classé non transformé. Les ferments, sans les deux morceaux de sucre.",
 quiz="Morceaux de sucre dans un Actimel (100 g) ? 1, 2 ou 3 → plus de 2",
 alternative="Yaourt nature (Activia nature : NS B, NOVA 1)", alt_code="3033491147067", sources=["3033491213205","3033491147067"]),

dict(n=24, produit="Fraises Tagada Haribo", accroche="Révélation", ecran="ROUGE… GRÂCE À UN INSECTE",
 voix="La couleur rouge des Fraises Tagada… vient en partie d'un insecte. Sur la liste, on lit « carmins » : c'est un colorant extrait de la cochenille, un petit insecte. À côté, de la curcumine et des carotènes. À ton avis, combien de sucre pour cent grammes de Fraises Tagada ? Cinquante, soixante ou soixante-quatorze grammes ? Réponds en commentaire. C'est soixante-quatorze grammes. Sucre, sirop de glucose, gélatine animale. Pas une seule fraise dans la liste, seulement un arôme. Nutri-Score E, ultra-transformé. Un bonbon reste un bonbon : à garder pour les occasions. Pour une envie de sucré au quotidien, des fraises fraîches en saison, ou quelques abricots secs. Sucrés aussi, mais avec des fibres et de vrais fruits.",
 quiz="Sucre pour 100 g de Fraises Tagada ? 50, 60 ou 74 g → 74 g",
 alternative="Fraises fraîches ou abricots secs", alt_code="", sources=["3103220009079"]),

dict(n=25, produit="Jambon supérieur Fleury Michon", accroche="Question", ecran="NITRITE OU PAS ?",
 voix="Tu achètes ce jambon supérieur Fleury Michon ? Regarde la fin de la liste. Antioxydant : ascorbate de sodium. Conservateur : nitrite de sodium, le E250. À ton avis, à quoi sert le nitrite dans le jambon ? À la conservation, à la couleur rose, ou les deux ? Réponds en commentaire. Les deux. Sans nitrite, le jambon cuit serait plutôt gris. Le problème : en 2022, l'Anses a confirmé le lien entre nitrites et risque de cancer colorectal, et recommande d'en réduire l'exposition. La bonne nouvelle ? La même marque fait mieux. Le jambon Le Supérieur sans nitrite de Fleury Michon : conservé avec du vinaigre et des bouillons de légumes, sans nitrite. Même rayon, même marque, il suffit de regarder l'étiquette.",
 quiz="À quoi sert le nitrite dans le jambon ? conservation, couleur ou les deux → les deux",
 alternative="Fleury Michon Le Supérieur sans nitrite", alt_code="3302740104091", sources=["3095759526014","3302740104091"]),

dict(n=26, produit="Tic Tac menthe", accroche="Chiffre choc", ecran="94,5 % DE SUCRE",
 voix="Quatre-vingt-quatorze virgule cinq pour cent de sucre. Un Tic Tac, c'est presque du sucre pur. Le premier ingrédient : le sucre. Ensuite, de la maltodextrine et du fructose. Trois sucres sur les trois premiers ingrédients. À ton avis, pourquoi la marque peut-elle afficher moins de deux calories par pastille ? Réponds en commentaire. Parce qu'une pastille pèse moins d'un demi-gramme. Le calcul est juste, mais personne n'en mange une seule. Ajoute trois additifs, dont de la cire de carnauba pour l'enrobage. Nutri-Score E. Si tu veux de la fraîcheur sans sucre, les pastilles Ricola menthe sans sucre sont faites à l'isomalt et aux plantes, Nutri-Score B. Attention, en grande quantité, ce type de sucre peut être laxatif.",
 quiz="Pourquoi « moins de 2 calories » par Tic Tac ? → une pastille pèse moins d'un demi-gramme",
 alternative="Ricola menthe sans sucre (NS B) — avec modération (isomalt)", alt_code="7610700023082", sources=["8000500166697","7610700023082"]),

dict(n=27, produit="Capri-Sun Multivitamin", accroche="Négation", ecran="PAS UN JUS DE FRUITS",
 voix="Non, un Capri-Sun, ce n'est pas un jus de fruits. À ton avis, combien de jus dans la poche ? Douze, cinquante ou cent pour cent ? Réponds en commentaire. C'est douze pour cent, à base de concentrés. Le premier ingrédient, c'est l'eau de source. Ensuite, le jus, puis du sucre, et des vitamines ajoutées. Une poche de vingt centilitres, c'est plus de quatorze grammes de sucre, près de trois morceaux. Les vitamines ajoutées donnent une image saine, mais elles ne compensent pas le sucre. Nutri-Score D, ultra-transformé. Pour la gourde du goûter : un jus cent pour cent pur jus, coupé à moitié avec de l'eau. Plus de vrai fruit, deux fois moins de sucre que le jus pur, et aucun ajout.",
 quiz="Part de jus dans un Capri-Sun Multivitamin ? 12, 50 ou 100 % → 12 %",
 alternative="Jus 100 % pur jus coupé à moitié avec de l'eau", alt_code="", sources=["4000177158319"]),

dict(n=28, produit="Thé Detox Kusmi Tea (série Thés 2/3)", accroche="Révélation", ecran="« DETOX » ?",
 voix="Ce thé s'appelle Detox. Mais qu'est-ce qu'il détoxifie vraiment ? Dans la boîte : du maté, du thé vert aromatisé citron et de la citronnelle. Une infusion agréable, et pas d'additif. À ton avis, quels organes s'occupent vraiment de détoxifier ton corps ? Réponds en commentaire. Le foie et les reins. Aucune allégation « détox » n'est validée par l'Union européenne pour un aliment ou une boisson. « Detox », ici, c'est le nom du produit, pas une promesse de santé. Et le maté comme le thé vert contiennent de la caféine : à éviter le soir. Si tu aimes ce goût, garde-le, c'est un bon thé. Mais pour vraiment aider ton corps : de l'eau, des légumes, du sommeil. C'est moins vendeur, mais c'est ce qui marche.",
 quiz="Quels organes détoxifient le corps ? → le foie et les reins",
 alternative="Garder le thé pour le goût ; eau, légumes et sommeil pour le corps", alt_code="", sources=["3585803000442"]),

dict(n=29, produit="Kiri crème", accroche="Question", ecran="32 % DE CRÈME",
 voix="Kiri, c'est du fromage ou de la crème ? Regarde la liste. Lait pasteurisé : cinquante-trois pour cent. Crème : trente-deux pour cent. À ton avis, combien de graisses saturées pour cent grammes ? Cinq, dix ou presque vingt grammes ? Réponds en commentaire. Dix-neuf virgule cinq grammes. Plus un virgule trois gramme de sel. Bonne nouvelle : aucun additif. Mais Nutri-Score D, et classé ultra-transformé à cause des concentrés de protéines et de minéraux du lait. Un Kiri dans la boîte à goûter de temps en temps, ce n'est pas grave. Pour tous les jours, un fromage frais plus léger, comme un fromage blanc nature : beaucoup moins gras, Nutri-Score A, et il se tartine aussi.",
 quiz="Graisses saturées pour 100 g de Kiri ? 5, 10 ou près de 20 g → 19,5 g",
 alternative="Fromage blanc nature (Nutri-Score A)", alt_code="3596710543823", sources=["3073781131888","3596710543823"]),

dict(n=30, produit="Pains au chocolat Pasquier", accroche="Chiffre choc", ecran="4 ADDITIFS",
 voix="Quatre additifs dans un pain au chocolat. Un vrai pain au chocolat, c'est de la farine, du beurre, du chocolat, de la levure. Dans celui de Pasquier, on trouve en plus de l'huile de colza, des émulsifiants, dont le E471, de la gomme de guar et de l'acide ascorbique. À ton avis, combien de graisses saturées dans un seul pain au chocolat ? Deux, quatre ou huit grammes ? Réponds en commentaire. Environ quatre virgule cinq grammes. Et plus de six grammes de sucre. Les mono- et diglycérides d'acides gras, le E471, ont été associés à un risque cardiovasculaire plus élevé dans une étude française de 2023. Pour le week-end, préfère une boulangerie artisanale : la recette est souvent plus courte. Et demande-leur comment ils les font.",
 quiz="Graisses saturées dans un pain au chocolat Pasquier (45 g) ? 2, 4 ou 8 g → environ 4,5 g",
 alternative="Pain au chocolat de boulangerie artisanale (recette souvent plus courte)", alt_code="", sources=["3256540001008"]),

dict(n=31, produit="Mayonnaise de Dijon Amora", accroche="Négation", ecran="LE JAUNE ? DES COLORANTS",
 voix="Non, le jaune de ta mayonnaise ne vient pas que des œufs. Dans la mayonnaise de Dijon Amora, le jaune d'œuf ne représente que cinq virgule un pour cent. Et à la fin de la liste, on trouve deux colorants. À ton avis, lesquels ? Réponds en commentaire. La lutéine et l'extrait de paprika. Ils donnent la belle couleur jaune. Ajoute du sucre, un arôme et de la gomme xanthane, un épaississant. Soixante-dix grammes de gras pour cent grammes : c'est normal pour une mayonnaise, c'est surtout de l'huile. Mais trois additifs, et produit ultra-transformé. La mayonnaise maison, c'est deux minutes : un jaune d'œuf, une cuillère de moutarde, de l'huile, et un fouet. Trois ingrédients, et la couleur vient de l'œuf.",
 quiz="Quels colorants dans la mayonnaise Amora ? → lutéine et extrait de paprika",
 alternative="Mayonnaise maison : jaune d'œuf, moutarde, huile", alt_code="", sources=["8711200548002"]),

dict(n=32, produit="Oreo Original", accroche="Révélation", ecran="PAS DE CRÈME DANS LA CRÈME",
 voix="La crème blanche des Oreo… ne contient pas de crème. Elle est faite surtout de sucre et d'huiles végétales, de palme et de palmiste. Pas une goutte de lait. À ton avis, combien de cacao dans le biscuit ? Quatre, dix ou vingt pour cent ? Réponds en commentaire. C'est quatre virgule six pour cent, du cacao maigre. Trente-cinq grammes de sucre pour cent grammes, du sirop de glucose-fructose, et quatre additifs. Trois Oreo, c'est plus de deux morceaux de sucre. Nutri-Score E, ultra-transformé. Envie d'un biscuit pour le café ? Les Gerblé gingembre citron : farine complète, sucre de canne, un seul additif, Nutri-Score B. Moins de sucre, plus de fibres, et toujours le plaisir du biscuit.",
 quiz="Part de cacao dans les Oreo ? 4, 10 ou 20 % → 4,6 %",
 alternative="Gerblé gingembre saveur citron (NS B, NOVA 3)", alt_code="3175681257566", sources=["7622300336738","3175681257566"]),

dict(n=33, produit="Red Bull", accroche="Question", ecran="L'ÉNERGIE VIENT D'OÙ ?",
 voix="Red Bull donne des ailes… mais l'énergie, elle vient d'où ? À ton avis : de la taurine, du sucre, ou de la caféine ? Réponds en commentaire. Surtout du sucre et de la caféine. Onze grammes de sucre pour cent millilitres : une canette de vingt-cinq centilitres, c'est plus de cinq morceaux. Et environ quatre-vingts milligrammes de caféine, à peu près un expresso. Ajoute des acidifiants, des colorants, des arômes. Nutri-Score E, ultra-transformé. La canette indique elle-même qu'elle est déconseillée aux enfants et aux femmes enceintes. Si tu as besoin d'un coup de boost : un expresso et un grand verre d'eau. La même caféine, sans les cinq morceaux de sucre.",
 quiz="D'où vient l'énergie du Red Bull ? taurine, sucre ou caféine → surtout le sucre et la caféine",
 alternative="Un expresso + un grand verre d'eau", alt_code="", sources=["9002490205973"]),

dict(n=34, produit="Eau Mont Roucous (série Eau 4/5)", accroche="Chiffre choc", ecran="PRESQUE AUCUN MINÉRAL",
 voix="Deux virgule quatre milligrammes de calcium par litre. Mont Roucous est l'une des eaux les moins minéralisées de France. Par litre, on trouve aussi zéro virgule cinq milligramme de magnésium, trois de sodium et trois de nitrates. À ton avis, pour qui ce type d'eau est-il le plus adapté ? Les sportifs, les bébés, ou les personnes qui manquent de calcium ? Réponds en commentaire. Les bébés. Une eau très peu minéralisée et pauvre en nitrates est adaptée à la préparation des biberons, avec la mention prévue sur la bouteille. Pour un adulte, c'est une eau très légère, mais elle n'apporte presque pas de minéraux. Le bon réflexe : Mont Roucous pour bébé, et pour toi, alterne avec une eau plus riche.",
 quiz="Pour qui une eau très peu minéralisée est-elle la plus adaptée ? → les bébés (biberons)",
 alternative="Alterner avec une eau plus minéralisée pour les adultes", alt_code="", sources=["3257971080617"]),

dict(n=35, produit="Mini Babybel Original", accroche="Négation", ecran="PAS SI MAL, EN FAIT",
 voix="Non, le Babybel n'est pas un mauvais fromage. Regarde la liste : lait pasteurisé à quatre-vingt-dix-huit pour cent, sel, ferments lactiques, coagulant. Quatre ingrédients, aucun additif. À ton avis, alors pourquoi a-t-il un Nutri-Score D ? Réponds en commentaire. À cause des graisses saturées et du sel, comme la plupart des fromages. Quinze virgule cinq grammes de graisses saturées et un virgule sept gramme de sel pour cent grammes. C'est le fromage, pas la recette. Le vrai point faible : l'emballage individuel, la cire et le prix au kilo. Garde-le pour la boîte à goûter si tu veux. À la maison, un morceau de fromage à la coupe fait pareil, sans emballage. Et un fromage, ça se mange en petite portion.",
 quiz="Pourquoi le Babybel a-t-il un Nutri-Score D ? → graisses saturées et sel, comme la plupart des fromages",
 alternative="Un morceau de fromage à la coupe, en petite portion", alt_code="", sources=["3073781177916"]),

dict(n=36, produit="Crème de coco Kara", accroche="Révélation", ecran="2 STABILISANTS",
 voix="Ta crème de coco contient des stabilisants. Dans la Kara, il y a quatre-vingt-dix-neuf virgule sept pour cent de crème de coco… et deux additifs : le E466 et le E415. À ton avis, à quoi servent-ils ? Réponds en commentaire. À garder une texture lisse, pour que la graisse ne remonte pas. Résultat : produit ultra-transformé. Côté nutrition, vingt-cinq grammes de graisses saturées pour cent grammes, c'est normal pour de la coco. Pas besoin de stabilisant pour cuisiner. La crème de coco Real Thai, par exemple : extrait de noix de coco et eau, c'est tout. Aucun additif, classée non transformée, Nutri-Score B. Si la graisse remonte, secoue la boîte avant de l'ouvrir. C'est le signe qu'il n'y a rien d'ajouté.",
 quiz="À quoi servent les stabilisants E466 et E415 ? → garder une texture lisse",
 alternative="Crème de coco Real Thai (NS B, NOVA 1, 0 additif)", alt_code="8858135003135", sources=["8886303221012","8858135003135"]),

dict(n=37, produit="Pasta Box fusilli bolognaise Sodebo", accroche="Question", ecran="NUTRI-SCORE B… ET ?",
 voix="La Pasta Box affiche un Nutri-Score B. Alors, c'est sain ? Pas si simple. À ton avis, pourquoi est-elle quand même classée ultra-transformée ? Réponds en commentaire. À cause de ses conservateurs : du sorbate de potassium et des acétates. Ils permettent de garder des pâtes déjà cuites plusieurs semaines au frais. Le Nutri-Score regarde le sucre, le sel, le gras, les fibres. Il ne regarde pas les additifs. C'est pour ça qu'il faut toujours regarder les deux. Une box, c'est aussi un virgule huit gramme de sel. Pour un repas rapide au bureau, il existe des plats sans additif. Le Façon Chili de Céréal Bio, par exemple : haricots rouges, soja, tomate, Nutri-Score A. Ou tes propres pâtes de la veille, dans une boîte.",
 quiz="Pourquoi la Pasta Box est-elle ultra-transformée malgré un Nutri-Score B ? → ses conservateurs",
 alternative="Céréal Bio Façon Chili (NS A, NOVA 3, 0 additif) ou tes pâtes de la veille", alt_code="3175681210981", sources=["3242272252054","3175681210981"]),

dict(n=38, produit="Monster Energy", accroche="Chiffre choc", ecran="8 MORCEAUX DE SUCRE",
 voix="Huit morceaux de sucre dans une seule canette. Monster Energy, c'est huit virgule quatre grammes de sucre pour cent millilitres, et la canette fait cinquante centilitres. Plus de quarante grammes. À ton avis, combien d'additifs ? Trois, cinq ou sept ? Réponds en commentaire. C'est sept. Des conservateurs, des acidifiants, un colorant, et même un édulcorant, le sucralose, en plus du sucre. Ajoute environ cent soixante milligrammes de caféine, l'équivalent de deux expressos. Nutri-Score E, ultra-transformé. La canette est déconseillée aux enfants et aux femmes enceintes. Si tu as besoin de tenir : un café, et de l'eau. Deux expressos, c'est la même caféine, sans les huit morceaux de sucre.",
 quiz="Combien d'additifs dans un Monster Energy ? 3, 5 ou 7 → 7",
 alternative="Un café + de l'eau", alt_code="", sources=["5060335632302"]),

dict(n=39, produit="Cruesli chocolat noisette Quaker", accroche="Négation", ecran="B… MAIS SUCRÉ",
 voix="Non, un Nutri-Score B ne veut pas dire peu sucré. Dans le Cruesli chocolat noisette, l'avoine complète arrive en premier, c'est vrai. Mais juste après le blé, il y a du sirop de glucose, de l'huile, du sucre et du chocolat fourré praliné. À ton avis, combien de sucre pour cent grammes ? Cinq, treize ou vingt grammes ? Réponds en commentaire. C'est treize grammes. Ajoute trois additifs, dont des émulsifiants, et un classement ultra-transformé. Or, dans la grande étude française NutriNet-Santé, une consommation élevée d'émulsifiants a été associée à un risque accru de maladies cardiovasculaires. Le Nutri-Score B, il le doit surtout à ses fibres. L'alternative maison prend trente secondes : des flocons d'avoine, une poignée de noisettes concassées, et deux carrés de chocolat noir râpé. Le même croquant chocolat noisette, sans sirop ni additif.",
 quiz="Sucre pour 100 g de Cruesli chocolat noisette ? 5, 13 ou 20 g → 13 g",
 alternative="Flocons d'avoine + noisettes concassées + chocolat noir râpé", alt_code="3168930009078", sources=["3168930009788","3168930009078"]),

dict(n=40, produit="La Vache qui rit", accroche="Révélation", ecran="UN FROMAGE… REFONDU",
 voix="La Vache qui rit, c'est un fromage… fait avec d'autres fromages. Le premier ingrédient, c'est du lait écrémé réhydraté, donc de la poudre de lait et de l'eau. Ensuite, des fromages, du beurre, des protéines de lait. À ton avis, qu'est-ce qui permet de tout faire fondre ensemble ? Réponds en commentaire. Des sels de fonte : des polyphosphates, le E452. Ce sont des phosphates ajoutés. L'Agence européenne de sécurité des aliments a prévenu : chez les enfants, l'apport total en phosphates peut dépasser la dose jugée sûre. Et pour les reins fragiles, la prudence est de mise. Résultat : un vrai fromage fondu, mais ultra-transformé. Un virgule sept gramme de sel pour cent grammes, et Nutri-Score D. Les enfants l'adorent, et une portion de temps en temps, ça va. Pour tous les jours, un morceau de comté ou d'emmental : du lait, du sel, des ferments, de la présure. Le fromage, tout simplement.",
 quiz="Qu'est-ce qui fait fondre La Vache qui rit ? → des sels de fonte (polyphosphates E452)",
 alternative="Un morceau de comté ou d'emmental", alt_code="", sources=["3073781192186"]),

dict(n=41, produit="Eau Wattwiller (série Eau 5/5)", accroche="Question", ecran="3 MG DE SODIUM",
 voix="Tu connais Wattwiller ? C'est une eau minérale d'Alsace, au pied des Vosges. Selon sa fiche, par litre : trente-cinq milligrammes de calcium, onze de magnésium, trois de sodium, et quasiment pas de nitrates. À ton avis, pour qui une eau très pauvre en sodium est-elle intéressante ? Réponds en commentaire. Pour les personnes qui doivent limiter le sel, sur conseil de leur médecin. Trop de sodium fait monter la tension artérielle, un facteur majeur d'AVC et d'infarctus. Wattwiller est très en dessous du seuil de vingt milligrammes. Pour finir cette série : il n'y a pas une meilleure eau pour tout le monde. Bébé : très peu minéralisée. Régime sans sel : peu de sodium. Besoin de calcium ou de magnésium : une eau riche. Le bon réflexe : lis le tableau des minéraux, et alterne.",
 quiz="Pour qui une eau très pauvre en sodium ? → les personnes qui doivent limiter le sel",
 alternative="Lire le tableau des minéraux et alterner selon ses besoins", alt_code="", sources=["3448781100002"]),

dict(n=42, produit="Fanta Orange", accroche="Chiffre choc", ecran="9 ADDITIFS",
 voix="Neuf additifs dans une canette de Fanta Orange. Et seulement cinq pour cent de jus d'orange. À ton avis, combien d'édulcorants en plus du sucre ? Zéro, un ou deux ? Réponds en commentaire. C'est deux : l'acésulfame K et le sucralose. Du sucre et des édulcorants dans la même boisson. Dans l'étude NutriNet-Santé, l'acésulfame K et le sucralose ont été associés à un risque plus élevé de maladies coronariennes. Ajoute des acidifiants, un conservateur, un colorant et un épaississant. Huit grammes de sucre pour cent millilitres : une canette, c'est plus de cinq morceaux. Nutri-Score E, ultra-transformé. Un Fanta de temps en temps à une fête, ça arrive. Mais pour le goût de l'orange avec des bulles, presse une orange dans un verre d'eau pétillante. Du vrai fruit, et zéro additif.",
 quiz="Combien d'édulcorants dans le Fanta Orange, en plus du sucre ? 0, 1 ou 2 → 2",
 alternative="Orange pressée + eau pétillante", alt_code="", sources=["5449000335906"]),

dict(n=43, produit="Confiture fraises Bonne Maman", accroche="Négation", ecran="PAS QUE DES FRAISES",
 voix="Non, cette confiture n'est pas juste des fraises. Cinquante-neuf pour cent de sucre. Et dans les trois premiers ingrédients, il y a deux sucres : du sucre, et du sucre roux de canne. Combien de cuillères à soupe pour atteindre la limite idéale de sucre de l'OMS pour la journée ? Réponds en commentaire. Deux. Une cuillère, c'est environ douze grammes de sucre, deux morceaux et demi. Selon l'OMS, trop de sucres ajoutés favorise les caries et la prise de poids, qui augmente le risque de diabète de type deux. Une tartine le dimanche, ça va. Tous les matins, c'est autre chose. L'alternative : Andros, cent pour cent issu des fruits. Trente-six grammes de sucre au lieu de cinquante-neuf, soit environ quarante pour cent de moins. Le sucre vient de la pomme et de la caroube : ça reste sucré, donc sans excès.",
 quiz="Combien de cuillères de confiture pour atteindre la limite idéale de l'OMS ? → 2",
 alternative="Andros 100 % issu des fruits (36 g de sucre au lieu de 59)", alt_code="3608580105039", sources=["3608580110477","3608580105039"]),

dict(n=44, produit="Petits Filous à boire", accroche="Révélation", ecran="7,9 % DE SUCRE AJOUTÉ",
 voix="Ce petit yaourt à boire pour enfants contient sept virgule neuf pour cent de sucre ajouté. C'est écrit en deuxième position sur la liste, juste après le lait. À ton avis, combien de sucres au total pour cent grammes, avec ceux du lait ? Cinq, huit ou dix grammes et demi ? Réponds en commentaire. Dix virgule cinq grammes. Plus de deux morceaux pour cent grammes. Ajoute un arôme, et le produit est classé ultra-transformé. Nutri-Score D. Chez l'enfant, l'excès de sucre favorise les caries et le surpoids. La vitamine D ajoutée, c'est bien, mais elle ne compense pas le sucre. Pour un goûter laitier, mixe un yaourt nature avec une banane bien mûre : c'est sucré naturellement, à boire à la paille, et les enfants ne voient pas la différence.",
 quiz="Sucres totaux pour 100 g de Petits Filous à boire ? 5, 8 ou 10,5 g → 10,5 g",
 alternative="Yaourt nature mixé avec une banane mûre", alt_code="3560070845408", sources=["3329770064065","3560070845408"]),

dict(n=45, produit="Thé Yellow Label Lipton (série Thés 3/3)", accroche="Question", ecran="THÉINE = CAFÉINE ?",
 voix="Tu bois du thé pour éviter le café ? Petite question. Théine et caféine : c'est la même molécule, ou pas ? Réponds en commentaire. C'est exactement la même molécule. Le thé noir, comme ce Yellow Label de Lipton, contient de la caféine, en général moins qu'un café, mais pas zéro. Deuxième chose à savoir : les tanins du thé freinent l'absorption du fer des végétaux. Si tu manques de fer, bois ton thé à distance des repas. Côté sachet : dans la plupart des sachets classiques, ce sont de petits fragments de feuilles, qui infusent vite et plus fort. Le thé reste une excellente boisson, sans sucre ni calorie. Si tu veux plus de goût, essaie le thé en vrac, en feuilles entières.",
 quiz="Théine et caféine, même molécule ? → oui",
 alternative="Thé en vrac (feuilles entières), bu à distance des repas si carence en fer", alt_code="", sources=["8720608603145"]),

dict(n=46, produit="Le petit Gerblé nature", accroche="Chiffre choc", ecran="18 % DE SUCRE",
 voix="Dix-huit pour cent de sucre dans un biscuit qu'on croit diététique. Le petit Gerblé nature, c'est de la farine, du sucre non raffiné, de l'huile de colza, des flocons de blé complet et du germe de blé. Une recette assez simple, et un seul additif, la poudre à lever. À ton avis, le sucre non raffiné, c'est moins sucré que le sucre blanc ? Réponds en commentaire. Non. Pour ton corps, c'est du sucre, presque pareil. Et l'excès de sucre, sous toutes ses formes, favorise la prise de poids et le diabète de type deux. Nutri-Score C. C'est l'un des biscuits les plus corrects du rayon. Mais un biscuit reste un biscuit. Pour une collation qui tient vraiment : une pomme et une petite poignée d'amandes. Des fibres, des bonnes graisses, et aucun sucre ajouté.",
 quiz="Le sucre non raffiné est-il moins sucré que le sucre blanc ? → non",
 alternative="Une pomme + une petite poignée d'amandes", alt_code="", sources=["3175681280502"]),

dict(n=47, produit="Pom'Potes pomme", accroche="Négation", ecran="99,7 % POMME… MAIS",
 voix="Non, une compote à boire, ce n'est pas tout à fait un fruit. Pom'Potes pomme, c'est quatre-vingt-dix-neuf virgule sept pour cent de pomme, sans sucre ajouté, Nutri-Score A. Plutôt bien. À ton avis, alors pourquoi est-elle classée ultra-transformée ? Réponds en commentaire. À cause de l'arôme naturel de pomme ajouté. Une grande synthèse publiée dans le BMJ en 2024 associe les aliments ultra-transformés à trente-deux problèmes de santé, dont le diabète de type deux et les maladies cardiovasculaires. Ici, le risque reste faible : c'est presque que de la pomme. Et une compote lisse, ça se boit en quelques secondes : moins de fibres actives, et le sucre de la pomme passe plus vite dans le sang. On ne mâche pas, donc on est moins rassasié. Pour un goûter en balade, c'est une solution pratique, bien meilleure qu'un gâteau. Mais à la maison, rien ne remplace la pomme entière. Croquée, avec sa peau, elle nourrit et rassasie vraiment.",
 quiz="Pourquoi Pom'Potes pomme est-elle ultra-transformée ? → l'arôme naturel de pomme ajouté",
 alternative="La pomme entière, croquée avec la peau", alt_code="", sources=["3021769505602"]),

dict(n=48, produit="Extrait de vanille Dr. Oetker", accroche="Révélation", ecran="TA VANILLE EST-ELLE VANILLE ?",
 voix="Ta vanille n'a peut-être jamais vu une gousse. Sur les étiquettes, il y a quatre mentions, et elles ne veulent pas dire la même chose. « Extrait de vanille » : obtenu à partir de gousses de vanille. « Arôme naturel de vanille » : au moins quatre-vingt-quinze pour cent doit venir de la vanille. « Arôme naturel » tout court : il peut venir d'autre chose que la vanille. Et « vanilline » : une molécule, souvent fabriquée sans vanille. À ton avis, qu'est-ce qu'il y a dans le Nutella ? De la vanille, ou de la vanilline ? Réponds en commentaire. De la vanilline. Pour tes gâteaux, cherche la mention « extrait de vanille », comme sur cette bouteille Dr. Oetker, ou utilise une gousse. Le goût n'a rien à voir.",
 quiz="Dans le Nutella : vanille ou vanilline ? → vanilline",
 alternative="Un vrai extrait de vanille ou une gousse", alt_code="", sources=["5410231082921","3017620422003"]),

dict(n=49, produit="Nutella", accroche="Question", ecran="13 % DE NOISETTES",
 voix="Tu sais combien de noisettes il y a dans le Nutella ? À ton avis : treize, trente ou cinquante pour cent ? Réponds en commentaire. C'est treize pour cent. Le premier ingrédient, c'est le sucre : cinquante-six pour cent. Le deuxième, c'est l'huile de palme. Le cacao maigre, lui, ne pèse que sept virgule quatre pour cent. L'huile de palme est riche en graisses saturées : en excès, elles font monter le mauvais cholestérol, un facteur de risque cardiovasculaire. Une portion de quinze grammes, c'est déjà plus d'un morceau et demi de sucre, et personne ne s'arrête à quinze grammes. Nutri-Score E. Une tartine de temps en temps, c'est un plaisir. Pour une version maison : de la purée de noisettes cent pour cent, une cuillère de cacao non sucré et un peu de miel. Plus de noisettes que de sucre, et zéro huile de palme.",
 quiz="Part de noisettes dans le Nutella ? 13, 30 ou 50 % → 13 %",
 alternative="Maison : purée de noisettes 100 % + cacao non sucré + un peu de miel", alt_code="", sources=["3017620422003"]),

dict(n=50, produit="Le pire vs le meilleur : yaourts pour enfants", accroche="Chiffre choc", ecran="LE PIRE VS LE MEILLEUR",
 voix="Sept virgule neuf pour cent de sucre ajouté. C'est ce qu'on trouve dans un Yop parfum vanille, en deuxième ingrédient, juste après le lait. Classé ultra-transformé, Nutri-Score E. Or, chez l'enfant, l'excès de sucre favorise les caries et le surpoids. Au milieu du rayon : le Danonino aux fruits, avec du sucre et quatre additifs. À ton avis, combien de sucres dans un yaourt nature au lait entier ? Zéro, quatre ou dix grammes ? Réponds en commentaire. Quatre grammes, et ce sont les sucres naturels du lait. Lait entier, poudre de lait, ferments : trois ingrédients, aucun additif, Nutri-Score B. Le meilleur yaourt pour enfants, c'est un yaourt nature. Et pour le goût, ajoute toi-même une banane écrasée ou un peu de compote. Tu décides du sucre, pas l'industriel.",
 quiz="Sucres dans un yaourt nature au lait entier ? 0, 4 ou 10 g → 4 g (sucres du lait)",
 alternative="Yaourt nature au lait entier (NS B, 0 additif) + fruit écrasé", alt_code="3560070845408", sources=["3329770063297","3033491225284","3560070845408"]),
]

CTA = {
 "instagram": "Et toi, tu as trouvé ? Réponds en commentaire, et je t'envoie mon guide gratuit pour décrypter n'importe quelle étiquette.",
 "tiktok": "Mon guide gratuit pour décrypter n'importe quelle étiquette est dans ma bio.",
 "youtube": "Mon guide gratuit pour décrypter n'importe quelle étiquette : le lien est sur ma chaîne.",
}

# Astuce étiquette lue juste avant la fin (elle renvoie au guide gratuit).
ASTUCES = {
 "ordre": "Et retiens cette astuce : sur une étiquette, les ingrédients sont toujours classés du plus présent au moins présent. Si le sucre arrive dans les trois premiers, c'est un produit sucré, quoi que dise l'emballage.",
 "sucres": "Et retiens cette astuce : méfie-toi des sucres cachés. Sirop de glucose, dextrose, fructose, maltodextrine… ce sont tous des sucres, sous un autre nom. Plus il y en a dans la liste, plus le produit est sucré.",
 "portion": "Et retiens cette astuce : compare toujours les valeurs pour cent grammes, jamais pour une portion. La portion, c'est la marque qui la choisit, et elle est souvent plus petite que ce qu'on mange vraiment.",
 "nutriscore": "Et retiens cette astuce : le Nutri-Score compare les produits d'un même rayon. Une bonne note veut dire mieux que les autres produits du rayon, pas forcément sain.",
 "nova": "Et retiens cette astuce : le classement NOVA ne regarde pas les calories, il regarde la transformation. Un produit NOVA quatre contient des ingrédients qu'on n'a pas dans sa cuisine : arômes, amidons modifiés, additifs.",
 "codes_e": "Et retiens cette astuce : les codes E, ce sont les additifs. Tous ne sont pas dangereux, mais plus la liste est longue, plus le produit est transformé. Moins de codes E, c'est souvent bon signe.",
 "marketing": "Et retiens cette astuce : le devant du paquet, c'est de la publicité. Le dos du paquet, avec la liste des ingrédients et le tableau nutritionnel, c'est ce que la loi oblige à écrire. C'est là qu'il faut regarder.",
 "eau": "Et retiens cette astuce : sur une bouteille d'eau, regarde le calcium, le magnésium, le sodium et les nitrates, en milligrammes par litre. Moins de vingt de sodium : adaptée à un régime pauvre en sel. Plus de cent cinquante de calcium : eau calcique.",
}
ASTUCE_PAR_VIDEO = {1:"sucres",2:"eau",3:"codes_e",4:"sucres",5:"portion",6:"codes_e",7:"ordre",8:"nova",9:"marketing",10:"sucres",
 11:"nova",12:"portion",13:"marketing",14:"codes_e",15:"ordre",16:"marketing",17:"codes_e",18:"portion",19:"nova",20:"ordre",
 21:"marketing",22:"marketing",23:"sucres",24:"ordre",25:"codes_e",26:"sucres",27:"ordre",28:"marketing",29:"nova",30:"codes_e",
 31:"ordre",32:"sucres",33:"portion",34:"eau",35:"nutriscore",36:"nova",37:"nova",38:"portion",39:"nutriscore",40:"nova",
 41:"marketing",42:"codes_e",43:"ordre",44:"sucres",45:"marketing",46:"sucres",47:"nova",48:"marketing",49:"ordre",50:"portion"}

CTA = {
 "instagram": "Toutes ces astuces sont dans mon guide gratuit pour décrypter n'importe quelle étiquette. Écris-moi un commentaire, et je te l'envoie en message privé.",
 "tiktok": "Toutes ces astuces sont dans mon guide gratuit pour décrypter n'importe quelle étiquette. Le lien est dans ma bio.",
 "youtube": "Toutes ces astuces sont dans mon guide gratuit pour décrypter n'importe quelle étiquette. Le lien est sur ma chaîne.",
}

def voix_complete(d, reseau="tiktok"):
    return d["voix"] + " " + ASTUCES[ASTUCE_PAR_VIDEO[d["n"]]] + " " + CTA[reseau]
