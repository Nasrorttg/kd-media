import json
W=json.load(open('words.json'))
dur={'partA':118.49,'partB':76.86,'partF':70.09,'partC':58.82,'partD':66.22,'partE':94.93}
def T(p,word,n=1):
    c=0
    for w,s,e in W[p]:
        if w.strip(".,?!«»:'").startswith(word):
            c+=1
            if c==n: return round(s,2)
    raise Exception((p,word))
def sh(t,img,**k): d={"t":t,"img":img}; d.update(k); return d
def lt(a,b,t,s): return {"k":"lt","a":a,"b":b,"text":t,"sub":s}
def big(a,b,t,s,q=False): return {"k":"big","a":a,"b":b,"text":t,"sub":s,"q":q}
def st(a,b,t,r,s): return {"k":"stat","a":a,"b":b,"text":t,"rows":r,"sub":s}
P={}
p='partA'
P[p]={"dur":dur[p],"fadein":True,"shots":[sh(0,"tsa"),sh(T(p,'Et'),"a360",blur=True),sh(T(p,'Bonsoir'),"vv",blur=True),sh(T(p,'avions'),"vv"),sh(T(p,'appel'),"tsa",z="out",ay=0.4),sh(T(p,'réservé'),"ne"),sh(T(p,'montant'),"vv",ay=0.7,z="out"),sh(T(p,'mesurer'),"tsa",blur=True),
 sh(T(p,'nouveaux'),"vv",ay=0.3),sh(T(p,'autres'),"ne",z="out"),sh(T(p,'Côté'),"tsa",blur=True),sh(T(p,"objectif"),"vv",ay=0.5),sh(T(p,'obstacle'),"ne",blur=True),sh(T(p,'Autre'),"apcs")],
 "ovs":[big(0.2,T(p,'Et')-0.2,"56 AVIONS","La plus grosse commande de l'histoire d'Air Algérie"),
 big(T(p,'Et')+0.1,T(p,'Bonsoir')-0.2,"À LA FIN DE CE JOURNAL","L'offre de la FAF à l'entraîneur qui a lancé Mbappé"),
 big(T(p,'Bonsoir')+0.1,T(p,'avions')-0.3,"LE JOURNAL DU 23 DÉCEMBRE","Focus 360"),
 lt(T(p,'avions')+0.3,T(p,'Il',1)-0.2,"Appel d'offres début janvier 2027","PDG Hamza Benhamouda (TSA, Nouvel Économiste)"),
 lt(T(p,'réservé')+0.2,T(p,'mesurer')-0.2,"Livraisons jusqu'en 2035","Montant non dévoilé"),
 st(T(p,'mesurer'),T(p,'nouveaux')-0.2,"LA FLOTTE AUJOURD'HUI",["83 avions","68 Air Algérie","15 Domestic Airlines"],"Sources : TSA, Visas & Voyages Algérie"),
 lt(T(p,'nouveaux')+0.2,T(p,'Côté')-0.3,"13 avions reçus en 2026","A330-900, 737 MAX, ATR 72-600"),
 st(T(p,'Côté'),T(p,'objectif')-0.2,"PASSAGERS",["2025 : 8,8 millions","2026 : 9,2 millions","Espéré : 9,8 millions"],"Source : Le Nouvel Économiste"),
 lt(T(p,'objectif')+0.2,T(p,'obstacle')-0.6,"Objectif 2027 : 10 millions","Nouvelles lignes, dont New Delhi"),
 lt(T(p,'obstacle')+0.2,T(p,'Autre')-0.3,"Constructeurs saturés","Les délais de livraison s'allongent"),
 lt(T(p,'Autre')+0.2,dur[p]-0.3,"Air Algérie entre à 50 % dans APCS","Filiale de Serport (APS, Radio algérienne)")]}
