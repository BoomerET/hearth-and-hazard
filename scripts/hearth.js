// Hearth and Hazard: relabel the roll table draw button on this module's tables only.
const MODULE_ID = "hearth-and-hazard";
const LABEL = "Roll for an Inn";

function isOurTable(table) {
  if (!table) return false;
  if (table.getFlag?.(MODULE_ID, "innTable")) return true;
  const uuid = table.uuid ?? "";
  const source = table._stats?.compendiumSource ?? "";
  return uuid.startsWith(`Compendium.${MODULE_ID}.`) || source.startsWith(`Compendium.${MODULE_ID}.`);
}

function relabel(app, html) {
  const table = app.document ?? app.object;
  if (!isOurTable(table)) return;
  const root = html instanceof HTMLElement ? html : (html?.[0] ?? app.element);
  if (!root?.querySelectorAll) return;
  for (const button of root.querySelectorAll("button")) {
    const isDraw = button.dataset.action === "drawResult" || /draw result/i.test(button.textContent);
    if (!isDraw) continue;
    // Keep the dice icon; replace only the text.
    const textNodes = [...button.childNodes].filter((n) => n.nodeType === Node.TEXT_NODE && n.nodeValue.trim());
    if (textNodes.length) {
      textNodes[0].nodeValue = ` ${LABEL}`;
      textNodes.slice(1).forEach((n) => n.remove());
    } else {
      const span = button.querySelector("span");
      if (span) span.textContent = LABEL;
      else button.append(` ${LABEL}`);
    }
  }
}

// v13 and later (ApplicationV2 sheet) and older sheets.
Hooks.on("renderRollTableSheet", relabel);
Hooks.on("renderRollTableConfig", relabel);
