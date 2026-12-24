import json, soundfile as sf
W=json.load(open('words.json'))
dur={p:round(len(sf.read(f'vo/c_{p}.wav')[0])/24000,2) for p in W}
def T(p,word,n=1):
    c=0
    for w,s,e in W[p]:
        if w.strip(".,?!«»:'-").startswith(word):
            c+=1
            if c==n: return round(s,2)
    raise Exception((p,word,n))
def sh(t,img,**k): d={"t":t,"img":img}; d.update(k); return d
def lt(a,b,t,s): return {"k":"lt","a":a,"b":b,"text":t,"sub":s}
def big(a,b,t,s,q=False): return {"k":"big","a":a,"b":b,"text":t,"sub":s,"q":q}
def st(a,b,t,r,s): return {"k":"stat","a":a,"b":b,"text":t,"rows":r,"sub":s}
def tl(a,b,t,r,s): return {"k":"tl","a":a,"b":b,"text":t,"rows":r,"sub":s}
P={}
p='partA'; d=dur[p]
P[p]={"dur":d,"fadein":True,"shots":[sh(0,"aly"),sh(T(p,'Et',1),"tsa",z="out"),sh(T(p,'Restez'),"gou",blur=True),sh(T(p,'Bonsoir'),"medlf",blur=True),
 sh(T(p,'Lundi',2),"medlf"),sh(T(p,'Le',1),"aly",ay=0.3,z="out"),sh(T(p,'décret'),"tsa"),sh(T(p,'ordre'),"medp",blur=True),sh(T(p,'quatrième'),"aly",ay=0.35),
 sh(T(p,'Une',1),"medp",blur=True),sh(T(p,'dernière'),"tsa",z="out",ay=0.4),sh(T(p,'contenu'),"medp"),sh(T(p,'Mais'),"aly",blur=True)],
 "ovs":[big(0.2,T(p,'Et',1)-0.2,"LUNDI : TEBBOUNE FACE À LA NATION","Devant les deux chambres du Parlement"),
 lt(T(p,'Et',1)+0.1,T(p,'Restez')-0.3,"Aujourd'hui : les partis reçus au CIC","Centre international des conférences, Alger"),
 big(T(p,'Restez')+0.1,T(p,'Bonsoir')-0.2,"À LA FIN DE CE JOURNAL","Un Algérien dans le club de Mbappé, Haaland et Kane"),
 big(T(p,'Bonsoir')+0.1,T(p,'Lundi',2)-0.3,"LE JOURNAL DU 24 DÉCEMBRE","Focus 360"),
 lt(T(p,'Lundi',2)+0.2,T(p,'décret')-0.3,"Lundi 28 décembre, Palais des nations","Parlement convoqué en session extraordinaire"),
 lt(T(p,'décret')+0.1,T(p,'ordre')-0.3,"Décret n°26-424 du 17 décembre","Journal officiel n°89 (TSA, Mediaterranee)"),
 st(T(p,'ordre'),T(p,'quatrième')-0.2,"ORDRE DU JOUR",["Ouverture de la session","Discours du président","Ni débat, ni vote"],"Source : décret présidentiel, Mediaterranee"),
 tl(T(p,'quatrième'),T(p,'contenu')-0.2,"DISCOURS DEVANT LE PARLEMENT",[("Déc. 2023","Tradition instituée"),("25 oct. 2026","Vote unanime : ANP au Niger"),("28 déc. 2026","4e discours")],"Sources : TSA, Mediaterranee"),
 lt(T(p,'contenu')+0.2,d-0.4,"Contenu du discours : confidentiel","Selon Mediaterranee")]}
