import json, soundfile as sf
W=json.load(open('words.json'))
dur={p:round(len(sf.read(f'vo/c_{p}.wav')[0])/24000,2) for p in W}
def N(p,sec):
    for w,s,e in W[p]:
        if s>=sec-0.6: return round(s,2)
    return dur[p]-1
def sh(t,img,**k): d={"t":t,"img":img}; d.update(k); return d
def lt(a,b,t,s): return {"k":"lt","a":a,"b":b,"text":t,"sub":s}
def big(a,b,t,s,q=False): return {"k":"big","a":a,"b":b,"text":t,"sub":s,"q":q}
def st(a,b,t,r,s): return {"k":"stat","a":a,"b":b,"text":t,"rows":r,"sub":s}
def tl(a,b,t,r,s): return {"k":"tl","a":a,"b":b,"text":t,"rows":r,"sub":s}
def mk(p,shots,ovs,**kw):
    S=[sh(N(p,t) if t else 0,i,**k) for t,i,k in shots]
    O=[]
    for o in ovs:
        a,b=o[0],o[1]; A=N(p,a)+0.2 if a else 0.2; B=(N(p,b)-0.3) if b!='end' else dur[p]-0.3
        O.append(dict(o[2],a=A,b=B))
    P[p]=dict({"dur":dur[p],"shots":S,"ovs":O},**kw)
def L(t,s): return {"k":"lt","text":t,"sub":s}
def G(t,s,q=False): return {"k":"big","text":t,"sub":s,"q":q}
def ST(t,r,s): return {"k":"stat","text":t,"rows":r,"sub":s}
def TL(t,r,s): return {"k":"tl","text":t,"rows":r,"sub":s}
P={}


RS={"route":"maps","focus":[1173,890]}
mk('partA',[(0,"port",{}),(3.7,"algp",{"blur":True,"z":"pl"}),(8.5,"hzport",{"z":"out"}),(12.6,"tebb",{}),(17.0,"biens",{"blur":True}),(22.3,"medi",{"z":"pl"}),(25.9,"e1",{}),(29.8,"bda",{"z":"out"}),(33.6,"port",{"blur":True,"z":"out"})],
 [(4.0,8.5,G("51e SUR 190","Le rang de l'économie algérienne en 2026 (CEBR)")),(10.9,15.0,L("Et en 2041 ?","La prédiction du même classement")),(18.6,22.3,G("30 MILLIARDS $","De biens récupérés")),(22.3,25.9,L("Une médiation à Alger","Entre le Niger et le Tchad")),(25.9,29.8,L("Une décision à Paris","Qui concerne le Sahara algérien")),(29.8,33.6,L("Diaspora","Une nouvelle pour les Algériens de l'étranger")),(33.6,'end',G("CE QU'IL FALLAIT RETENIR","Focus 360 : fin 2026"))],fadein=True)
mk('partB',[(0,"hzt",{}),(3.8,"echo",{"z":"out"}),(7.3,"ewt",{}),(11.5,"tebb",{"blur":True}),(18.8,"port",{"z":"pl"}),(22.8,"algp",{"blur":True}),(29.8,"hzport",{}),(33.8,"ech24",{"z":"pr"}),(37.8,"port",{"blur":True,"z":"out"}),(45.0,"algp",{"z":"pr"}),(49.6,"dzt",{}),(53.4,"tosy",{}),(57.5,"tosy2",{"z":"pl"}),(60.8,"train",{"blur":True})],
 [(3.8,7.3,L("28 décembre 2026","Discours devant le Parlement, Palais des nations")),(7.3,11.5,L("Abdelmadjid Tebboune","Près de deux heures et demie de discours (TSA)")),(11.5,18.8,G("400 MILLIARDS $","Le PIB annoncé pour la fin du 1er semestre 2027")),(18.8,22.8,L("Objectif annoncé","Passer au statut de pays émergent")),(22.8,29.8,ST("PRÉVISIONS 2027",["Croissance : 3,7 à 4 %","Hors hydrocarbures : 5 %","18 découvertes de Sonatrach"],"Source : discours du 28 décembre (TSA)")),(29.8,33.8,L("Gara Djebilet","De la mine jusqu'au train")),(37.8,45.0,ST("CLASSEMENT CEBR 2026",["51e économie mondiale","PIB : environ 332 milliards $","2021 : 56e, 186 milliards $"],"Source : CEBR via Algérie 360, Algérie Patriotique")),(49.6,53.4,L("Derrière la Finlande, devant l'Iran","4e économie d'Afrique")),(53.4,57.5,L("Tosyali, Bethioua (Oran)","Acier galvanisé exporté vers l'UE (TSA)")),(60.8,'end',G("DE 6 À 10 MILLIONS DE TONNES","1,5 milliard $ d'investissement annoncé"))])
mk('partC',[(0,"biens",{"blur":True}),(4.2,"ewt",{"z":"pl"}),(8.9,"echo",{"blur":True}),(15.0,"hzt",{"z":"out"}),(21.3,"port",{"z":"pr"}),(26.2,"tebb",{}),(30.2,"rfi",{"z":"out"})],
 [(0,4.2,G("30 MILLIARDS $","De biens détournés récupérés")),(8.9,15.0,ST("BIENS RÉCUPÉRÉS",["Objectif fixé : 20 milliards $","Résultat : 30 milliards $","Immobilier, usines, fonds"],"Source : discours du 28 décembre")),(17.6,21.3,L("Suisse : environ 110 millions $","Doivent revenir en Algérie")),(21.3,26.2,L("Un hôtel de luxe à Barcelone","Récupéré (L'Algérie Aujourd'hui)")),(26.2,30.2,L("D'autres négociations en cours","Selon le président"))])
