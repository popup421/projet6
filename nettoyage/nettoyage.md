## nettoyage.md

Je veux Centraliser les scripts de nettoyage.

nettoyage.ipynb Qui fonctionne pour mes 3 fichiers source.


Il va faire des actions standard Comme supprimer  Nan

Et ensuite il va se référer à chaque fichier pour trouver les règles 
exemple: regles_web.py

En fin de boucle je veux un fichier web_nettoye.csv, Avec tous les enregistrements conservés et tous les enregistrements Corrigé 
un fichier web_suppr.csv Avec tous les enregistrements supprimés 
un fichier web_corr Avec ta structure suivante:
		La ligne originale Renommer cleprimlaire + "_orig"
		Et la ligne modifiée Qui garde sa clé primaire originale 
		Si la ligne est modifiée plusieurs fois On garde toujours le même original Et on écrase la ligne modifiée
		Une colonne contenant le numéro de la règle qui a modifié la ligne doit être ajoutée

Fusion:
realiser mla fusion et fire les fiochier fusion_corr et fusion_suppr
et fusion avec featuring

#  feature; CA, 
colonnes_affichees = [
        "product_id",
        "post_title",
        "product_type",
        "price",
        "total_sales",
        "stock_quantity",
        "purchase_price"
]

fusion = fusion[colonnes_affichees]
fusion["CA"] = fusion["total_sales"] * fusion["price"]