p='partB'; d=dur[p]
P[p]={"dur":d,"shots":[sh(0,"aly",ay=0.3),sh(T(p,'Trois'),"tsa",blur=True),sh(T(p,'Premier'),"medlf",z="out"),sh(T(p,'Deuxième'),"aly",blur=True),sh(T(p,'Troisième'),"medp",z="out"),
 sh(T(p,'dimanche'),"qo"),sh(T(p,'Les',2),"medlf",blur=True),sh(T(p,'Mais'),"qo",z="out",ay=0.3),sh(T(p,'Et',3),"qo",blur=True),sh(T(p,'Au'),"tsa"),sh(T(p,'Et',4),"aly",blur=True)],
 "ovs":[lt(0.2,T(p,'Trois')-0.3,"Tebboune réunit les partis au CIC","Partis représentés au Parlement"),
 st(T(p,'Trois'),T(p,'Premier')-0.2,"3 DOSSIERS",["Collectivités locales","Avenir des partis","L'Algérie et le Sahel"],"Sources : El Watan, Algérie360, Al Djazair Al Yaoum"),
 lt(T(p,'Premier')+0.2,T(p,'Deuxième')-0.3,"Codes de la commune et de la wilaya","Quels pouvoirs pour les maires ?"),
 lt(T(p,'Deuxième')+0.2,T(p,'Troisième')-0.3,"Partis : organisation et financement","Deuxième dossier"),
 lt(T(p,'Troisième')+0.2,T(p,'dimanche')-0.3,"Le Sahel au cœur du dialogue","Un prélude au discours de lundi ?"),
 st(T(p,'Les',2),T(p,'Mais')-0.2,"LOI DE FINANCES 2027",["Recettes : 9 251 mds DA (+7,4 %)","Paiements : 17 882 mds DA","Croissance visée : 4,2 %"],"Sources : Présidence, Mediaterranee"),
 big(T(p,'Mais')+0.1,T(p,'Et',3)-0.2,"53 %","Les hausses de salaires qui restent à verser en 2027"),
 st(T(p,'Et',3),T(p,'Au')-0.2,"AUSSI CONCERNÉS",["Salaire minimum (SNMG)","Pensions de retraite","Allocation chômage"],"Calendrier au 1er Conseil des ministres 2027 (Le Quotidien d'Oran)"),
 lt(T(p,'Au')+0.2,T(p,'Et',4)-0.3,"Inflation ramenée à 1,4 %","Selon le président Tebboune"),
 big(T(p,'Et',4)+0.1,d-0.3,"Qu'attendez-vous du discours de lundi ?","Écrivez-le en commentaire")]}
p='partC'; d=dur[p]
P[p]={"dur":d,"shots":[sh(0,"a360m"),sh(T(p,'épisode'),"medi",z="out"),sh(T(p,'Abouira'),"elw"),sh(T(p,'À',1),"a360m",blur=True),sh(T(p,'Et',1),"medi",blur=True),
 sh(T(p,'Face'),"elw",z="out",ay=0.6),sh(T(p,'Sur',1),"medi"),sh(T(p,'jeudi'),"a360m",z="out"),sh(T(p,'Si',3),"elw",blur=True)],
 "ovs":[lt(0.2,T(p,'épisode')-0.3,"Un mort à Tissemsilt","Femme de 45 ans, mur effondré par le vent (Protection civile)"),
 lt(T(p,'Abouira')+0.1,T(p,'À',1)-0.3,"Bouira : 9 personnes secourues","Bloquées dans la neige sur la RN30 (Mediaterranee)"),
 st(T(p,'À',1),T(p,'Face')-0.2,"DÉGÂTS",["Alger : arbre sur une voiture","Blida : plafond effondré","12 intoxiqués au CO"],"Source : Protection civile via Mediaterranee"),
 st(T(p,'Face'),T(p,'Sur',1)-0.2,"DÉNEIGEMENT",["537 agents","110 engins","6 wilayas"],"Ministère des Travaux publics (El Watan)"),
 lt(T(p,'Sur',1)+0.2,T(p,'jeudi')-0.3,"Plus de 20 cm de neige","Djurdjura et Babors"),
 lt(T(p,'jeudi')+0.2,T(p,'Si',3)-0.3,"Jeudi : vigilance jaune sur l'Est","30 à 50 mm, jusqu'à 70 mm sur la côte (Algérie360)"),
 big(T(p,'Si',3)+0.1,d-0.3,"Sur la route ce week-end ?","Vérifiez la météo avant de partir")]}