p='partB'
P[p]={"dur":dur[p],"shots":[sh(0,"figb"),sh(T(p,'Deux'),"uly",blur=True),sh(T(p,'Paris'),"tax"),sh(T(p,'Belgique',2),"uly"),sh(T(p,'Pour',1),"uly",blur=True),sh(T(p,'Et',2),"figb",z="out"),sh(T(p,'Ces'),"tun"),sh(T(p,'baisse'),"kap"),sh(T(p,'Et',3),"tun",blur=True)],
 "ovs":[big(0.2,T(p,'Deux')-0.2,"BILLETS PLUS CHERS EN 2027","Pour les voyageurs vers l'Algérie"),
 lt(T(p,'Paris')+0.1,T(p,'Belgique',2)-0.3,"CDG Express : + 1,07 € par billet","À Paris-CDG, dès le 1er avril 2027"),
 lt(T(p,'Belgique',2),T(p,'Pour',1)-0.2,"Belgique : nouvelle taxe d'embarquement","Dès le 1er janvier 2027 (Ulysse, Actu.fr)"),
 st(T(p,'Pour',1),T(p,'Et',2)-0.2,"BRUXELLES - ALGER",["Taxe : 5 € → 7 €","Famille de 5 : + 10 €"],"Sources : Visas & Voyages Algérie, Ulysse"),
 lt(T(p,'Et',2)+0.2,T(p,'Ces')-0.3,"+ 13,6 % sur les billets","Départs de France, octobre (Le Figaro, DGAC)"),
 lt(T(p,'Ces')+0.2,T(p,'baisse')-0.3,"Tunisie : - 29 %","Touristes algériens et libyens (FI2T)"),
 lt(T(p,'baisse')+0.2,T(p,'Et',3)-0.3,"Baisse depuis fin juillet","Allocation touristique de 750 € durcie"),
 big(T(p,'Et',3)+0.1,dur[p]-0.2,"Allez-vous changer vos plans en 2027 ?","Dites-le en commentaire")]}
p='partF'
P[p]={"dur":dur[p],"shots":[sh(0,"vv",blur=True),sh(T(p,'Depuis'),"tax",blur=True),sh(T(p,'Mais'),"figb",blur=True),sh(T(p,'Et',2),"vv",ay=0.3),sh(T(p,'liste'),"tax",blur=True),sh(T(p,'Autre'),"fa",blur=True),sh(T(p,'Selon'),"ne",blur=True),sh(T(p,'ministre'),"apcs",blur=True)],
 "ovs":[lt(T(p,'Depuis')+0.1,T(p,'Mais')-0.3,"Sans visa jusqu'à fin 2027","Binationaux, document algérien même expiré"),
 big(T(p,'Mais')+0.1,T(p,'Et',2)-0.2,"LE CONJOINT ÉTRANGER N'EST PAS CONCERNÉ","Visa obligatoire (consulat d'Algérie à Paris)"),
 lt(T(p,'Et',2)+0.1,T(p,'liste')-0.3,"14 jours de traitement à Paris","Dossier du 22/12 : prêt vers le 5 janvier"),
 st(T(p,'liste'),T(p,'Autre')-0.2,"VISA FAMILIAL : LES PIÈCES",["Formulaire en 2 exemplaires","Passeport valable 6 mois","Assurance 30 000 € minimum","Acte de mariage ou livret"],"Source : Mediaterranee, consulats d'Algérie"),
 lt(T(p,'Autre')+0.2,T(p,'Selon')-0.3,"Hyundai : une usine en Algérie en 2027","Sources : Bladi, Algérie360"),
 st(T(p,'Selon'),T(p,'ministre')-0.2,"LE PROJET HYUNDAI",["400 millions de dollars","Sidi Khettab, Relizane","50 000 véhicules par an"],"Selon Algérie Eco"),
 lt(T(p,'ministre')+0.2,dur[p]-0.3,"Farid Kourtel reçoit Hyundai","Préparation du passage à la production")]}
p='partC'
P[p]={"dur":dur[p],"shots":[sh(0,"maps"),sh(T(p,'Ils'),"tsah"),sh(T(p,'cérémonie'),"tsah",z="out",ay=0.6),sh(T(p,'couronne')-1.5,"tsah",blur=True),sh(T(p,'Selon'),"maps",z="out")],
 "ovs":[lt(0.2,T(p,'Ils')-0.3,"6 ex-otages chinois remis à la Chine","Mercredi à Alger (TSA, Mediaterranee)"),
 lt(T(p,'Ils')+0.2,T(p,'cérémonie')-0.3,"Récupérés le 20 décembre","Opération de renseignement de l'armée"),
 lt(T(p,'cérémonie')+0.2,T(p,'couronne')-1.7,"Cérémonie au ministère des Affaires étrangères","Lounès Magramane et l'ambassadeur Dong Guangli"),
 big(T(p,'couronne')-1.4,T(p,'Et',1)-0.1,"« les efforts continus déployés par les plus hautes institutions de l'État algérien »","Lounès Magramane (TSA)",q=True),
 big(T(p,'Et',1)+0.1,T(p,'Selon')-0.2,"PAS DE RANÇON","L'Algérie refuse de payer les groupes terroristes"),
 lt(T(p,'Selon')+0.2,dur[p]-0.3,"Lieu et déroulé non précisés","Médias chinois saluent l'armée (APS)")]}
