// Look up a few phrases in Maagarim (Historical Dictionary Project, Academy of the Hebrew Language), in the browser.
// Open https://maagarim.hebrew-academy.org.il/Pages/PMain.aspx, run this file, then  await MG.run(["phrase", "phrase"]).
// Terms of the site: study and research, credit "the Historical Dictionary Project of the Academy of the Hebrew Language";
// whole texts are not to be copied (the Academy sells them). So: single look-ups only, slowly, never a whole work.
window.MG = (() => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  async function one(q) {
    const f = document.createElement("iframe");
    f.style.cssText = "width:1200px;height:800px;position:fixed;left:-3000px;top:0";
    f.src = "/Pages/PMain.aspx?query=" + encodeURIComponent(q) + "&page=1";
    document.body.append(f);
    let t = "";
    for (let i = 0; i < 24; i++) {
      await wait(500);
      t = (f.contentDocument && f.contentDocument.body && f.contentDocument.body.innerText) || "";
      if (/מראה מקום:|לא נמצאו/.test(t)) break;
    }
    const pages = (t.match(/מתוך (\d+)/) || [])[1] || "0";
    const hits = t.split(/\nשמירה\d+\s*\n/).slice(1).map(x => ({
      text: x.trim().split("\n")[0].slice(0, 260),
      place: ((x.match(/מראה מקום:\s*([^|\n]*)/) || [])[1] || "").trim(),
      witness: ((x.match(/המסירה:\s*([^\n]*)/) || [])[1] || "").trim(),
      work: ((x.match(/שם החיבור:\s*([^|\n]*)/) || [])[1] || "").trim(),
    }));
    f.remove();
    return { q, pages, n: hits.length, hits };
  }
  return { one, run: async qs => { const o = []; for (const q of qs.slice(0, 8)) { o.push(await one(q)); await wait(1200); } return o; } };
})();
