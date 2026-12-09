

from http.server import HTTPServer, BaseHTTPRequestHandler
from datetime import datetime
import json

from moteur_complet import analyser_complet


HTML = """
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>DIGIGAIN OTC SIGNALS</title>

<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    background: #080b12;
    color: #f5f5f5;
    font-family: Arial, sans-serif;
}

header {
    padding: 25px 15px;
    text-align: center;
    background: #111827;
    border-bottom: 2px solid #c99b35;
}

.logo {
    color: #e5b94e;
    font-size: 25px;
    font-weight: bold;
}

.subtitle {
    color: #a9a9a9;
    font-size: 12px;
    margin-top: 8px;
}

main {
    max-width: 900px;
    margin: auto;
    padding: 18px;
}

.status {
    text-align: center;
    color: #e5b94e;
    background: #19170f;
    padding: 12px;
    border-radius: 10px;
    margin-bottom: 18px;
    font-size: 13px;
}

.grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 12px;
}

.card {
    background: #151b27;
    border: 1px solid #30394a;
    border-radius: 13px;
    padding: 18px;
    min-height: 105px;
}

.card h3 {
    color: #aeb7c6;
    font-size: 12px;
    margin: 0 0 14px;
}

.value {
    color: #e5b94e;
    font-size: 21px;
    font-weight: bold;
    overflow-wrap: anywhere;
}

.signal {
    margin-top: 18px;
    padding: 25px 12px;
    background: #151b27;
    border: 1px solid #c99b35;
    border-radius: 13px;
    text-align: center;
}

.signal h2 {
    color: #e5b94e;
    font-size: 13px;
}

#direction {
    font-size: 29px;
    font-weight: bold;
    margin: 15px 0;
}

button {
    width: 100%;
    padding: 16px;
    margin-top: 18px;
    background: #c99b35;
    color: #111;
    font-size: 15px;
    font-weight: bold;
    border: 0;
    border-radius: 10px;
}

.footer {
    text-align: center;
    color: #9299a5;
    font-size: 11px;
    margin: 25px 0;
    line-height: 1.7;
}

@media(max-width: 350px) {
    .grid { grid-template-columns: 1fr; }
}
</style>
</head>

<body>
<header>
    <div class="logo">DIGIGAIN OTC SIGNALS</div>
    <div class="subtitle">TABLEAU DE BORD • VERSION TEST</div>
</header>

<main>
    <div class="status">
        MODE SIMULATION — PRIX FICTIFS
    </div>

    <div class="grid">
        <div class="card">
            <h3>ACTIF DE TEST</h3>
            <div class="value">BTC/USD OTC</div>
        </div>

        <div class="card">
            <h3>TENDANCE</h3>
            <div class="value" id="tendance">--</div>
        </div>

        <div class="card">
            <h3>INDICATEUR RSI</h3>
            <div class="value" id="rsi">--</div>
        </div>

        <div class="card">
            <h3>INDICATEUR MACD</h3>
            <div class="value" id="macd">--</div>
        </div>
    </div>

    <div class="signal">
        <h2>DIRECTION ANALYSÉE</h2>
        <div id="direction">ATTENTE</div>
        <div id="confirmation">Confirmation : --</div>
    </div>

    <button onclick="actualiser()">
        ACTUALISER L'ANALYSE
    </button>

    <div class="footer">
        Dernière actualisation : <span id="heure">--</span><br>
        DIGIGAIN OTC SIGNALS<br>
        Les résultats sont simulés et ne constituent pas des conseils financiers.
    </div>
</main>

<script>
async function actualiser() {
    const direction = document.getElementById("direction");

    try {
        const response = await fetch("/api");
        if (!response.ok) throw new Error("Erreur serveur");

        const data = await response.json();

        direction.textContent = data.direction;
        direction.style.color =
            data.direction === "HAUSSE" ? "#32d583" :
            data.direction === "BAISSE" ? "#ff6262" : "#e5b94e";

        document.getElementById("tendance").textContent =
            data.tendance;

        document.getElementById("rsi").textContent =
            data.rsi ?? "--";

        document.getElementById("macd").textContent =
            data.macd ?? "--";

        document.getElementById("confirmation").textContent =
            "Confirmation : " + data.confirmation;

        document.getElementById("heure").textContent =
            data.heure;

    } catch (error) {
        direction.textContent = "ERREUR";
        document.getElementById("confirmation").textContent =
            "Vérifie que Pydroid est toujours lancé.";
    }
}

actualiser();
</script>
</body>
</html>
"""


class DigiGainHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/api":
            prix_test = [
                100 + i * 0.15 for i in range(40)
            ]

            resultat = analyser_complet(prix_test)

            resultat["heure"] = datetime.now().strftime(
                "%H:%M:%S"
            )

            resultat["mode"] = "SIMULATION"

            contenu = json.dumps(resultat).encode("utf-8")

            self.send_response(200)
            self.send_header(
                "Content-Type", "application/json; charset=utf-8"
            )
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(contenu)

        elif self.path == "/" or self.path == "/index.html":
            contenu = HTML.encode("utf-8")

            self.send_response(200)
            self.send_header(
                "Content-Type", "text/html; charset=utf-8"
            )
            self.end_headers()
            self.wfile.write(contenu)

        else:
            self.send_error(404)

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":

    import os

port = int(os.environ.get("PORT", 8080))

serveur = HTTPServer(
    ("0.0.0.0", port),
    DigiGainHandler
)
    )

    print("--------------------------------")
    print("DIGIGAIN OTC SIGNALS")
    print("TABLEAU DE BORD DEMARRE")
    print("--------------------------------")
    print("Ouvre Chrome sur :")
    print("http://127.0.0.1:8080")
    print("--------------------------------")

    try:
        serveur.serve_forever()
    except KeyboardInterrupt:
        print("Serveur arrêté.")
    finally:
        serveur.server_close()
web_dashboard.pyweb_dashboard.py
