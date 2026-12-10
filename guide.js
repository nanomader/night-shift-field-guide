"use strict";

function revealLinkedSection() {
  const target = document.getElementById(window.location.hash.slice(1));
  if (!target) return;
  if (target.matches(".moved-exercise a")) {
    window.location.replace(target.href);
    return;
  }

  let opened = false;
  for (let section = target.closest("details"); section; section = section.parentElement.closest("details")) {
    if (!section.open) {
      section.open = true;
      opened = true;
    }
  }
  if (opened) target.scrollIntoView();
}

revealLinkedSection();
window.addEventListener("hashchange", revealLinkedSection);

const copyStatus = document.querySelector("#copy-status");
document.querySelectorAll("button[data-copy]").forEach(button => {
  const prompt = document.getElementById(button.dataset.copy);
  const originalLabel = button.textContent;
  let resetLabel;
  button.hidden = false;
  button.addEventListener("click", async () => {
    window.clearTimeout(resetLabel);
    try {
      await navigator.clipboard.writeText(prompt.textContent.trim());
      button.textContent = "Copied";
      copyStatus.textContent = "Text copied.";
    } catch {
      const selection = window.getSelection();
      const range = document.createRange();
      range.selectNodeContents(prompt);
      selection.removeAllRanges();
      selection.addRange(range);
      button.textContent = "Text selected";
      copyStatus.textContent = "Use your device’s Copy command on the selected text.";
    }
    resetLabel = window.setTimeout(() => { button.textContent = originalLabel; }, 4000);
  });
});

let closedForReading = [];
window.addEventListener("beforeprint", () => {
  if (closedForReading.length) return;
  closedForReading = Array.from(document.querySelectorAll("details:not([open])"));
  closedForReading.forEach(detail => { detail.open = true; });
});
window.addEventListener("afterprint", () => {
  closedForReading.forEach(detail => { detail.open = false; });
  closedForReading = [];
});
