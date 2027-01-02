// The record on /space/: show everything, or only what held, what failed, or what is still open.
// Without this file the whole record is simply there and the buttons stay hidden.
export function initSpaceRecord(scope = document) {
  const record = scope.querySelector("#space-falsification-ledger");
  const filter = record && record.querySelector("[data-record-filter]");
  if (!filter || !filter.hidden) return;
  const buttons = [...filter.querySelectorAll("[data-record-show]")];
  const bands = [...record.querySelectorAll("[data-record-band]")];
  filter.hidden = false;
  filter.addEventListener("click", (e) => {
    const pressed = e.target.closest("[data-record-show]");
    if (!pressed) return;
    const show = pressed.getAttribute("data-record-show");
    buttons.forEach((b) => b.setAttribute("aria-pressed", b === pressed ? "true" : "false"));
    bands.forEach((band) => { band.hidden = show !== "all" && band.getAttribute("data-record-band") !== show; });
  });
}
