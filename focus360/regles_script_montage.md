# OBJECTIF AUDIENCE (TONY 31/12, PRIORITAIRE) : 50 à 80 % des vues hors d'Algérie (France d'abord, puis Canada, Belgique, Suisse)
Point de départ 28 j : Algérie 47,7 %, France 32,2 %, Canada 1,6 %. Chaque vidéo doit être pensée pour un spectateur qui vit en France.
SCRIPT
- Écrire pour quelqu'un en France : français de France, pas de sigles algériens non expliqués (APN, wilaya, ANP... expliqués en 3 mots la 1re fois).
- Montants : toujours donner l'équivalent en euros à côté des dinars ou des dollars (ex. « 310 milliards de dinars, environ 2 milliards d'euros »), vérifier le taux du jour.
- Comparaisons françaises : distances (« comme Paris-Lyon »), ouvrages (« plus long que le viaduc de Millau »), prix (« le prix d'un billet Paris-Alger »), uniquement si le chiffre est exact.
- Un passage « et pour vous, en France ? » dans chaque vidéo quand c'est vrai : vols, visas, consulats, transferts d'argent, retraites, investir au pays, vacances d'été.
- Hook : partir d'une situation que vit un Algérien de France (« Vous prenez l'avion Paris-Alger cet été… ») quand le sujet s'y prête.
SEO
- Titres : mots que cherche un public français (« Algérie », « France », « diaspora », « Algériens de France », noms de villes connues), question + chiffre, moins de 70 caractères visibles.
- Description : 1re phrase avec les mots-clés France/Algérie ; une ligne « Pour la diaspora : … » ; chapitres ; sources.
- Tags : diaspora algérienne, Algériens de France, Algérie France, Algériens du Canada, Montréal, + sujet.
- Catégorie 25, langue de la vidéo et de l'audio : français (defaultLanguage fr, defaultAudioLanguage fr-FR via Composio PUT /videos snippet après l'upload, si le quota le permet).
SUJETS (précision Tony 31/12)
- NE PAS changer les sujets : on garde exactement la même ligne (grands projets, actu du pays, récaps). La diaspora veut tout savoir sur ce qui se passe au pays, nos sujets l'intéressent déjà.
- On change seulement la façon de cibler : SEO (titre, description, tags, langue), formulation pour un spectateur en France, équivalents en euros, et l'angle diaspora quand il existe vraiment.
- Suivre chaque semaine la part France dans Studio (vidiq_channel_analytics dimension country) et la noter dans news_log.md.