p='partD'; d=dur[p]
P[p]={"dur":d,"shots":[sh(0,"cons"),sh(T(p,'Des'),"cons",blur=True),sh(T(p,'Côté'),"gnv"),sh(T(p,'Attention'),"gnv",blur=True),sh(T(p,'Et',1),"plat"),sh(T(p,'En',1),"plat",z="out"),
 sh(T(p,'Mais'),"ret",blur=True)],
 "ovs":[lt(0.2,T(p,'Amès')-0.3,"25 décembre : consulats fermés","Tous les consulats d'Algérie en France"),
 st(T(p,'Amès'),T(p,'Des')-0.2,"FERMETURES",["Vendredi 25 décembre","Metz, Strasbourg : 26 aussi","Vendredi 1er janvier"],"Sources : Diasporas (TSA), Algérie360"),
 lt(T(p,'Des')+0.2,T(p,'Côté')-0.3,"Permanences pour les urgences","Voir sites et pages des consulats"),
 st(T(p,'Côté'),T(p,'Attention')-0.2,"GNV : JUSQU'À - 35 %",["Sète - Alger, Sète - Béjaïa","Réserver du 23 au 29 décembre","Voyages jusqu'en juin 2027"],"Source : Visas & Voyages Algérie"),
 lt(T(p,'Attention')+0.2,T(p,'Et',1)-0.3,"Hors taxes, repas et assurances","Places limitées"),
 lt(T(p,'Et',1)+0.2,T(p,'En',1)-0.3,"Le plateau-repas qui fait débat","Vol Air Algérie de 2 heures"),
 lt(T(p,'En',1)+0.2,T(p,'Mais')-0.3,"+ de 170 000 vues sur TikTok","250 € aller-retour, selon le passager (Mediaterranee)")]}
p='partE'; d=dur[p]
P[p]={"dur":d,"shots":[sh(0,"ret"),sh(T(p,'Il',1),"ret",z="out",ay=0.3),sh(T(p,'Et',1),"ret",blur=True),sh(T(p,'Quelques'),"cnews",ay=0.4),sh(T(p,'Et',2),"cnews",z="out"),
 sh(T(p,'séquence'),"cnews",blur=True),sh(T(p,'En',1),"ret",blur=True),sh(T(p,'Mais'),"gou",blur=True)],
 "ovs":[big(0.2,T(p,'Bruno')-0.1,"« J'exigerai la réciprocité totale. »","Bruno Retailleau, sur Radio Orient (Mediaterranee)",q=True),
 lt(T(p,'Bruno')+0.2,T(p,'Il',1)-0.3,"Bruno Retailleau, candidat LR","Présidentielle française de 2027"),
 lt(T(p,'Il',1)+0.2,T(p,'Et',1)-0.3,"Sa condition pour voir Tebboune","La libération de Christophe Gleizes"),
 lt(T(p,'Et',1)+0.2,T(p,'Quelques')-0.3,"Menace sur les accords bilatéraux","« très avantageux pour l'Algérie », selon lui"),
 lt(T(p,'Quelques')+0.2,T(p,'Et',2)-0.3,"Dîner chez une famille algérienne","Marseille, « Devine qui vient dîner » (LCI)"),
 lt(T(p,'Et',2)+0.2,T(p,'séquence')-0.3,"Dérapage sur CNews","Erik Tegnér, micro qu'il croyait coupé (Algérie360)"),
 lt(T(p,'séquence')+0.2,T(p,'En',1)-0.3,"Retiré du replay","Appels à saisir l'Arcom"),
 big(T(p,'Mais')+0.1,d-0.3,"ON Y ARRIVE BIENTÔT","L'Algérien du club de Mbappé, Haaland et Kane")]}
