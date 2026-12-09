# Texte pour le portfolio Upwork

Sur Upwork : **Profil → Portfolio → +**, puis copie-colle chaque partie.
Remplace `LIEN_DEMO` par le lien que `deploy.sh` affiche à la fin.

---

**Project title**

Odoo 20 Digital Library Module – Catalogue, Loans & Dashboard

**Your role**

Odoo developer – analysis, development, testing and deployment

**Project description**

Custom Odoo 20 module that runs a university digital library. Librarians manage books, theses and courses with 4 access levels and secure PDF viewing. Readers borrow or reserve resources, with licence limits and a waiting queue. Every view and download is logged, and a dashboard shows activity by month and category. Built with Python, XML views, QWeb reports, scheduled jobs and 25 automated tests. Deployed with Docker and HTTPS.
Live demo: LIEN_DEMO (login: bibliothecaire / bibliothecaire)

**Skills and deliverables**

Odoo · Odoo Development · Python · PostgreSQL · XML · ERP Software · Docker

**Images** (dans cet ordre, depuis `docs/screenshots/`)

1. `01-catalogue-kanban.png` – Catalogue with filters by category and type
2. `03-resource-form.png` – Resource form: access level, licences, chatter
3. `04-loans.png` – Current loans, late loans in red
4. `06-dashboard-graph.png` – Views, downloads and loans per month
5. `07-dashboard-pivot.png` – Activity by category (pivot)
6. `08-access-log.png` – Access log: who opened which file, when, from which IP

**Liens à ajouter**

- Page du projet : https://datamelainin.github.io/UPWORK/
- Démo en ligne : LIEN_DEMO
- Code : https://github.com/Datamelainin/UPWORK

En attendant la démo en ligne, tu peux déjà publier le projet sur Upwork avec
la page du projet et le code : enlève la phrase « Live demo: ... » de la
description, puis remets-la quand le serveur sera prêt.

Quand la démo est en ligne, mets aussi son lien dans `docs/index.html`
(ligne `const DEMO_URL = "";`) : le bouton « Try the live demo » et les comptes
de démo apparaîtront alors sur la page du projet.

---

Conseil : ne mets jamais le mot de passe **admin** sur Upwork, seulement les
comptes de démo `bibliothecaire` et `etudiant`.
