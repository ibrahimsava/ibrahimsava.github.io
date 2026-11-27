<div align="center">

# Ibrahim Savadogo — Portfolio

**Ingénieur logiciel Full Stack · 2 ans d'expérience**
Java / Spring Boot · Angular · Flutter · Python / Django · Data & IoT

[![Site en ligne](https://img.shields.io/badge/site-ibrahimsava.github.io-27568F?style=flat-square)](https://ibrahimsava.github.io)
[![Sans dépendance](https://img.shields.io/badge/d%C3%A9pendances-0-444?style=flat-square)](#pourquoi-un-seul-fichier)
[![Sans build](https://img.shields.io/badge/build-aucun-444?style=flat-square)](#pourquoi-un-seul-fichier)
[![Bilingue](https://img.shields.io/badge/langues-FR%20%C2%B7%20EN-444?style=flat-square)](#bilingue)
[![Thème](https://img.shields.io/badge/th%C3%A8me-clair%20%C2%B7%20sombre-444?style=flat-square)](#th%C3%A8me)
[![Accessibilité](https://img.shields.io/badge/a11y-clavier%20%C2%B7%20ARIA%20%C2%B7%20reduced--motion-444?style=flat-square)](#accessibilité)

[**Voir le site**](https://ibrahimsava.github.io) · [**Télécharger le CV**](CV.pdf) · [**GitHub**](https://github.com/ibrahimsava) · [**LinkedIn**](https://www.linkedin.com/in/ibrahim-savadogo-70063128a)

</div>

---

## Le projet en une image

L'étude de cas principale du portfolio : **COSIS**, une plateforme micro-banking découpée en neuf
microservices Spring Boot. Tous les aperçus du site sont générés par un script, dans une palette
unique, pour qu'aucune couleur ne jure avec le reste de la page.

<p align="center">
  <img src="assets/shots/cosis-archi.svg" alt="Architecture de la plateforme COSIS : gateway Spring Cloud, iam-service avec JWT RS256 et JWKS, référentiels métier, party-service, backoffice Angular, et les services loan, accounting et notification" width="100%">
</p>

---

## Ce que contient le dépôt

| Fichier | Rôle |
| --- | --- |
| [`index.html`](index.html) | **Le site entier.** HTML, CSS et JavaScript dans un seul fichier, sans dépendance ni étape de construction. |
| [`cv.html`](cv.html) | **La source du CV**, mise en page pour l'impression A4. C'est ce fichier que l'on modifie, pas le PDF. |
| [`CV.pdf`](CV.pdf) | Le CV exporté, une page, généré depuis `cv.html`. |
| [`assets/shots/`](assets/shots) | Les aperçus d'interface des projets, en SVG. |
| [`tools/make_shots.py`](tools/make_shots.py) | Le générateur des aperçus. Un seul endroit décide de la palette et de la mise en page. |
| [`tools/make_cv.ps1`](tools/make_cv.ps1) | L'export `cv.html` → `CV.pdf` (Chrome sans interface). |
| `photo_Ibrahim.jpg` | Le portrait affiché dans l'en-tête. |

---

## Les aperçus des projets

Chaque projet du site est accompagné d'un aperçu de son interface, cliquable pour l'agrandir
dans une visionneuse (flèches du clavier pour naviguer, `Échap` pour fermer).

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="assets/shots/cosis-saga.svg" alt="Saga de décaissement d'un crédit : contrats d'événements, compensations et services actifs" width="100%"><br>
      <b>COSIS · saga de crédit</b><br>
      <sub>Pas de transaction distribuée : le crédit publie un événement, le grand livre écrit ou refuse, et un refus déclenche la compensation.</sub>
    </td>
    <td width="50%" valign="top">
      <img src="assets/shots/xvibe.svg" alt="Référence de l'API XVibe : treize endpoints, authentification JWT, collections MongoDB et pipeline de déploiement" width="100%"><br>
      <b>XVibe · API de plateforme</b><br>
      <sub>Treize endpoints documentés avec OpenAPI, JWT avec jeton de rafraîchissement, MongoDB Atlas, déploiement par GitHub Actions.</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="assets/shots/skulvi.svg" alt="Classement des candidats Skulvi : scores, critères obligatoires, priorités et chaîne d'analyse" width="100%"><br>
      <b>Skulvi CV · classement de candidatures</b><br>
      <sub>Le modèle de langage extrait le profil ; le score, lui, est calculé en Java — déterministe et rejouable.</sub>
    </td>
    <td width="50%" valign="top">
      <img src="assets/shots/erp.svg" alt="Tableau de bord du pipeline ERP : R² de 0,87, segments K-Means, anomalies et volume traité" width="100%"><br>
      <b>Pipeline ERP automatisé</b><br>
      <sub>Six étapes, de la base MySQL au rapport PDF, avec trois modèles scikit-learn et des métriques publiées à chaque exécution.</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="assets/shots/rabbitmq.svg" alt="Supervision d'une inscription découplée : latence de 40 ms, file vide, e-mails envoyés sans échec" width="100%"><br>
      <b>Inscription découplée · RabbitMQ</b><br>
      <sub>L'API répond en 40 ms parce qu'elle publie un événement au lieu d'attendre le serveur SMTP.</sub>
    </td>
    <td width="50%" valign="top">
      <img src="assets/shots/irrigation.svg" alt="Application Flutter d'irrigation : humidité du sol, historique, volume d'eau et carte des parcelles" width="52%"><br>
      <b>Irrigation intelligente</b><br>
      <sub>Capteurs ESP32, synchronisation Firebase, pilotage de la vanne depuis une application Flutter.</sub>
    </td>
  </tr>
</table>

> Les autres aperçus — gestion scolaire, authentification mobile, architecture en couches,
> calcul des moyennes, annuaire RH, tickets de support — se trouvent dans
> [`assets/shots/`](assets/shots).

---

## Mettre à jour le site

### Les textes

| Ce que vous changez | Où |
| --- | --- |
| Texte français | Directement dans `index.html`. |
| Texte anglais | Dans l'objet `EN`, en bas de `index.html`, sous la même clé `data-i18n`. |
| Un projet mis en avant | Le bloc `<article class="case">` correspondant. |
| Un projet de la grille | Le bloc `<a class="card">` correspondant. |

> **À retenir :** tout texte visible porte un attribut `data-i18n="clé"`. Si vous ajoutez une
> phrase en français sans ajouter sa clé dans `EN`, elle restera en français après bascule
> de langue. Ce n'est pas une erreur bloquante, mais cela se voit.

### Les aperçus d'interface

```bash
python tools/make_shots.py
```

Le script réécrit tout `assets/shots/`. Pour ajouter un projet, on écrit une fonction
`shot_<nom>()` qui assemble les briques existantes — `kpi`, `bars`, `area`, `table`, `flow`,
`sidebar`, `browser`, `phone` — puis on l'enregistre dans `SHOTS`.

> **Pourquoi des SVG générés plutôt que de vraies captures ?** Une vraie capture apporte les
> couleurs de l'application, du texte illisible une fois réduit, et parfois des données qui
> n'ont rien à faire en ligne — un mot de passe de développement ou un jeton dans une fenêtre
> Postman, par exemple. Les aperçus générés restent nets à toutes les tailles, partagent la
> palette du site, et ne contiennent que ce que l'on a décidé d'y mettre.

### Le CV

On modifie `cv.html`, puis :

```powershell
powershell -ExecutionPolicy Bypass -File tools\make_cv.ps1
```

Le script exporte `CV.pdf` sur **une page A4**. Si une modification fait déborder sur une
seconde page, c'est visible immédiatement :

```bash
python -c "from pypdf import PdfReader; print(len(PdfReader('CV.pdf').pages))"
```

### La photo

Remplacer `photo_Ibrahim.jpg`. Un portrait vertical (ratio 4:5) convient au cadre de l'en-tête.

---

## Choix techniques

### Pourquoi un seul fichier

Pas de `npm install`, pas de `build`, pas de dépendance à mettre à jour. On ouvre `index.html`
dans un navigateur et on voit le résultat ; on pousse sur `main` et GitHub Pages sert le site.
Un portfolio qui ne compile plus au bout de six mois, c'est un portfolio qui n'est plus à jour.

### La palette

Des neutres (graphite, ivoire) et **un seul accent**, un bleu acier. Les icônes de technologies
sont affichées en monochrome et ne reprennent leur couleur de marque qu'au survol : vingt logos
coloriés côte à côte, cela ne fait pas une page, cela fait un nuancier.

| Rôle | Clair | Sombre |
| --- | --- | --- |
| Fond | `#FBFAF8` | `#0B0D10` |
| Texte | `#15171A` | `#E8E5DF` |
| Accent | `#27568F` | `#6FA2DE` |

### Thème

Clair et sombre. Le thème suit d'abord `prefers-color-scheme`, puis le choix de la personne,
mémorisé dans `localStorage`.

### Bilingue

Français et anglais, sans rechargement ni duplication de page. Le français est lu depuis le
HTML au démarrage, l'anglais vient de l'objet `EN`.

### Accessibilité

- Navigation complète au clavier, lien d'évitement, `:focus-visible` sur tous les éléments actifs.
- Visionneuse et palette de commandes en `role="dialog"` avec `aria-modal`, et restitution du focus à la fermeture.
- `prefers-reduced-motion` coupe les animations, le signal animé et le suivi du curseur.
- Les aperçus portent une description complète en `alt`, pas un simple « capture d'écran ».

### Détails

- Barre de progression de lecture, indicateur de section qui glisse sous le lien actif.
- Palette de commandes : `Ctrl K` ou `/` — sections, projets, aperçus et actions.
- Activité GitHub en direct, lue depuis l'API publique, mise en cache dix minutes par session.
- Les apparitions au défilement passent par un `IntersectionObserver`, ce qui évite le piège
  classique : arriver sur `/#contact` et trouver toute la page au-dessus restée invisible.

---

## Mise en ligne

GitHub Pages sert la branche `main` à la racine. Un `git push` suffit, il n'y a rien à construire.

```bash
git add -A
git commit -m "Votre message"
git push
```

---

<div align="center">
<sub>© Ibrahim Savadogo · Abidjan, Côte d'Ivoire</sub>
</div>
