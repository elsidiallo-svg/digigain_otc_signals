
def detecter_tendance(prix):
    """
    Détecte une tendance à partir d'une série de prix.
    Les prix doivent être classés du plus ancien au plus récent.
    """

    if len(prix) < 20:
        return "DONNEES INSUFFISANTES"

    prix_court = sum(prix[-5:]) / 5
    prix_long = sum(prix[-20:]) / 20

    variation = prix[-1] - prix[-5]

    if prix_court > prix_long and variation > 0:
        return "HAUSSE"

    elif prix_court < prix_long and variation < 0:
        return "BAISSE"

    else:
        return "LATERALE"


if __name__ == "__main__":

    prix_test = [
        100, 101, 102, 101, 103,
        104, 105, 106, 105, 107,
        108, 109, 110, 111, 112,
        113, 114, 115, 116, 117
    ]

    resultat = detecter_tendance(prix_test)

    print("DIGIGAIN OTC SIGNALS")
    print("--------------------")
    print("MODE : TEST")
    print("TENDANCE :", resultat)