mk('partD',[(0,"maps",{"focus":[1502,1174]}),(7.6,"maps",{"blur":True,"z":"out"}),(11.5,"medi",{}),(15.4,"rfi",{"z":"pl"}),(18.9,"medi",{"z":"out"}),(23.2,"rfi",{"z":"pr"}),(27.5,"medi",{"z":"pr"}),(32.1,"rfi",{"blur":True}),(40.3,"anp",{}),(43.8,"tebb",{"z":"out"}),(47.9,"maps",RS),(55.0,"anp",{"z":"pr"}),(58.5,"medi",{"z":"pl"}),(65.6,"maps",{"z":"out"})],
 [(0,7.6,L("24 décembre : attaque de Boko Haram","Province du Lac, au Tchad")),(7.6,11.5,G("56 SOLDATS TUÉS","Selon RFI")),(11.5,15.4,L("Le Tchad accuse le Niger","Le ton monte entre Niamey et N'Djamena")),(18.9,23.2,L("Ahmed Attaf","Reçoit ses homologues à Alger")),(23.2,27.5,L("Ahmed Kogri et Bakary Yaou Sangaré","Tchad et Niger, 26 et 27 décembre")),(27.5,32.1,L("Zéralda, 27 décembre","Reçus par le président Tebboune")),(32.1,40.3,ST("RÉSULTAT",["Projet de Déclaration d'Alger","Des « progrès positifs »","Un sommet en préparation"],"Source : ActuNiger, APS")),(40.3,43.8,G("« un niveau sans précédent »","Bakary Yaou Sangaré, ministre nigérien",True)),(51.4,55.0,L("Route Arlit - Assamaka","Le dernier tronçon non goudronné (ANP)")),(55.0,58.5,L("30 décembre, Niamey","Deux accords de financement signés")),(58.5,65.6,L("Mourad Adjal","Envoyé spécial du président Tebboune")),(65.6,'end',L("Une lettre au général Tiani","Président du Niger (El Moudjahid)"))])
mk('partE',[(0,"e1",{}),(3.7,"of",{"z":"pl"}),(7.5,"regg",{"ay":0.4}),(11.1,"mapr",{}),(18.4,"regg",{"blur":True,"z":"out"}),(25.6,"e1",{"z":"pl"}),(29.3,"of",{"z":"out"}),(33.2,"bda",{}),(40.2,"port",{"blur":True}),(47.0,"algp",{"z":"pr"}),(51.2,"hzport",{}),(55.5,"b737",{"z":"pl"}),(59.5,"athe",{}),(63.1,"b737",{"blur":True,"z":"out"})],
 [(0,3.7,L("Paris, 30 décembre","Conseil constitutionnel")),(11.1,18.4,L("17 essais au Sahara","Entre 1960 et 1966 (AFP)")),(18.4,25.6,G("« irréfragable »","La présomption d'exposition, validée par les Sages",True)),(29.3,33.2,L("Le gouvernement s'y opposait","Les Sages ont tranché contre lui")),(36.7,40.2,L("Sofiane Chaib","Secrétaire d'État, communauté à l'étranger")),(40.2,47.0,ST("DIASPORA",["Comptes à distance : début 2027","Passeport à distance : depuis juin 2026","Avec la Banque d'Algérie"],"Source : Maghreb Émergent")),(47.4,55.5,L("Plus de 15 % des startups","Créées par des membres de la diaspora")),(55.5,59.5,L("Nouvelle ligne Alger - Athènes","Deux vols par semaine dès mars 2027")),(63.1,'end',G("56 AVIONS","Appel d'offres : la plus grande commande d'Air Algérie"))])
mk('partF',[(0,"hamma",{}),(3.7,"mapt",{}),(11.3,"hamma",{"blur":True,"z":"out"}),(14.9,"sidi",{}),(18.5,"sidi",{"z":"pl"}),(22.5,"tass2",{}),(26.3,"mapt",{"z":"out"}),(30.4,"port",{"blur":True}),(35.0,"echo",{"z":"pr"}),(39.0,"algp",{"blur":True}),(46.2,"hzport",{"z":"pl"}),(49.7,"tosy",{"blur":True}),(57.5,"hzt",{}),(61.3,"port",{"z":"out"}),(64.9,"algp",{"blur":True,"z":"out"}),(72.5,"hamma",{"z":"pr"})],
 [(3.7,11.3,L("Worth a Journey","5 sites algériens dans les Top 100 mondiaux")),(11.3,14.9,G("N° 1 MONDIAL","Jardin d'essai du Hamma, Alger")),(14.9,22.5,L("Pont de Sidi M'Cid, Constantine","39e parmi les ponts, à près de 175 m")),(22.5,26.3,L("Tassili n'Ajjer, Djanet","46e parmi les parcs nationaux")),(26.3,30.4,L("Aqua Park de Rachgoun","Aïn Témouchent, lui aussi classé")),(30.4,35.0,G("LA PRÉDICTION POUR 2041","Selon le classement du CEBR")),(39.0,46.2,ST("CEBR : HORIZON 2041",["PIB par habitant : 6 900 → 9 500 $","1re économie du Maghreb","Mais..."],"Source : CEBR via Algérie 360")),(49.7,57.5,G("54e EN 2041","L'Éthiopie passerait devant l'Algérie")),(57.5,61.3,L("Gagner des places, c'est bien","Les garder, c'est le vrai défi")),(64.9,72.5,G("LE TOP 50 EN 2027 ?","Dites-le en commentaire")),(72.5,75.6,L("Bonne année 2027 !","Toute l'équipe de Focus 360")),(75.6,'end',{"k":"end"})])
json.dump(P,open('plan.json','w'),ensure_ascii=False,indent=0)
print({p:v['dur'] for p,v in P.items()}, sum(v['dur'] for v in P.values()))
