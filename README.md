# Le Cèdre Kinshasa, proposition de site

Démo statique multipage conçue comme support de prospection pour Le Cèdre, restaurant et lounge libanais récemment ouvert à Ngaliema, Kinshasa.

## Pages

- `index.html`: accueil et découverte du lieu
- `menu.html`: aperçu honnête des familles culinaires
- `reservation.html`: réservation préparée dans WhatsApp
- `contact.html`: informations pratiques et demande de contact

## Lancer localement

```powershell
python -m http.server 8000
```

Puis ouvrir `http://localhost:8000/`.

## Sources publiques

Les informations et photographies du restaurant proviennent de son profil public [Instagram @lecedre.kin](https://www.instagram.com/lecedre.kin/), consulté le 11 juillet 2026. Le site n'invente ni horaires, ni prix, ni avis, ni composition complète de carte. Il indique clairement son statut de proposition indépendante.

## Confidentialité

Le dossier local `/mailsender/` est ignoré par Git. Il contient les scripts de prospection et les variables SMTP, jamais les fichiers publics du site.
