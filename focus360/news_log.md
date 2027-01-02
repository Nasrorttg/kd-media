# Focus 360 news log (rebuilt 16/12/2026 after environment reset)
- EP36 3sVV7qYm8Bc 15/12 Maza Fennec d'or (public)
- EP37 bWLJkGlldXk 16/12 Khelif 1er combat pro, publishAt 19:00 worked (public). embeddable false by mistake, fixed 17/12.
- EP38 17/12 Tebboune essais nucléaires + pas de CAN 2027/2028 (see ep38/meta.json)
Pipeline: focus360/pipeline. Keys in /home/claude/.sec/keys.txt (not in repo). tts2.py now has no style prefix (Gemini read it aloud).
Publishing: PUT '/videos?part=snippet,status' with status.publishAt right after upload (include embeddable true).
- EP38 ywJXLdGuZHU 17/12 Tebboune essais nucléaires + CAN, publishAt 19:00
- 18/12 and 19/12 runs MISSED: the 18/12 trigger reached the session only on 20/12 (session asleep). Tony noticed.
- EP39 20/12 recap 18-20/12 (Chaâl, Londres BTP, MCA Radès, tourisme), publish 17:00 Algiers on Tony's request
- EP39 oqJCppeZNlk 20/12 recap, publishAt 17:00 Algiers
- EP40 21/12 Oued Mouilah ONU + drogue + bus MCA + anticancéreux. Weekday: proxy quota already exhausted at 15:41 (403 quotaExceeded), so publishAt PUT impossible; MULTIPART has no publishAt param.
- EP40 AYTQ1U4krWw 21/12 Oued Mouilah ONU (Tony scheduled it, public)
- EP41 22/12 binationaux sans visa 2027 + otages chinois + Chikhi
- EP41 fOyZxGrY5s4 22/12 binationaux visa 2027
- EP42 23/12 FIRST with teaser/open-loop format (Air Algérie 56 avions first, Jardim offer kept for the end). Tony schedules publish himself today.
- EP42L 23/12 LONG version (8 min, 6 TTS blocks, buildplan.py with word cues) on Tony's request; replaces short EP42.
- EP42L EzvWS8kCx08 23/12 long version uploaded PRIVATE via vidIQ (Focus 360 now the only vidIQ-connected channel; Karma & Drama removed). Tony schedules it.
- EP43 24/12 Tebboune Parlement 28/12 + partis CIC + LF2027 53% hausses, intempéries, consulats/GNV, Retailleau/CNews, Maghreb, teaser Gouiri club des six + banc des Verts (9:48). vidIQ draft postId 0fdcc4d4-6697-49fe-8f78-4658176ec02d (publishAt 19:00 Paris) waiting for Tony's OK. Gemini TTS repeated the last sentence of partA: always check block endings in words.json.
- EP43 MSsmdeLjdJ0 24/12 uploaded via vidIQ 18:32 (publishAt 19:00 requested; scheduledFor came back null, Tony to confirm in Studio).
- EP44 25/12 Dialogue national 13 partis (lead), Jil Jadid, 69 vols FR, Alger-Athènes, Tunisie -29%, Gleizes 544 j, FPA/Tosyalı/handball, derby USMA-MCA + Noël, teaser Yaïr Lapid (10:10). vidIQ draft d64112f6-85fe-4d1a-8dd0-f76148b5363e rev f386bf7c, publishAt 19:00, waiting Tony's OK.
- EP44 w2AUbzdboRs 25/12 uploaded via vidIQ 17:10 (v2 with Lapid 2018/2021 context, 11:20). publishAt 19:00 requested; Tony to confirm in Studio.
- EP45 26/12 Chengriha à Niamey (lead), Edison/Tunisie gaz, Tosyalı/or, carte 10 ans/Athènes/Beaugé, derby USMA 2-0 MCA, teaser Jardim contrat + Ounas (9:55). vidIQ draft 4b3782d7-aabd-4a06-8f75-7eec248b84b2 rev fa94cbac, publishAt 12:00, waiting Tony's OK. NOTE: Tony expects drafts to be uploaded (asked 25/12 'pas en privé ? upload now').
- GF01 26/12 GRAND FORMAT n°1 (new weekly series, Tony's idea from channel ملفات وأسرار): Gara Djebilet, 'Pourquoi l'Algérie a construit 950 km de rails en plein Sahara ?' (7:56), folder focus360/gf01, scripts in /home/claude/news47 (mapgen.py for route maps). vidIQ draft 6875954c-8057-4692-97fa-3a1523152c22 rev 00ffd86f private, waiting Tony's OK. Avoid the L'Algérie Aujourd'hui train 'illustration' (looks like Etihad Rail).
- EP45 RS_FfFl2bkQ published public 26/12 15:20. GF01 nYPlISb_8qo uploaded 26/12, publishAt 27/12 18:00 requested (Tony: one today, the other tomorrow); Tony to confirm schedule in Studio.

## EP46 — 27/12/2026 (dimanche) — folder news48, kd-media/focus360/ep46
- Titre : Soldats algériens au Niger : Chanegriha à Kafra, à 85 km de la frontière (10:09, 7 blocs A B G C D E F)
- Sujets : ANP à Kafra (citation « bouclier » vérifiée LNT), médiation Niger-Tchad, Menfi, Orbis/IISS, dialogue national + discours lundi, Air Algérie 7 287 €, visa Nantes, blé 8,5 Mt, levure Aïn Oussera, FPA 803, Dakar, gaz en dinars, CRB 2-1 Akbou, Jardim (non officiel), handball Grèce, Ania Timsit ; teaser : soldats russes de Souk Ahras (TSA)
- vidIQ uploadId b8164b56-173d-4292-8c23-1b15519dc1bc, postId 0f5d18d6-f134-468a-9315-66e73a54f31c rev 26098b31, publishAt 27/12 12:00 Paris — en attente OK Tony

## 28/12 — NOUVEAU FORMAT (Tony)
- À partir du 29/12 : chaque jour un MOJEZ court « L'essentiel » (4-6 min) publié 13:00 Paris + un GRAND FORMAT (8-12 min) publié 19:00 Paris.
- Sujets des Grands formats : lire focus360/gf_topics.md (analyse de ملفات وأسرار) et prendre le prochain sujet non fait.

## EP47 — 28/12/2026 — folder news49, kd-media/focus360/ep47
- Titre : « Alger est une ville pour les Algériens » : ce qu'une Britannique a vu en Algérie (8:28, blocs A C D E F G)
- Le discours de Tebboune devant le Parlement (commencé 14:49) n'avait encore aucun contenu publié à 17:15 : intro qui annonce une vidéo complète. À FAIRE le 29/12 : vidéo « grosse actu » sur le discours (APS, El Watan, TSA).
- Sujets : Tchad-Niger « Déclaration d'Alger » + TSGP, Caroit et l'accord de 1968, FMI 4e économie, Air Algérie 56 avions, ligne minière Est, CERIST IA, Verts bilan 2026, Jardim, Chiakha ; teaser : Yvonne Ridley
- vidIQ uploadId c41b190c-c525-4419-b9c9-56c861526ae1, postId 8d897406-1a4f-49c7-8288-98b7adc5d270 rev c8780f9f, publishAt 19:00 Paris, publié via vidIQ : mQG_dSwe6ys
- EP46 (postId 0f5d18d6…) toujours en brouillon, non publié.

## EP48 — 28/12/2026 (soir) — vidéo spéciale discours Tebboune — folder news50, kd-media/focus360/ep48
- Titre : Enlèvement déjoué au Niger, MUJAO, Émirats : les révélations de Tebboune (6:00, 4 blocs)
- Fait à la demande de Tony : enlèvement de cadres Sonatrach déjoué à Kafra, « pas de nouveau Tiguentourine », MUJAO (Gao 2012, Tahar Touati), Émirats et mercenaires, Nigeria/TSGP, prêt à étendre le déploiement au Niger, « mentalité coloniale ».
- vidIQ uploadId 0415f8d8-2f08-44da-9808-e3e880a8ff1a, postId df3ba9fd-ea02-4975-bbd9-182169c6b2d2 rev 7e5bc63a, publishAt 21:00 Paris, publié via vidIQ : uia7NG4dwUg
- Donc le 29/12 : PAS besoin d'une autre vidéo sur le discours (sauf volet économique si gros chiffres) → faire le reportage GF02 (gf_topics.md).
- 28/12 20:25 : Tony a demandé d'arrêter la publication (pas « neutre » : suivre les déclarations officielles). Ancienne version uia7NG4dwUg remise en privé sans date (à supprimer par Tony dans Studio).
- EP48 v2 (7:02, blocs A B C D E) : sans réaction de la presse marocaine ; « services maghrébins » sans les nommer (le président n'a pas cité le Makhzen) ; histoire complète du MUJAO (Tindouf oct. 2011, Tamanrasset 3 mars 2012, Gao 5 avril, Ouargla 29 juin, Touati 1er sept., fusion Al-Mourabitoune août 2013) ; volet social (salaires 100 %, quartiers précaires, éducation 3,5 % PIB, santé). uploadId 9a16c0b2-27fe-4e08-9630-ab06f49acaac, postId 37a1612b-e965-4904-8691-e926e6c6af4b rev 387c9bda, publishAt proposé 29/12 12:00 Paris, en attente OK Tony.
- RÈGLE TONY (28/12) : sur les déclarations officielles algériennes, ne pas être « neutre » : présenter les déclarations du président et les infos officielles (APS, presse algérienne) comme ligne du journal, sans relayer les contre-discours étrangers ; ne jamais lui faire dire ce qu'il n'a pas dit (ex. il n'a pas nommé le Maroc).
- EP48 v3 (6:20) : bloc MUJAO raccourci à la demande de Tony (« explication simple + l'affaire des diplomates de Gao », sans la liste des attentats). uploadId 2f66b7d2-da37-4e46-87dc-dd94b7c7cbfa, même postId 37a1612b…, nouvelle rev c8e38120, publishAt prévu 29/12 12:00 Paris, en attente OK Tony. Fichiers : /home/claude/news50 (vo_v2 = version précédente).
- RÈGLE TONY : quand on explique un groupe armé, rester simple, ne pas énumérer toutes ses opérations ; garder l'événement qui touche l'Algérie.

## 29/12/2026 — DÉCISION : REPORTAGE (le discours de Tebboune a déjà sa vidéo EP48 v3, en attente OK pour 12:00)
## GF02 — Pourquoi une compagnie française a fait réparer son avion à Alger ? (6:53) — folder news51, kd-media/focus360/gf02
- ASL Airlines France (737-700, 14 jours, déc. 2022, AeroWeb/Air Journal/Ennahar), ASL 2025 (Journal de l'Aviation), ATR client de lancement 2024, ENAC 30 cadres, SNTMA, base 500 M$ et 30-35 % de capacité (El Moudjahid 2022), AH Technic 7/12/2026 (TSA, El Watan), flotte 67 → ~100, appel d'offres août 2026 (TSA), Ethiopian (Simple Flying). Teaser : 30-35 %.
- Gemini a halluciné la fin du bloc A (EASA, « main-d'œuvre bon marché », « 3 % ») : coupé. TOUJOURS vérifier l'ASR de chaque bloc.
- vidIQ uploadId d5ae8bd1-f0e9-4a87-ba56-9615fe540657, postId 885ffa1c… publié via vidIQ : 1o8WVHAjGSQ (publishAt 19:00 Paris).
- gf_topics.md : n°1 fait. Prochain : tunnel de Jijel.

## 30/12/2026 — DÉCISION : REPORTAGE (pas de très grosse actu ; actus ordinaires → news_backlog.md)
- Chiffres 30/12 matin : GF01 rails Sahara 22 452 vues, EP47 7 415, EP48 v3 (uia7NG4dwUg, publique) 3 754, GF02 (1o8WVHAjGSQ) seulement 46 vues après 14 h → à surveiller (sujet aviation/France moins porteur ?).
- Commentaires : 15 réponses courtes postées (Composio POST /comments), trolls et attaques politiques ignorés.
## GF03 — Pourquoi l'Algérie perce les montagnes de Jijel pour une autoroute de 110 km ? — folder news52, kd-media/focus360/gf03
- Sources : El Watan (août 2025), El Moudjahid (janv. et oct. 2025), Radio Algérie (janv. 2025), Horizons (fév. 2025, avril 2026, déc. 2026), El Massa (juin 2021, tunnel 1 850 m), Echorouk, APS (12/11/2026 68 %, 14/01/2026 30 km prévus), Sarih (quais Algérie 1-4), Dzair Tube (Bulk Prudence), AQS/El Watan (545 000 t), Radio Algérie (Sayoud, extension 26 Mt).
- GF03 (6:50, blocs A-F) : uploadId 04021c69-9453-4611-a299-f98531242a71, postId cdc44f21-04d0-43c7-9500-085023aa9737 rev 5d4d7ffd, publishAt 30/12 18:00 Alger, en attente OK Tony. Commit bfa287a. Vignette : focus360/gf03/GF03_thumb.jpg (à poser à la main dans Studio).
- gf_topics.md : n°2 fait. Prochain : sous Alger (métro, tunnels).
- GF03 publié via vidIQ : _AhW-rE4Kpo (publishAt 30/12 18:00 Alger, à confirmer dans Studio). Quota API YouTube épuisé le 30/12 après les réponses aux commentaires.

## 31/12/2026 — DÉCISION : RÉCAP (backlog ouvert le 30/12 + fin d'année ; pas de très grosse actu)
- Pourquoi : les vidéos actu font mieux que les derniers reportages (EP47 9 020, EP48 5 109 vues contre GF02 269 et GF03 94 au 31/12 matin ; GF01 reste en tête avec 24 865). Récap de fin d'année avec les actus du backlog.
- Commentaires : 6 réponses courtes, trolls/insultes et attaques politiques ignorés (kizion7809, QuantiqueQ, kriblackpearl1279).
## RC01 — récap 28-31/12 — folder news53, kd-media/focus360/rc01
- RC01 « 51e économie mondiale, 30 milliards récupérés : ce qu'il fallait retenir en Algérie » (5:54, blocs A-F) : uploadId 1772557f-f95e-420b-9a9a-fd8ae7af75d7, postId 95f70abb-d806-4e64-a6d2-ec7b761aa697 rev 80ed78a5, publishAt 31/12 18:00, en attente OK Tony. Commit f536c65. Vignette rc01/RC01_thumb.jpg.
- Backlog : actus du 30/12 utilisées (Tosyali, diaspora, Air Algérie, Barcelone, Sahel). Restent : Boulos, commerce Chine/Malaisie, sable 300 Ma, JO 2028.
- Prochain reportage : sous Alger (métro, tunnels).
- 31/12 13:37 Tony : publier RC01 à 19:00 (pas 18:00) → draft déplacé (rev 4ffcae80) et publié via vidIQ. Règle Tony : toutes les vidéos font AU MOINS 12 minutes désormais (ajoutée en tête de regles_script_montage.md et au prompt quotidien).
- RC01 publié via vidIQ : rCTDTMPOtVM, publishAt 31/12 19:00 Alger (à confirmer dans Studio).

## 01/01/2027 — DÉCISION : REPORTAGE (pas de très grosse actu ; récap fait hier)
- Chiffres 01/01 matin : RC01 (récap) 8 576 vues en une nuit, GF03 1 382 (décollé), GF02 372, GF01 27 523. Le format récap marche : prochain récap le 03/01 ou 04/01.
- Sujet : le rail Laghouat - Tamanrasset (gf_topics n° 11), relancé par l'article TSA du 01/01 et le discours du 28/12 ; suite naturelle de GF01 (rails Sahara, notre meilleure vidéo).
- Commentaires : 9 réponses courtes ; ignorés : DJAMEL-r5y (insulte), mustaphamestari6022 (provocation), ناني94250 (moquerie).
## GF04 — rail Alger - Tamanrasset — folder news54, kd-media/focus360/gf04 ; cible ≥ 12 min
- Clips : recherche YouTube faite, aucune chaîne officielle (seulement Ennahar, Echorouk, El Watania, chaînes perso) → pas d'extrait vidéo, photos seulement.
- GF04 « Pourquoi l'Algérie construit 2 000 km de rail jusqu'à Tamanrasset ? » : 12:09 (7 blocs, 2 232 mots, pauses de 0,38 s en fin de phrase), commit c1afc9a, uploadId a7ec4396-6256-4aab-b33e-ce86af3baa2e, postId f7b83535-58ab-407e-b485-ab1581a3fb24 rev ed554abc, publishAt 01/01 18:00, en attente OK Tony. Vignette gf04/GF04_thumb.jpg.
- Bug corrigé : clean.py coupait le début d'un bloc si un mot commençant par « pos » (« posent ») était dans les 20 premiers mots (héritage d'un ancien préfixe TTS). Logique retirée (pipeline/clean.py mis à jour).
- gf_topics : n° 11 (rail Laghouat - Tamanrasset) fait. Prochain : sous Alger (métro, tunnels) ou récap 03/01.
- GF04 publié via vidIQ (Tony : « 7 ») : YpUyR-PT6yw, publishAt 01/01 19:00 Alger. Tony a choisi 19:00 deux jours de suite.

## 02/01/2027 — DÉCISION : RÉCAP (RC02)
- Pourquoi : RC01 (récap) = 15 228 vues, meilleur format récent ; beaucoup d'actu diaspora (LF 2027 en vigueur : passeport, CCR, matériel pro, apostille) + Sahel + Banque d'Algérie + Jardim. Frappes USA/Israël sur l'Iran (nuit du 1er au 2) traitées en segment attribué (Reuters, médias US), angle pétrole ; sort de Khamenei non confirmé, dit comme tel.
- Chiffres 02/01 : RC01 15 228, GF01 30 665, GF03 2 337, GF04 403.
- Commentaires : 3 réponses (RyGh-cv4wx musique trop forte → musique baissée à 0,045 ; mostefaHelhal ; abdelkaderbelhadj1886). Ignorés : kontact-xo8yw, durvertité, Prométhée2980.
- RC02 : dossier news55, 8 blocs (2 180 mots), pauses 0,38 s, fin d'écran +6 s ; ~12:11. partA refaite (TTS lisait « 2024 » au lieu de 2027 → phrase sans année).
- RC02 « Passeport, CCR, 20 000 DA : ce qui change pour les Algériens de l'étranger en 2027 » : 12:11, 83,7 Mo (crf 26), musique 0,045, commit cdc9f8e, uploadId 78a695fd-2ac6-4ee6-98b1-3fcdbefac75a, postId cdfdad3e-cb0e-44fa-8211-2205910c9b7a rev c9fab7fc, publishAt 02/01 19:00 proposé, en attente OK Tony. Vignette rc02/RC02_thumb.jpg.
- 14:00 Tony demande d'ajouter en urgence le retrait des billets 1000 DA (1992, 1998) et 2000 DA (2011), date limite 31/01. Ajouté en ouverture (partN, 92 s, billets recadrés de l'image envoyée par Tony + carte comparative). Nouveau titre « Billets de 1000 et 2000 DA retirés : lesquels ? Et ce qui change pour la diaspora en 2027 ». Durée 13:44, 87,4 Mo (crf 27), commit 7400c3e, uploadId 5f72f1aa, même postId cdfdad3e rev bdee1dba, 19:00 proposé, en attente OK.
