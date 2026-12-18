import sqlite3

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def generer_moustache_par_zone(liste_seuils, con):

    with open("requetes/colleges_avec_ips_par_cat.sql", "r", encoding="utf-8") as f:
        requete = f.read()

    resultat = pd.read_sql(
        requete,
        con,
    )

    # 1. Séparer les données d'IPS en 3 listes distinctes
    categories = ["REP+", "REP", "hors éducation prioritaire"]  # , "Tout"]
    couleurs = ["#e74c3c", "#f39c12", "#3498db"]  # , "#9334db"]

    donnees = [
        resultat[resultat["appartenance_education_prioritaire"] == cat]["ips"]
        for cat in categories
    ]
    # donnees.append(resultat["ips"])

    # 2. Tracer le graphique (boîte à moustaches + points individuels)
    fig, ax = plt.subplots(figsize=(9, 6))

    # Boîte à moustaches
    ax.boxplot(
        donnees,
        tick_labels=categories,
        widths=0.35,
        showfliers=False,  # Évite les points en double avec scatter
        medianprops=dict(color="black", linewidth=2),
        zorder=2,
    )

    # Un point par établissement avec un léger décalage horizontal (jitter)
    rng = np.random.default_rng(seed=42)

    for idx, (valeurs, couleur) in enumerate(zip(donnees, couleurs), start=1):
        x_jitter = rng.normal(loc=idx, scale=0.04, size=len(valeurs))
        ax.scatter(
            x_jitter,
            valeurs,
            color=couleur,
            alpha=0.45,
            s=18,
            edgecolors="none",
            zorder=3,
        )

    ax.set_title(
        "Distribution de l'IPS des collèges publics selon l'éducation prioritaire"
    )
    ax.set_xlabel("Zone d'éducation")
    ax.set_ylabel("Indice de Position Sociale (IPS)")
    ax.grid(axis="y", linestyle="--", alpha=0.6)

    couleurs = ["#8e44ad", "#27ae60", "#2c3e50", "#c0392b"]
    if len(liste_seuils) > 0:
        for i, (libelle, valeur) in enumerate(liste_seuils.items()):
            ax.axhline(
                valeur,
                color=couleurs[i % len(couleurs)],
                linestyle="--",
                linewidth=1.5,
                label=f"Seuil ({libelle})",
            )
            ax.legend()

    # 3. Sauvegarder AVANT d'afficher
    plt.tight_layout()
    plt.savefig("figures/graphique_moustache.png", dpi=150)
    plt.show()


def generer_histogramme_ips(liste_seuils, con):
    with open("requetes/colleges_avec_ips_par_cat.sql", "r", encoding="utf-8") as f:
        requete = f.read()

    resultat = pd.read_sql(
        requete,
        con,
    )

    # 1. Créer les 2 catégories
    resultat["groupe"] = np.where(
        resultat["appartenance_education_prioritaire"].isin(["REP", "REP+"]),
        "REP / REP+",
        "Hors réseau prioritaire",
    )

    # 2. Découper l'IPS de 5 en 5 avec fusion des extrêmes (< 80 et > 130)
    bornes = [0, 80, 85, 90, 95, 100, 105, 110, 115, 120, 125, 130, 200]
    etiquettes = [
        "< 80",
        "80-85",
        "85-90",
        "90-95",
        "95-100",
        "100-105",
        "105-110",
        "110-115",
        "115-120",
        "120-125",
        "125-130",
        "> 130",
    ]
    resultat["tranche_ips"] = pd.cut(
        resultat["ips"], bins=bornes, labels=etiquettes, right=False
    )

    # 3. Compter le nombre de collèges par tranche et par groupe
    comptage = (
        resultat.groupby(["tranche_ips", "groupe"], observed=False)
        .size()
        .unstack(fill_value=0)
    )
    rep_vals = comptage["REP / REP+"].values
    hors_rep_vals = comptage["Hors réseau prioritaire"].values

    # 4. Tracer le graphique côte à côte
    x = np.arange(len(etiquettes))
    largeur = 0.42

    fig, ax = plt.subplots(figsize=(13, 6))

    barres_rep = ax.bar(
        x - largeur / 2,
        rep_vals,
        width=largeur,
        color="#f39c12",
        edgecolor="black",
        linewidth=0.7,
        label="REP / REP+",
    )
    barres_hors = ax.bar(
        x + largeur / 2,
        hors_rep_vals,
        width=largeur,
        color="#5dade2",
        edgecolor="black",
        linewidth=0.7,
        label="Hors réseau prioritaire",
    )

    # 5. Afficher le nombre uniquement si > 0
    for barres in [barres_rep, barres_hors]:
        for barre in barres:
            hauteur = int(barre.get_height())
            if hauteur > 0:
                ax.text(
                    barre.get_x() + barre.get_width() / 2,
                    hauteur + 0.3,
                    str(hauteur),
                    ha="center",
                    va="bottom",
                    fontsize=8.5,
                    fontweight="bold",
                    color="black",
                )

    # 6. Ajouter la ligne verticale en pointillés pour le seuil
    # La tranche "90-95" est à l'index 3, et "95-100" à l'index 4 : le seuil 95.5 se place à 3.6
    couleurs_seuils = ["#8e44ad", "#27ae60", "#2c3e50", "#c0392b"]
    if liste_seuils and len(liste_seuils) > 0:
        for i, (libelle, valeur) in enumerate(liste_seuils.items()):
            # Calcul automatique de la position exacte sur l'axe des tranches
            pos_x = (
                3.6
                if round(valeur) == 95 or round(valeur) == 96
                else (valeur - 77.5) / 5
            )
            ax.axvline(
                x=pos_x,
                color=couleurs_seuils[i % len(couleurs_seuils)],
                linestyle="--",
                linewidth=2,
                label=f"Seuil ({libelle} : {valeur:.1f})",
                zorder=4,
            )
    else:
        # Ligne par défaut à 95.5 si liste_seuils n'est pas fourni
        ax.axvline(
            x=3.6,
            color="#8e44ad",
            linestyle="--",
            linewidth=2,
            label="Seuil retenu (95.5)",
            zorder=4,
        )

    # 6. Mise en forme épurée
    ax.set_title(
        "Nombre de collèges publics par tranche d'IPS",
        fontsize=13,
        fontweight="bold",
        pad=15,
    )
    ax.set_xlabel("Indice de Position Sociale (IPS)", fontsize=11, labelpad=10)
    ax.set_ylabel("Nombre de collèges", fontsize=11)
    ax.set_xticks(x)
    ax.set_xticklabels(
        etiquettes, fontsize=9.5, rotation=25
    )  # Légère inclinaison pour éviter tout chevauchement
    ax.set_ylim(0, max(rep_vals.max(), hors_rep_vals.max()) * 1.18)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend(frameon=False, fontsize=10, loc="upper right")

    plt.tight_layout()
    plt.savefig("figures/histogramme_tranches_5.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    con = sqlite3.connect("etablissements.db")
    generer_moustache_par_zone([], con=con)
    generer_histogramme_ips([], con=con)
    con.close()
