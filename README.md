# Cockpit Namib

Application web mobile d'assistance à un explorateur en conditions extrêmes.
Réponse au sujet Nuit de l'Info « L'assistance numérique d'un explorateur en conditions extrêmes » (édition 2018, porté par Stéphane Lévin).

## Lancer
    python3 -m http.server 8000
puis ouvrir http://localhost:8000. Sur téléphone, héberger en HTTPS (GitHub Pages) pour le GPS, les capteurs et le mode hors ligne.

## Couverture du sujet
| Besoin | Réponse |
|---|---|
| Cockpit numérique | Environnement, physiologie, risque thermique, prévisions, carte, GPS, photo |
| Alertes | Serpent, orage, coup de chaleur, eau basse : visuel, son, vibration |
| Check-list et suivi | Protocoles quotidiens horodatés, retards, journal |
| Préparation de sortie | Eau et rations selon la durée, charge minimale, connectique, verdict |
| Télé-assistance | Inactivité, chute, test de réaction, SOS automatique, rapport QG |
| Robot | Commandes QrX16 (simulées) |

## Version Android apk est variable pour telecharger

## Réel ou simulé
Réel (si l'appareil l'autorise) : GPS, météo Open-Meteo, accéléromètre, batterie, photo, vibration, son, stockage local.
Simulé : physiologie, CH2019, QrX16, RFID, énergie et eau du camp. Les rapports restent sur l'appareil, aucune liaison QG.
Les seuils et le score de vigilance sont indicatifs et n'ont aucune validation médicale. Le WBGT est une estimation.

## Modifier
Éditer `src/page.html`, puis `python3 build.py`.
