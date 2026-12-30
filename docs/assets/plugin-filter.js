// Filter box for the plugin index. Without JavaScript the page is simply unfiltered.
(() => {
  const article = document.querySelector("article");
  if (!article?.querySelector("#plugin-types")) return;

  const box = document.createElement("div");
  box.className = "fg-filter";
  box.innerHTML = `
    <label for="fg-filter">Find a plugin</label>
    <input id="fg-filter" type="search" autocomplete="off" spellcheck="false"
           placeholder="Name or description, for example: rss, subtitles, trakt">
    <p role="status"></p>`;
  article.querySelector("h1").after(box);
  const input = box.querySelector("input");
  const status = box.querySelector("p");

  // Split the page into sections: a heading and everything up to the next one
  const sections = [];
  for (const el of [...article.children].slice([...article.children].indexOf(box) + 1)) {
    if (/^H[23]$/.test(el.tagName) || !sections.length) sections.push({ level: +el.tagName[1] || 0, els: [] });
    const section = sections.at(-1);
    section.els.push(el);
    section.rows = [...(section.rows ?? []), ...el.querySelectorAll("tbody tr")];
  }

  const update = () => {
    const words = input.value.toLowerCase().split(/\s+/).filter(Boolean);
    let count = 0;
    let parent;
    for (const section of sections) {
      let hits = 0;
      for (const row of section.rows) {
        const text = row.textContent.toLowerCase();
        row.hidden = !words.every((word) => text.includes(word));
        hits += !row.hidden;
      }
      count += hits;
      // While filtering, only headings and tables with matches stay
      for (const el of section.els) {
        el.hidden = words.length > 0 && !(hits && (/^H/.test(el.tagName) || el.matches("table, :has(table)")));
      }
      if (section.level === 2) parent = section;
      else if (hits && parent && words.length) parent.els[0].hidden = false;
    }
    status.textContent = !words.length ? "" : count ? `${count} matching` : "No plugin matches. Try a shorter word.";
  };
  input.addEventListener("input", update);
  update(); // the browser may restore the text when navigating back
})();
