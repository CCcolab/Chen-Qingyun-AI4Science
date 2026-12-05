const filters = document.querySelector("[data-archive-filters]");
const choices = [...filters.querySelectorAll("button[data-filter]")];
const entries = [...document.querySelectorAll("[data-archive-records] > li")];
const groups = [...document.querySelectorAll("[data-archive-group]")];
const status = document.querySelector("#filter-count");

function applyFilter(filter) {
  let visible = 0;
  for (const entry of entries) {
    const matches = filter === "all" || entry.dataset.kind === filter
      || entry.dataset.topics.split(" ").includes(filter);
    entry.hidden = !matches;
    if (matches) visible++;
  }
  for (const group of groups) {
    group.hidden = !group.querySelector("[data-archive-records] > li:not([hidden])");
  }
  for (const button of choices) {
    button.setAttribute("aria-pressed", String(button.dataset.filter === filter));
  }
  status.textContent = filter === "all" ? "" : "显示 " + visible + " 条记录。";
}

filters.hidden = false;
for (const button of choices) {
  button.addEventListener("click", () => applyFilter(button.dataset.filter));
}
window.addEventListener("hashchange", () => {
  const target = [...entries, ...groups].find(item => "#" + item.id === window.location.hash);
  if (target?.hidden) {
    applyFilter("all");
    target.scrollIntoView();
  }
});
