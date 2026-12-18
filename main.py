import sqlite3

import pandas as pd

import graphique
from importer import importer

BASE = "etablissements.db"


def main():
    con = sqlite3.connect(BASE)
    con.execute("PRAGMA foreign_keys = ON")
    with open("schema.sql", encoding="utf-8") as f:
        con.executescript(f.read())
    importer(con)
    with open("vues.sql", encoding="utf-8") as f:
        con.executescript(f.read())
    nb = con.execute(
        "SELECT COUNT(*) FROM sqlite_master WHERE type = 'view'"
    ).fetchone()[0]
    print("vues", nb)

    # Indicateur : seuil IPS
    seuil_ips = calculer_seuil(con)
    print("SEUIL IPS MAX REP +5% :", seuil_ips)

    # Indicateur : seuil IPS selon borne haute
    haute = round(afficher_seuil_borne_haute(con), 2)
    print("SEUIL SELON BORNE HAUTE :", round(haute, 2))

    # Indicateur : collèges hors éducation prioritaire sous le seuil de l'entretien

    liste_seuils = {
        "Seuil IPS max REP/ +5%": seuil_ips,
        "Seuil IPS borne haute": haute,
    }

    for methode, seuil in liste_seuils.items():
        colleges_sous_seuil = liste_colleges_sous_seuil(seuil, con)

        df = pd.DataFrame(
            colleges_sous_seuil,
            columns=["Collèges sous le seuil d'IPS", "Commune", "IPS"],
        )
        print("\n", methode, seuil, "\n")
        print("\n", df.to_markdown(index=False), "\n")

    # IPS moyen des collèges publics selon l'éducation prioritaire
    afficher_indicateurs(con)

    # Indicateur : part des collèges publics hors éducation prioritaire sous l'IPS national
    afficher_part(con)
    # borne haute des valeurs extreme
    # ips max = 3
    # ecart type

    graphique.generer_moustache_par_zone(liste_seuils, con)
    graphique.generer_histogramme_ips(liste_seuils, con=con)
    con.close()


def calculer_seuil(con):
    """Renvoie l'indicateur seuil IPS."""
    requete = open("requetes/indicateur_seuil.sql", encoding="utf-8").read()
    seuil = con.execute(requete).fetchone()[0]

    return seuil


def liste_colleges_sous_seuil(seuil_ips, con):
    """Renvoie la liste des collèges sous le seuil IPS par IPS décroissant."""
    requete = open("requetes/liste_colleges.sql", encoding="utf-8").read()
    liste_colleges = con.execute(requete, {"seuil": seuil_ips}).fetchall()

    return liste_colleges


def afficher_part(con):
    """Renvoie la part en pourcentage des collèges publics hors REP/REP+ sous l'IPS national."""
    resultat = con.execute("SELECT part FROM part_colleges").fetchone()[0]

    print(
        "\nPart des collèges publics hors éducation prioritaire sous l'IPS national :",
        resultat,
        "%",
    )


def afficher_indicateurs(con):
    """Affiche les indicateurs de l'IPS pour les collèges publics par zone d'éducation"""
    indicateurs = con.execute("SELECT * FROM indicateurs_ips").fetchall()
    en_tetes = [
        "Appartenance EP",
        "Nb collèges",
        "IPS moyen",
        "IPS max",
        "IPS min",
    ]
    df = pd.DataFrame(indicateurs, columns=en_tetes)

    print("\nINDICATEURS IPS DES COLLEGES DE LA RÉGION RHONE\n")
    print(df.to_markdown(index=False))


def afficher_seuil_borne_haute(con):
    """Affiche le seuil choisi en fonction de la borne haute"""
    df = pd.read_sql_query("SELECT * FROM seuil_borne_haute", con)

    # Calcul de la borne haute
    q1 = df["ips"].quantile(0.25)
    q3 = df["ips"].quantile(0.75)
    ecart_iq = q3 - q1
    haute = float(q3 + 1.5 * ecart_iq)

    return haute


if __name__ == "__main__":
    main()
