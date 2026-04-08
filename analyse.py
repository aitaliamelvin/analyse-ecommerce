import pandas as pd
import matplotlib.pyplot as plt 

import os
dossier = os.path.dirname(__file__)
fichier = os.path.join(dossier, "data.csv")

# Charger les données
df = pd.read_csv(fichier)

# Vérifier les infos 
print(df.info())

# Vérifier les valeurs manquantes
print("\nValeurs manquantes :")
print(df.isnull().sum())

# Supprimer les lignes avec valeurs manquantes
df = df.dropna()

# Vérifier les doublons
print("\nDoublons :", df.duplicated().sum())
df = df.drop_duplicates()

# Conversion date 
df["Date"] = pd.to_datetime(df["Date"])

# Chiffre d'affaires
df["CA"] = df["Prix"] * df["Quantite"]

print(df.head())

# Chiffre d'affaires total 
print("\nCA Total :", df["CA"].sum())

# CA par catégorie
ca_categorie = df.groupby("Categorie")["CA"].sum()
print("\nCA par catégorie :", ca_categorie)

# CA par client 
ca_client = df.groupby("Client")["CA"].sum()
print("\nCA par client :", ca_client)

# Produit le plus vendu
top_produit = df.groupby("Produit")["Quantite"].sum().idxmax()
print("\nTop produit :", top_produit)

# Graph CA par categorie 
ca_categorie.plot(kind="bar")

plt.title("Chiffre d'affaires par catégorie")
plt.xlabel("Catégorie")
plt.ylabel("CA")
plt.grid()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("graph_ca_categorie.png")
plt.show()

# Catégorie la plus rentable 
print("\nCatégorie la plus rentable :", ca_categorie.idxmax())

# Meilleur client 
meilleur_client = df.groupby("Client")["CA"].sum().idxmax()
print("\nMeilleur client :", meilleur_client)

# Analyse temporelle 
df["Mois"] = df["Date"].dt.to_period("M")

ca_mois = df.groupby("Mois")["CA"].sum()
print("\nCA par mois :", ca_mois)

# Graph CA par mois 
ca_mois.plot(kind="line", marker = "o")

plt.title("Évolution du chiffre d'affaires par mois")
plt.xlabel("Mois")
plt.ylabel("CA")
plt.xticks(rotation=45)
plt.grid()
plt.tight_layout()
plt.savefig("graph_ca_mois.png")
plt.show()

