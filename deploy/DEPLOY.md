# Mettre la démo en ligne (guide en français)

Résultat : ton module tourne sur Internet, en HTTPS, avec des données de démo.
Tu mets le lien sur Upwork et les clients le testent avec les comptes
`bibliothecaire` et `etudiant`.

Ce dont tu as besoin :
- un serveur Linux (VPS) avec **2 Go de RAM minimum**, Ubuntu 24.04, que tu loues toi-même
- environ 15 minutes

Le script `deploy.sh` a été testé de bout en bout avec Docker (installation,
mise à jour, remise à zéro).

## 1. Louer un serveur

N'importe quel VPS convient (Hetzner, DigitalOcean, OVH, Contabo, ...).
Choisis Ubuntu 24.04 et au moins 2 Go de RAM. Note l'**adresse IP** du serveur.

Si ton hébergeur a un pare-feu, ouvre les ports **22, 80 et 443**.

## 2. Se connecter au serveur et installer Docker

Sur ton Mac :

```bash
ssh root@ADRESSE_IP
```

Puis sur le serveur :

```bash
curl -fsSL https://get.docker.com | sh
```

## 3. Envoyer le projet sur le serveur

Solution simple, depuis ton Mac (pas besoin de GitHub) :

```bash
scp -r ~/UPWORK root@ADRESSE_IP:/root/
```

Ou, si le repo GitHub est public, sur le serveur :

```bash
git clone https://github.com/Datamelainin/UPWORK.git /root/UPWORK
```

## 4. Lancer le déploiement

Sur le serveur :

```bash
cd /root/UPWORK/deploy && ./deploy.sh
```

Le script demande le nom de domaine. Appuie juste sur **Entrée** pour utiliser
l'adresse gratuite proposée, par exemple `65-21-10-4.sslip.io` (elle est faite
à partir de l'IP du serveur, rien à acheter). Si tu as ton propre domaine,
crée d'abord un enregistrement DNS `A` vers l'IP du serveur, puis tape ce domaine.

À la fin, le script affiche le lien `https://...` et les comptes de démo.
Le mot de passe **admin** est dans `deploy/.env` (ligne `ADMIN_PASSWORD`) :
garde-le pour toi, ne le mets jamais sur Upwork.

## 5. Remettre la démo à zéro chaque nuit

Les visiteurs peuvent modifier ou supprimer des données. Pour repartir d'une
base propre chaque nuit à 3 h, sur le serveur :

```bash
(crontab -l 2>/dev/null; echo "0 3 * * * /root/UPWORK/deploy/deploy.sh reset >> /root/UPWORK/deploy/reset.log 2>&1") | crontab -
```

## Commandes utiles (sur le serveur, dans `/root/UPWORK/deploy`)

| Besoin | Commande |
|---|---|
| Voir les journaux d'Odoo | `docker compose logs -f odoo` |
| Mettre à jour le module après une modification | recopie le dossier (ou `git pull`), puis `./deploy.sh` |
| Remettre la démo à zéro maintenant | `./deploy.sh reset` |
| Arrêter la démo | `docker compose down` |

## Sécurité déjà en place

- HTTPS automatique (certificat Let's Encrypt via Caddy)
- La base PostgreSQL et Odoo ne sont pas exposés directement sur Internet
- Le gestionnaire de bases d'Odoo est désactivé, une seule base visible
- Mots de passe aléatoires créés au premier lancement (fichier `.env`, jamais envoyé sur GitHub)
