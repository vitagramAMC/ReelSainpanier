/**
 * SainPanier – inscrits au guide + réponses au sondage, dans ce Google Sheet.
 * Onglet « Inscrits » : prénom et e-mail. Onglet « Sondage » : réponses aux 4 questions.
 *
 * Installation : Extensions > Apps Script, coller ce fichier, enregistrer,
 * puis Déployer > Nouveau déploiement > Application Web
 * (Exécuter en tant que : Moi ; Qui a accès : Tout le monde).
 */

const TAB_INSCRITS = "Inscrits";
const HEAD_INSCRITS = ["Date", "Prénom", "E-mail", "Accepte les e-mails", "Source"];
const TAB_SONDAGE = "Sondage";
const HEAD_SONDAGE = ["Date", "Prénom", "E-mail", "Besoin principal", "Budget / mois", "Boutique SainPanier", "Produit à décrypter"];

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const p = (e && e.parameter) || {};
    const email = clean_(p.email, 120).toLowerCase();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) return json_({ ok: false, error: "invalid" });

    if (p.action === "sondage") {
      const ins = tab_(TAB_INSCRITS, HEAD_INSCRITS);
      const row = findRow_(ins, email);
      const prenom = row ? ins.getRange(row, 2).getValue() : "";
      tab_(TAB_SONDAGE, HEAD_SONDAGE).appendRow([
        new Date(), prenom, email,
        clean_(p.besoin, 80), clean_(p.budget, 30), clean_(p.boutique, 30), clean_(p.produit, 200)
      ]);
      return json_({ ok: true });
    }

    const prenom = clean_(p.prenom, 60);
    if (!prenom) return json_({ ok: false, error: "invalid" });
    const ins = tab_(TAB_INSCRITS, HEAD_INSCRITS);
    const row = findRow_(ins, email);
    if (row) {
      ins.getRange(row, 1).setValue(new Date());
      if (p.newsletter === "oui") ins.getRange(row, 4).setValue("oui");
      return json_({ ok: true, duplicate: true });
    }
    ins.appendRow([new Date(), prenom, email, p.newsletter === "oui" ? "oui" : "non", clean_(p.source, 40)]);
    return json_({ ok: true });
  } finally {
    lock.releaseLock();
  }
}

function doGet() {
  return json_({ ok: true, service: "SainPanier inscrits" });
}

// Lance cette fonction une fois (bouton Exécuter) pour créer les deux onglets.
function installer() {
  tab_(TAB_INSCRITS, HEAD_INSCRITS);
  tab_(TAB_SONDAGE, HEAD_SONDAGE);
}

function tab_(name, headers) {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(name);
  if (!sh) {
    sh = ss.insertSheet(name);
    sh.appendRow(headers);
    sh.setFrozenRows(1);
    sh.getRange(1, 1, 1, headers.length).setFontWeight("bold").setBackground("#76C713");
  }
  return sh;
}

function findRow_(sh, email) {
  const last = sh.getLastRow();
  if (last < 2) return 0;
  const emails = sh.getRange(2, 3, last - 1, 1).getValues().map(function (r) { return String(r[0]).toLowerCase(); });
  const i = emails.lastIndexOf(email);
  return i === -1 ? 0 : i + 2;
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