p='partD'
P[p]={"dur":dur[p],"shots":[sh(0,"apcs",blur=True),sh(T(p,'Selon'),"tsah",blur=True),sh(T(p,'Et',1),"apcs",blur=True),sh(T(p,'Retour'),"mapw"),sh(T(p,'bien'),"mapw",blur=True),sh(T(p,'Enfin'),"fa"),sh(T(p,'On'),"a360",blur=True)],
 "ovs":[lt(0.2,T(p,'Selon')-0.3,"Attaf rencontre Lavrov à Moscou","7e Forum arabo-russe (APS, El Moudjahid)"),
 big(T(p,'Selon')+0.5,T(p,'Au')-0.2,"« les deux parties ont salué la profondeur des liens historiques unissant les deux pays amis »","Communiqué du ministère (El Moudjahid)",q=True),
 lt(T(p,'Au')+0.1,T(p,'Et',1)-0.3,"Palestine, Moyen-Orient, Sahel","Et la question du Sahara occidental"),
 big(T(p,'Et',1)+0.1,T(p,'Retour')-0.3,"2027 : 65 ANS","De relations diplomatiques Algérie-Russie"),
 lt(T(p,'Retour')+0.3,T(p,'bien')-0.3,"Plus de 10 quintaux de kif","Frontière avec le Maroc, du 16 au 22/12 (APS)"),
 st(T(p,'bien'),T(p,'Enfin')-0.2,"KIF SAISI (BILANS ANP)",["Début décembre : ~7 qx","Bilan du 16/12 : + de 2 qx","16 au 22/12 : + de 10 qx"],"Sources : APS, El Moudjahid, Express DZ"),
 st(T(p,'Enfin')+0.2,T(p,'On')-0.3,"ASSURANCES 2026",["+ 2,7 %","+ de 211 milliards DA"],"Sources : APS, Radio algérienne"),
 big(T(p,'On')+0.1,dur[p]-0.2,"ON Y ARRIVE","L'offre de la FAF à l'entraîneur de Mbappé")]}
p='partE'
P[p]={"dur":dur[p],"shots":[sh(0,"af",blur=True),sh(T(p,'Alors'),"a360"),sh(T(p,'Jardin',2),"af"),sh(T(p,'Selon',1),"a360",blur=True),sh(T(p,'plus',1),"af",blur=True),sh(T(p,'surprenant'),"a360",ay=0.3,z="out"),sh(T(p,'objectif'),"af",z="out"),sh(T(p,'Mais'),"a360",blur=True),sh(T(p,'contexte'),"af",blur=True),sh(T(p,'vous'),"a360",blur=True),sh(T(p,'Merci'),"vv",blur=True)],
 "ovs":[lt(0.2,T(p,'Alors')-0.3,"Martínez sélectionneur des États-Unis","Officiel depuis le 21/12 (U.S. Soccer, ESPN)"),
 lt(T(p,'Alors')+0.2,T(p,'Jardin',2)-0.3,"Leonardo Jardim, nouvelle piste de la FAF","Selon la presse"),
 lt(T(p,'Jardin',2)+0.2,T(p,'Selon',1)-0.3,"Champion de France avec Monaco","Il a lancé Kylian Mbappé"),
 st(T(p,'Selon',1)+0.1,T(p,'surprenant')-0.5,"L'OFFRE, SELON EL KHABAR",["200 000 € par mois","2,4 millions € par an","Contrat jusqu'en 2030"],"Repris par Afrik-Foot et Algérie360"),
 lt(T(p,'surprenant')-0.3,T(p,'objectif')-0.3,"Pas obligé de vivre en Algérie","Il rejoindrait les Verts pour stages et matchs"),
 lt(T(p,'objectif')+0.1,T(p,'Mais')-0.3,"Objectif : le Mondial 2030","Qualifier l'Algérie"),
 lt(T(p,'Mais')+0.2,T(p,'contexte')-0.3,"Un grain de sable venu du Brésil","Selon le média qatari Winwin"),
 lt(T(p,'contexte')+0.1,T(p,'fédération',2)-0.2,"Hemdani sous pression","Après Togo 3-0 Algérie, le 17 novembre"),
 lt(T(p,'fédération',2),T(p,'vous')-0.6,"Rien d'officiel côté FAF","Les discussions continuent"),
 big(T(p,'vous'),T(p,'Merci')-0.2,"Jardim, le bon choix pour les Verts ?","Écrivez-le en commentaire"),
 {"k":"end","a":T(p,'Merci')+0.1,"b":dur[p]}]}
for p,v in P.items():
    ts=[s['t'] for s in v['shots']]; assert ts==sorted(ts),(p,ts)
    for o in v['ovs']: assert o['a']<o['b'],(p,o)
json.dump(P,open('plan.json','w'),ensure_ascii=False,indent=1)
print('ok')
