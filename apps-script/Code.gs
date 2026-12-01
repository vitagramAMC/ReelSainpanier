/**
 * SainPanier – enregistrement des inscrits au guide dans ce Google Sheet.
 *
 * Installation (5 minutes, une seule fois) :
 * 1. Crée un Google Sheet vide nommé « SainPanier – Inscrits guide ».
 * 2. Menu Extensions > Apps Script. Efface le code présent et colle tout ce fichier. Enregistre.
 * 3. Bouton « Déployer » > « Nouveau déploiement » > type « Application Web ».
 *      - Exécuter en tant que : Moi
 *      - Qui a accès : Tout le monde
 *    Clique « Déployer », autorise l'accès avec ton compte Google.
 * 4. Copie l'« URL de l'application Web » (elle finit par /exec) et envoie-la à Claude.
 */

const SHEET_NAME = "Inscrits";
const HEADERS = ["Date", "Prénom", "E-mail", "Accepte les e-mails", "Source", "Page",
  "Besoin principal", "Budget / mois", "Boutique SainPanier", "Produit à décrypter"];

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const p = (e && e.parameter) || {};
    const email = clean_(p.email, 120).toLowerCase();
    if (p.action === "sondage") return saveSurvey_(p, email);
    const prenom = clean_(p.prenom, 60);
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email) || !prenom) {
      return json_({ ok: false, error: "invalid" });
    }
    const sheet = sheet_();
    // Pas de doublon : si l'e-mail existe déjà, on met juste à jour la ligne.
    const last = sheet.getLastRow();
    if (last > 1) {
      const emails = sheet.getRange(2, 3, last - 1, 1).getValues().map(function (r) { return String(r[0]).toLowerCase(); });
      const i = emails.indexOf(email);
      if (i !== -1) {
        const row = i + 2;
        sheet.getRange(row, 1).setValue(new Date());
        if (p.newsletter === "oui") sheet.getRange(row, 4).setValue("oui");
        return json_({ ok: true, duplicate: true });
      }
    }
    sheet.appendRow([
      new Date(),
      prenom,
      email,
      p.newsletter === "oui" ? "oui" : "non",
      clean_(p.source, 40),
      clean_(p.page, 300)
    ]);
    return json_({ ok: true });
  } finally {
    lock.releaseLock();
  }
}

// Réponses au sondage : complète la ligne de l'inscrit (retrouvée par son e-mail).
function saveSurvey_(p, email) {
  const sheet = sheet_();
  const last = sheet.getLastRow();
  if (!email || last < 2) return json_({ ok: false, error: "unknown" });
  const emails = sheet.getRange(2, 3, last - 1, 1).getValues().map(function (r) { return String(r[0]).toLowerCase(); });
  const i = emails.lastIndexOf(email);
  if (i === -1) return json_({ ok: false, error: "unknown" });
  sheet.getRange(i + 2, 7, 1, 4).setValues([[
    clean_(p.besoin, 80), clean_(p.budget, 30), clean_(p.boutique, 30), clean_(p.produit, 200)
  ]]);
  return json_({ ok: true });
}

function doGet() {
  return json_({ ok: true, service: "SainPanier inscrits" });
}

function sheet_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(SHEET_NAME);
  if (!sh) {
    sh = ss.insertSheet(SHEET_NAME);
    sh.appendRow(HEADERS);
    sh.setFrozenRows(1);
    sh.getRange(1, 1, 1, HEADERS.length).setFontWeight("bold");
  }
  return sh;
}

// Empêche l'injection de formules dans le tableur (=, +, -, @ en début de texte).
function clean_(v, max) {
  let s = String(v || "").trim().slice(0, max);
  if (/^[=+\-@]/.test(s)) s = "'" + s;
  return s;
}

function json_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