# CIBLER LA DIASPORA FRANCE / CANADA (TONY 31/12 ; audience 28 j : Algérie 47,7 %, France 32,2 %, Canada 1,6 %, 89 % hommes)
- Dans chaque vidéo, au moins un passage « ce que ça change pour les Algériens de France / du Canada » quand c'est vrai (vols, visas, consulats, banques, prix, douane, retraites, double nationalité).
- Dans chaque récap : une rubrique « Diaspora » (Air Algérie Paris/Marseille/Lyon/Montréal, consulats, démarches à distance, accords France-Algérie, Québec).
- Titres : citer la France ou la diaspora seulement si le sujet la concerne vraiment (pas d'appât).
- Description : une phrase pour la diaspora + tags « diaspora algérienne », « Algériens de France », « Algériens du Canada », « Algérie France », « Montréal » quand c'est pertinent. Langue de la vidéo = français.
- Horaire : 18:00-19:00 Alger = même heure à Paris, 12:00-13:00 à Montréal : garder.

# CLIPS VIDÉO (TONY 31/12)
- Mélanger photos ET courts extraits vidéo dans les reportages et les actus (pas seulement le président : ministres, responsables, chantiers, inaugurations).
- UNIQUEMENT des chaînes officielles : Présidence, APS, EPTV / Canal Algérie / AL24 News, ministères, entreprises publiques (Sonatrach, Air Algérie, ports...). Jamais France 24, BFM, Al Jazeera, Echorouk TV ou autre chaîne privée/étrangère.
- S'il y a le moindre risque (musique dans l'extrait, logo d'une chaîne privée, doute sur la source, extrait long), NE PAS l'utiliser : rester sur les photos.
- Extraits de 5 à 20 s, au total 10 à 15 % max de la vidéo, toujours entourés de notre narration.
- Son original gardé, musique coupée pendant l'extrait, sous-titres français traduits par nous (vérifier la transcription avec faster-whisper), crédit à l'écran « Images : Présidence / EPTV ».
- Méthode : vidiq_video_upload avec le lien YouTube (import en arrière-plan, vidiq_job_poll) → curl du videoUrl (storage.googleapis.com est joignable) → ffmpeg pour couper.

# RÈGLE DE DURÉE (TONY 31/12, PRIORITAIRE)
- Toute vidéo principale (reportage, actu, récap) dure AU MINIMUM 12 minutes. Viser 12 à 15 min, soit environ 1 900 à 2 300 mots de script, en 6 à 7 requêtes TTS de 300 à 400 mots.
- Avant le TTS, compter les mots : si moins de 1 900, ajouter du contenu sourcé (contexte, chiffres, témoignages, cartes), jamais du remplissage.
- Après le montage, vérifier la durée avec ffprobe : si moins de 12:00, ne pas publier, compléter le script.

# Focus 360 : règles script + montage (Tony, 29/12/2026) — À LIRE AVANT CHAQUE VIDÉO

Constat de Tony : les vues ont augmenté depuis qu'on soigne le script. Priorité : script, puis sujets (suivre la chaîne ملفات وأسرار, voir gf_topics.md), puis montage.

## Script (rétention)
1. Les 8 premières secondes décident : ouvrir sur un chiffre précis, une contradiction ou une image-problème, en « vous ». Jamais « Bienvenue » en premier.
2. Avant 30 s : dire la réponse « évidente » puis promettre autre chose (« ce n'est pas ce que vous croyez ») + annoncer le payoff de la fin (boucle ouverte).
3. Premier « pattern interrupt » vers 25-35 s (là où les gens décrochent le plus) : question directe au spectateur, changement de rythme, carte animée.
4. Chaque partie ferme une boucle et en ouvre une autre. Transitions en « mais / donc / sauf que », jamais « et puis ».
5. Un élément humain toutes les ~90 s : une personne nommée, une citation courte vérifiée, un lieu concret.
6. Relancer l'attention toutes les 30-60 s (nouvelle info, chiffre, question, changement visuel).
7. Phrases courtes, chiffres précis, rien qui « explique » sans faire avancer l'histoire. Explications simples (pas d'énumérations).
8. Fin : livrer clairement le payoff promis, une seule question en commentaire, une seule fin « Abonnez-vous à Focus 360 ».

## Montage
1. FLOU : seulement quand un grand texte (carte big / stat / timeline) est posé sur une image. Jamais pour un simple bandeau (lower third), jamais 2 plans flous d'affilée. Les photos doivent rester visibles. (render_gf.py : flou adouci 12 px, luminosité 0,68.)
2. CARTES ANIMÉES : utiliser pipeline/mapgen_anim.py (carte sans tracé + imgs/route_<nom>.json) et dans le plan {"img":"<carte>","route":"<carte>","focus":[x*1.25,y*1.25 de la destination]} : le tracé se dessine, les villes pulsent, la caméra glisse vers la destination.
3. Varier les mouvements : z "in", "out", "pl"/"pr" (panoramique) ; aucun plan > 7 s ; fondu enchaîné 0,3 s entre plans (intégré dans render_gf.py).
4. Chaque nouvelle partie commence par un changement visuel fort (carte, stat, photo nouvelle).
5. AUDIO : après l'ASR final, TOUJOURS lancer pipeline/debuzz.py words.json partA partB ... (supprime le grésillement « talkie-walkie » de Gemini après le dernier mot et dans les pauses), puis vérifier la fin de chaque bloc.
