// The port switcher and the format-conversions toggle for the examples page.
// The choice is kept in the URL's query so a link keeps it.
const body = document.body;
const buttons = document.querySelectorAll(".switch button");
const conv = document.getElementById("conv-toggle");
const params = new URLSearchParams(location.search);

const setLang = (lang) => {
  for (const c of [...body.classList]) {
    if (c.startsWith("lang-")) body.classList.remove(c);
  }
  body.classList.add("lang-" + lang);
  for (const b of buttons) {
    b.setAttribute("aria-pressed", String(b.dataset.lang === lang));
  }
};

const setConv = (on) => {
  body.classList.toggle("show-conv", on);
  conv.setAttribute("aria-pressed", String(on));
};

const save = () => {
  const lang = [...body.classList].find((c) => c.startsWith("lang-")).slice(5);
  params.set("lang", lang);
  if (body.classList.contains("show-conv")) params.set("conv", "1");
  else params.delete("conv");
  history.replaceState(null, "", "?" + params.toString() + location.hash);
};

for (const b of buttons) {
  b.addEventListener("click", () => {
    setLang(b.dataset.lang);
    save();
  });
}
conv.addEventListener("click", () => {
  setConv(!body.classList.contains("show-conv"));
  save();
});

const known = [...buttons].map((b) => b.dataset.lang);
setLang(known.includes(params.get("lang")) ? params.get("lang") : "js");
setConv(params.get("conv") === "1");
