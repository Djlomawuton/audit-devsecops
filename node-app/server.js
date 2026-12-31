const express = require("express");

const app = express();
app.disable("x-powered-by");

// Pas de secret dans le code : la configuration vient de l'environnement
const PORT = Number(process.env.PORT) || 3000;

app.get("/", (req, res) => {
  const name = String(req.query.name || "monde").slice(0, 50);
  // Reponse en texte brut : aucune interpretation HTML
  res.type("text/plain").send(`Bonjour ${name}`);
});

app.get("/health", (req, res) => res.json({ status: "ok" }));

app.listen(PORT, "127.0.0.1");
