import pandas as pd

FICHIERS = {
    "ips_colleges": "data/ips-colleges-rhone.csv",
    "ips_lycees": "data/ips-lycees-rhone.csv",
}


def remplir(tableau, nom, con):
    # Garder les colonnes écrites dans schema.sql
    colonnes = [ligne[1] for ligne in con.execute(f"PRAGMA table_info({nom})")]
    nb = tableau[colonnes].to_sql(nom, con, index=False, if_exists="append")
    print(nom, nb)


def importer(con):
    # Les codes restent du texte
    annuaire = pd.read_csv(
        "data/annuaire-rhone.csv", dtype={"code_postal": str, "code_commune": str}
    )
    annuaire = annuaire.rename(columns={"identifiant_de_l_etablissement": "uai"})
    # Une ligne par UAI : on garde la première ligne de chaque établissement
    etablissements = annuaire.drop_duplicates("uai")

    etablissements = nettoyer_etablissements(etablissements)

    remplir(etablissements, "etablissements", con)

    for nom, fichier in FICHIERS.items():
        table = pd.read_csv(fichier, dtype={"code_insee_de_la_commune": str})
        remplir(table, nom, con)

    liste_code_prioritaires = ["REP", "REP+"]
    etablissements_rep = etablissements[
        etablissements["appartenance_education_prioritaire"].isin(
            liste_code_prioritaires
        )
    ]
    etablissements_rep = etablissements_rep.rename(
        columns={"appartenance_education_prioritaire": "label"}
    )
    remplir(etablissements_rep[["uai", "label"]], "etablissements_prioritaires", con)


def nettoyer_etablissements(etablissements):
    # Remplacer les vides par "hors education prioritaire"
    etablissements["appartenance_education_prioritaire"] = etablissements[
        "appartenance_education_prioritaire"
    ].fillna("hors éducation prioritaire")
    etablissements["statut_public_prive"] = etablissements[
        "statut_public_prive"
    ].fillna("non renseigné")
    etablissements["statut_public_prive"] = etablissements[
        "statut_public_prive"
    ].str.lower()
    etablissements["type_etablissement"] = etablissements["type_etablissement"].fillna(
        "non renseigné"
    )
    etablissements["type_etablissement"] = etablissements[
        "type_etablissement"
    ].str.replace("Ecole", "École")
    etablissements["nom_commune"] = etablissements["nom_commune"].str.replace(
        "Ecully", "Écully"
    )

    etablissements["nom_commune"] = (
        etablissements["nom_commune"].str.replace(r"\s+", " ", regex=True).str.strip()
    )

    etablissements["statut"] = etablissements["statut_public_prive"]

    # print(etablissements["appartenance_education_prioritaire"].value_counts())
    # print(etablissements["statut_public_prive"].value_counts())
    # print(etablissements["type_etablissement"].value_counts())
    # print(etablissements["nom_commune"].value_counts())
    # print(
    #     etablissements["nom_commune"]
    #     .str.contains(r"\s{2,}", regex=True, na=False)
    #     .sum()
    # )

    return etablissements
