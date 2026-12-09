
def calculer_ema(prix, periode):
    if len(prix) < periode:
        return []

    multiplicateur = 2 / (periode + 1)
    ema = sum(prix[:periode]) / periode

    resultat = [None] * (periode - 1)
    resultat.append(ema)

    for valeur in prix[periode:]:
        ema = (
            valeur * multiplicateur
            + ema * (1 - multiplicateur)
        )
        resultat.append(ema)

    return resultat


def calculer_rsi(prix, periode=14):
    if len(prix) < periode + 1:
        return None

    variations = [
        prix[i] - prix[i - 1]
        for i in range(1, len(prix))
    ]

    recentes = variations[-periode:]

    gains = [max(v, 0) for v in recentes]
    pertes = [abs(min(v, 0)) for v in recentes]

    gain_moyen = sum(gains) / periode
    perte_moyenne = sum(pertes) / periode

    if perte_moyenne == 0:
        return 100 if gain_moyen > 0 else 50

    rs = gain_moyen / perte_moyenne

    return 100 - (100 / (1 + rs))


def calculer_macd(prix):
    if len(prix) < 35:
        return None

    ema12 = calculer_ema(prix, 12)
    ema26 = calculer_ema(prix, 26)

    macd = [
        a - b
        for a, b in zip(ema12, ema26)
        if a is not None and b is not None
    ]

    signal = calculer_ema(macd, 9)

    if not signal or signal[-1] is None:
        return None

    return macd[-1], signal[-1]


def analyser_marche(prix):
    if len(prix) < 35:
        return {
            "direction": "ATTENTE",
            "rsi": None,
            "macd": None,
            "signal": None
        }

    rsi = calculer_rsi(prix)
    resultat_macd = calculer_macd(prix)

    if rsi is None or resultat_macd is None:
        return {
            "direction": "ATTENTE",
            "rsi": None,
            "macd": None,
            "signal": None
        }

    macd, signal = resultat_macd

    if rsi > 55 and macd > signal:
        direction = "HAUSSE"
    elif rsi < 45 and macd < signal:
        direction = "BAISSE"
    else:
        direction = "ATTENTE"

    return {
        "direction": direction,
        "rsi": round(rsi, 2),
        "macd": round(macd, 5),
        "signal": round(signal, 5)
    }


if __name__ == "__main__":

    prix_test = [
        100 + i * 0.15 for i in range(40)
    ]

    resultat = analyser_marche(prix_test)

    print("DIGIGAIN - TEST ANALYSEUR")
    print("RSI :", resultat["rsi"])
    print("MACD :", resultat["macd"])
    print("Signal :", resultat["signal"])
    print("Direction :", resultat["direction"])
    print("MODE : PRIX FICTIFS")
