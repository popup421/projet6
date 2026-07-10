Règles générales que je respecte

  - Commentaires ignorés : je ne lis ni n'interprète les blocs <!-- ... -->.
  - Fichiers/dossiers « _ » ignorés : tout élément commençant par _ (ex.
  _old_20260706/) n'est ni lu ni interprété.
  - .md en lecture seule : je ne modifie jamais un fichier .md.
  - Scripts = notebooks : tout script demandé est un .ipynb, jamais un .py.
  - Un seul .ipynb par prompt : je ne modifie qu'un notebook par demande (sauf en
  cas de création) ; au-delà, je t'alerte.
  - Doc de dossier : je me réfère au .md du dossier dans lequel je travaille. S'il
  est absent ou vide, je te le signale et je demande quoi faire.
  - Racine protégée : je ne crée ni dossier ni fichier à la racine du projet.

  Architecture du projet — les 3 volets

  Le projet est un pipeline en 3 étapes, chacune consommant la sortie de la
  précédente. Chaque volet possède son propre fichier de documentation .md.

  Entrées / Sorties

  ┌─────┬──────────────┬──────────────────────┬───────────────┬───────────────┐
  │  #  │    Volet     │        Entrée        │    Sortie     │  Fichier de   │
  │     │              │                      │               │     réf.      │
  ├─────┼──────────────┼──────────────────────┼───────────────┼───────────────┤
  │ 1   │ nettoyage    │ 3 sources brutes     │ 1 fichier     │ net.md        │
  │     │              │                      │ fusionné      │               │
  ├─────┼──────────────┼──────────────────────┼───────────────┼───────────────┤
  │ 2   │ analyse      │ le fichier fusionné  │ graphiques    │ analyse.md    │
  │     │              │ (sortie 1)           │ exportés      │               │
  ├─────┼──────────────┼──────────────────────┼───────────────┼───────────────┤
  │ 3   │ presentation │ les graphiques       │ site          │ streamlit.md  │
  │     │              │ exportés (sortie 2)  │ Streamlit     │               │
  └─────┴──────────────┴──────────────────────┴───────────────┴───────────────┘

  Enchaînement du pipeline

  3 sources brutes
        │  (volet 1 : nettoyage — réf. net.md)
        ▼
  1 fichier fusionné
        │  (volet 2 : analyse — réf. analyse.md)
        ▼
  graphiques exportés
        │  (volet 3 : presentation — réf. streamlit.md)
        ▼
  site Streamlit

  ---
  Chaque volet est indépendant : la sortie de l'un est l'entrée de l'autre, ce qui
  permet de rejouer une étape sans relancer tout le pipeline (et un
  FileNotFoundError doit se déclencher si l'entrée attendue est absente).