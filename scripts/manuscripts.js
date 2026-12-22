/* What do the manuscripts of the Bavli read where Nathan's quotation differs from the printed Talmud?
   The readings are the transcriptions of the Friedberg Jewish Manuscript Society (Hachi Garsinan), as AlHaTorah shows them.
   Their server answers only pages of shas.alhatorah.org, so this runs in a tab of that site (open any page of it, for example
   https://shas.alhatorah.org/Full/Yoma/78b, and run the file's text there).

   1. HG.run([['Megillah', '27b', 21, 'אסר|אסיר'], ...])
        tractate as in the address (with a space), page side, SEGMENT, words to show around.
        The segment is Sefaria's (segment 21 of Megillah 27b = Sefaria "Megillah 27b:21", text[53][20] on disk): the same in
        12 of 12 places checked on 22-Dec-2026. On the first page of a tractate look at the segment beside it too.
        One request for each place, two at a time. Only the places that a note needs: the texts belong to the Friedberg
        project; no bulk copy, and nothing of them is kept in this repository but a short cited reading.
   2. HG.done, then HG.show() -> for each place, each reading with the witnesses that have it. "(not here)": the words were
        not found in that witness; look at HG.text(i) for the whole segment in each witness. */
window.HG = {
  found: [], done: true, failed: [],
  plain: s => s.replace(/<[^>]+>/g, '').replace(/[\u0591-\u05c7\u2060]/g, '').replace(/[\[\]()]/g, '').replace(/\s+/g, ' '),
  async one([tractate, daf, n, near]) {
    try {
      const r = await fetch('https://dbserver.alhatorah.app/read/special/manuscripts/v1/Bavli/' + tractate + '/' + daf + '/' + n);
      if (!r.ok) throw new Error(r.status);
      return { tractate, daf, n, near, witnesses: await r.json() };
    } catch (e) { this.failed.push([tractate, daf, n, String(e)]); return null; }
  },
  async run(places) {
    this.done = false; this.found = []; this.failed = [];
    for (let i = 0; i < places.length; i += 2) {
      this.found.push(...(await Promise.all(places.slice(i, i + 2).map(p => this.one(p)))).filter(Boolean));
      await new Promise(r => setTimeout(r, 250));
    }
    this.done = true;
  },
  name: w => ((w[0] && w[0].indexName) || '?').replace('Bavli ', '').replace('MS ', ''),
  words(w) { return this.plain((w[2] || []).map(y => y.he || '').join(' ')).split(' ').filter(Boolean); },
  text(i) { return this.found[i].witnesses.map(w => this.name(w) + ': ' + this.words(w).join(' ')).join('\n'); },
  show(before = 5, after = 6) {
    const out = [];
    this.found.forEach((x, k) => {
      const re = new RegExp(x.near), by = {};
      for (const w of x.witnesses) {
        const words = this.words(w), i = words.findIndex(u => re.test(u));
        const s = i < 0 ? '(not here)' : words.slice(Math.max(0, i - before), i + after).join(' ');
        (by[s] = by[s] || []).push(this.name(w));
      }
      out.push('## [' + k + '] ' + x.tractate + ' ' + x.daf + ':' + x.n);
      for (const s in by) out.push(s + '   <= ' + by[s].join(', '));
    });
    return out.join('\n');
  }
};
