import sqlite3

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def generer_moustache_par_zone(liste_seuils):
    con = sqlite3.connect("etablissements.db")
    with open("requetes/colleges_avec_ips_par_cat.sql", "r", encoding="utf-8") as f:
        requete = f.read()

    resultat = pd.read_sql(
        requete,
        con,
    )

    con.close()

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

    ax.set_title("Distribution de l'IPS des collèges selon l'éducation prioritaire")
    ax.set_xlabel("Zone d'éducation")
    ax.set_ylabel("Indice de Position Sociale (IPS)")
    ax.grid(axis="y", linestyle="--", alpha=0.6)

    couleurs = ["orange", "purple", "red", "blue", "green"]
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


def generer_histogramme_par_zone():
    con = sqlite3.connect("etablissements.db")
    with open("requetes/colleges_avec_ips_par_cat.sql", "r", encoding="utf-8") as f:
        requete = f.read()

    resultat = pd.read_sql(
        requete,
        con,
    )

    con.close()


if __name__ == "__main__":
    generer_moustache_par_zone()