p='partF'; d=dur[p]
P[p]={"dur":d,"shots":[sh(0,"carb"),sh(T(p,'Trop'),"carb",z="out"),sh(T(p,'Le',1),"carb",blur=True),sh(T(p,'Entre'),"tun",blur=True),sh(T(p,'A',2),"tun"),
 sh(T(p,'Mercredi'),"chn"),sh(T(p,'Je'),"aps",blur=True),sh(T(p,'PS'),"aps"),sh(T(p,'Dans'),"oeuf"),sh(T(p,'Et',2),"tt"),sh(T(p,'On'),"gou",blur=True)],
 "ovs":[big(0.2,T(p,'Trop')-0.2,"58 MILLIARDS DE DIRHAMS","Le coût d'un plafonnement des carburants au Maroc"),
 lt(T(p,'Trop')+0.2,T(p,'Le',1)-0.3,"Fatima Ezzahra El Mansouri","Cheffe du gouvernement marocain (TSA)"),
 big(T(p,'Le',1)+0.1,T(p,'Elle')-0.2,"« Le plafonnement des prix va coûter 58 milliards de dirhams »","Fatima Ezzahra El Mansouri (TSA)",q=True),
 st(T(p,'Entre'),T(p,'A',1)-0.2,"ALGÉRIE - MAROC",["Frontière fermée : 1994","Relations rompues : 2021","Maghreb : ~5 % des échanges"],"Source : La Nouvelle Tribune"),
 lt(T(p,'A',1)+0.2,T(p,'Mercredi')-0.3,"Attaf - Nafti à Moscou","Frontières, eau, énergie (La Presse de Tunisie)"),
 lt(T(p,'Mercredi')+0.2,T(p,'Je')-0.3,"6 Chinois remis à leur ambassadeur","Libérés par l'armée après un an au Mali"),
 big(T(p,'Je')+0.1,T(p,'PS')-0.2,"« Je ne trouve pas les mots exacts pour exprimer ma gratitude à l'Algérie »","Dong Guangli, ambassadeur de Chine (L'Algérie Aujourd'hui)",q=True),
 lt(T(p,'PS')+0.2,T(p,'Dans')-0.3,"La Chine salue le rôle de l'Algérie","Stabilité du Sahel (APS)"),
 st(T(p,'Dans'),T(p,'Et',2)-0.2,"ŒUFS : LE PLATEAU DE 30",["Gros : 460 à 470 DA","Détail : 530 à 560 DA","Environ - 20 DA"],"Source : Maghreb Émergent"),
 lt(T(p,'Et',2)+0.2,T(p,'On')-0.3,"Alger, Afrique de tennis de table","Du 16 au 24 octobre 2027 (ITTF Afrique)"),
 big(T(p,'On')+0.1,d-0.3,"ON Y ARRIVE","Le club des six")]}
p='partG'; d=dur[p]
P[p]={"dur":d,"shots":[sh(0,"gou",blur=True),sh(T(p,'Kilian'),"gou",blur=True),sh(T(p,'Algérien'),"gou",ay=0.3),sh(T(p,'16',1),"gou",z="out",ay=0.4),sh(T(p,'Et',1),"gou",ay=0.2),
 sh(T(p,'Une'),"ats",blur=True),sh(T(p,'Selon'),"ats"),sh(T(p,'compromis'),"ats",z="out",ay=0.3),sh(T(p,'La',2),"ats",blur=True),sh(T(p,'Rien'),"gou",blur=True),sh(T(p,'Merci'),"medlf",blur=True)],
 "ovs":[big(0.2,T(p,'Kilian')-0.2,"6 ATTAQUANTS SEULEMENT","10 buts ou plus chaque saison depuis 2020-2021"),
 st(T(p,'Kilian'),T(p,'Algérien')-0.4,"LE CLUB DES SIX",["Mbappé, Haaland, Kane","Lautaro Martínez, Guirassy","Et Amine Gouiri"],"Statistique OptaJean, via DZfoot"),
 lt(T(p,'Algérien')+0.4,T(p,'16',1)-0.3,"Amine Gouiri","Attaquant algérien de l'OM"),
 tl(T(p,'16',1),T(p,'Et',1)-0.2,"GOUIRI, SAISON PAR SAISON",[("20-21","16 (Nice)"),("21-22","12"),("22-23","17 (Rennes)"),("23-24","11"),("24-25","13"),("25-26","11")],"Buts toutes compétitions, source : DZfoot"),
 st(T(p,'Et',1),T(p,'Une')-0.2,"CETTE SAISON À L'OM",["15 buts","5 passes décisives","21 matchs"],"Dont 11 buts en Ligue 1 (DZfoot)"),
 lt(T(p,'Selon')+0.2,T(p,'compromis')-0.3,"Fin du tandem Hemdani - Yahia","Selon Africa Top Sports"),
 st(T(p,'compromis'),T(p,'La',2)-0.2,"LE COMPROMIS, SELON ATS",["Hemdani : adjoint","Yahia : sélection de jeunes","Nouveau sélectionneur attendu"],"Rien d'officiel côté FAF"),
 lt(T(p,'La',2)+0.2,T(p,'Rien')-0.3,"Leonardo Jardim, nom qui circule","Libre depuis Flamengo (Footafrique)"),
 big(T(p,'Alors')+0.1,T(p,'Merci')-0.2,"Qui doit prendre le banc des Verts ?","Dites-le en commentaire"),
 {"k":"end","a":T(p,'Merci')+0.1,"b":d}]}
json.dump(P,open('plan.json','w'),ensure_ascii=False,indent=0)
print({p:v['dur'] for p,v in P.items()}, sum(v['dur'] for v in P.values()))
