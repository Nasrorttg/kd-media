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
mk('partA',[(0,"asl1",{}),(3.2,"alaj",{}),(10.2,"mappa",{}),(14.6,"enn",{"blur":True}),(22.2,"alaj",{"blur":True}),(28.4,"aht",{"blur":True}),(31.7,"asl2",{}),(36.4,"asl1",{"z":"out","ay":0.4}),(39.2,"enn",{}),(46.7,"asl3",{}),(51.9,"asl3",{"z":"out","ay":0.3}),(58.8,"mappa",{"z":"out"}),(71.3,"asl1",{"blur":True}),(75,"alaj",{"ay":0.7})],
 [(0,10.2,G("14 JOURS À ALGER","L'avion d'une compagnie française en maintenance lourde")),(14.6,22.2,G("POURQUOI ?","Une compagnie française chez Air Algérie")),(22.2,28.4,G("À LA FIN DE CETTE VIDÉO","Le chiffre qui explique toute la stratégie")),(28.4,31.7,G("GRAND FORMAT","Focus 360")),(31.7,39.2,L("ASL Airlines France","Basée à Paris-Charles-de-Gaulle")),(39.2,46.7,L("Décembre 2022 : un Boeing 737-700","Visite lourde chez Air Algérie (Air Journal, AeroWeb)")),(51.9,63.8,ST("ASL AIRLINES FRANCE EN 2025",["458 800 passagers","+ 15 % sur un an","Surtout France - Algérie"],"Le Journal de l'Aviation")),(63.8,75,ST("PROGRAMME 2026",["+ de 50 rotations par semaine","Dont 37 vers Alger","7 destinations en Algérie"],"Le Journal de l'Aviation"))],fadein=True)
mk('partB',[(0,"asl2",{"blur":True}),(5.3,"tsa8",{}),(13.8,"vvm",{}),(17.9,"vvm",{"z":"out","ay":0.3}),(21.6,"asl3",{"blur":True}),(32.8,"alaj",{}),(37.2,"enn",{"z":"out","ay":0.4}),(44.5,"alaj",{"blur":True}),(46.7,"enn",{"blur":True}),(52.9,"asl1",{}),(58.5,"alaj",{"z":"out"})],
 [(0,5.3,G("3 ANS","Pour gagner la confiance de la compagnie française")),(5.3,17.9,L("Assistance technique en escale","4 escales d'ASL en Algérie (AeroWeb)")),(21.6,32.8,G("« tout naturellement conduits à l'envisager sur des chantiers plus importants »","Yves Groshenry, directeur technique d'ASL Airlines France",True)),(32.8,44.5,L("La maintenance lourde","L'appareil ouvert et inspecté pièce par pièce")),(49.4,58.5,G("« le premier client Européen »","Mohamed Salim Zioueche, division maintenance d'Air Algérie",True))])
mk('partX',[(0,"aht2",{}),(11.8,"enn",{"blur":True}),(20.6,"aht2",{"z":"out","ay":0.3}),(28.9,"alaj",{"blur":True}),(32.5,"ew",{}),(41,"ew",{"z":"out","ay":0.4}),(48.1,"cer",{}),(55.6,"vvm",{}),(61.6,"enn",{"blur":True})],
 [(0,11.8,L("15 ATR","Client de lancement d'un service ATR (Journal de l'Aviation)")),(11.8,20.6,L("Maintenance 100 % numérique","Contrat de 3 ans, logiciel AMOS (Swiss-AS)")),(20.6,28.9,L("Moins d'immobilisation, plus de disponibilité","Laïd Bouchama, directeur technique")),(35.1,48.1,L("30 cadres diplômés","Master encadré par l'ENAC (TSA, El Watan)")),(48.1,55.6,L("Accord avec le SNTMA","Les techniciens rejoignent la convention collective")),(61.6,'end',G("COMBIEN VAUT CETTE BASE ?","Focus 360"))])
mk('partC',[(0,"enn",{}),(8.6,"alaj",{"blur":True}),(14,"enn",{"z":"out","ay":0.3}),(19.2,"alaj",{}),(31,"ew",{"blur":True}),(34.4,"ew",{}),(46,"vz1",{}),(53.4,"aht",{}),(55.6,"aht",{"z":"out","ay":0.4}),(65.2,"aht2",{"blur":True})],
 [(0,8.6,G("500 MILLIONS $","Valeur initiale estimée de la base de maintenance (El Moudjahid)")),(8.6,14,L("L'une des plus grandes bases d'Afrique","Selon la direction d'Air Algérie (2022)")),(14,19.2,L("Air Algérie, Tassili Airlines, compagnies privées","Les clients de la base")),(19.2,31,ST("LE SAVOIR-FAIRE",["50 ans d'expérience","Ingénieurs et techniciens formés à Alger","60 partenaires internationaux"],"Hamza Benhamouda (TSA)")),(31,46,G("7 DÉCEMBRE 2026 : AH TECHNIC","La 7e filiale du groupe Air Algérie")),(47.7,53.4,G("« la sécurité des opérations, la fiabilité de la flotte et la disponibilité des avions »","Hamza Benhamouda, PDG d'Air Algérie",True)),(55.6,65.2,L("Exporter la maintenance","Vers l'Afrique, et des devises (El Watan)"))])
mk('partD',[(0,"aht",{}),(4.5,"aht2",{}),(7.8,"aht2",{"z":"out","ay":0.3}),(18,"mappa",{"blur":True}),(22.1,"alaj",{}),(26.5,"tsa8",{}),(35.6,"tsa8",{"z":"out","ay":0.3}),(40.9,"enn",{"blur":True}),(47.8,"asl1",{}),(50.9,"tsa8",{"blur":True}),(53.1,"cer",{"blur":True}),(56.9,"alaj",{"z":"out"})],
 [(0,7.8,G("67 → ~100 AVIONS","La flotte d'Air Algérie d'ici deux ans")),(7.8,22.1,ST("LA FLOTTE",["12 avions reçus sur 44 commandés","46 de plus d'ici 2036","18 nouvelles lignes internationales"],"Source : El Watan")),(24.4,40.9,L("Le paradoxe","Août 2026 : appel d'offres pour la maintenance lourde à l'étranger (TSA)")),(40.9,47.8,L("Des avions envoyés à l'étranger","Faute de pièces de rechange (L'Algérie Aujourd'hui)")),(47.8,53.1,G("RÉPARER CHEZ SOI","Et attirer les avions des autres"))])
mk('partE',[(0,"alaj",{}),(10.4,"enn",{"blur":True}),(14.2,"alaj",{"z":"out","ay":0.3}),(20.2,"vvm",{}),(27.2,"aht",{"blur":True}),(34.7,"enn",{}),(42.2,"aht2",{}),(48.4,"asl1",{}),(52.2,"alaj",{"blur":True})],
 [(0,10.4,G("30 À 35 %","La part utilisée des capacités de la base en 2022 (El Moudjahid)")),(10.4,18.7,G("PRÈS DES 2/3 INUTILISÉS","Des hangars et des techniciens prêts à travailler plus")),(20.2,27.2,L("Chaque heure vendue","Du travail en Algérie et des devises")),(34.7,42.2,L("Le modèle : Ethiopian Airlines","Le plus grand centre de maintenance d'Afrique (Simple Flying)")),(52.2,59,G("Le grand atelier des avions africains ?","Dites-le en commentaire")),(59,'end',{"k":"end"})])
json.dump(P,open('plan.json','w'),ensure_ascii=False,indent=0)
print({p:v['dur'] for p,v in P.items()}, sum(v['dur'] for v in P.values()))
