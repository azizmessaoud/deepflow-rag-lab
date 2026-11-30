/* Send Practice Lab progress to the teacher's results sheet, when a URL is configured.
   What is sent: class code, a random id for this browser, first name, team, Station answers. */
(function () {
  const url = (window.COLLECT_URL || "").trim();
  const SID_KEY = "dflab-sid";
  let sid = "";
  try {
    sid = localStorage.getItem(SID_KEY) || "";
    if (!sid) { sid = "s-" + Math.random().toString(36).slice(2, 10) + Date.now().toString(36).slice(-4); localStorage.setItem(SID_KEY, sid); }
  } catch { sid = "s-" + Math.random().toString(36).slice(2, 10); }

  let timer = null, last = null, state = "idle", listeners = [];
  const setState = s => { state = s; listeners.forEach(f => { try { f(s); } catch {} }); };

  async function post(body) {
    // text/plain keeps this a "simple" request, so no CORS preflight reaches Apps Script
    const r = await fetch(url, { method: "POST", body: JSON.stringify({ ...body, sid }) });
    return r.json();
  }

  window.Collect = {
    enabled: !!url,
    sid,
    get state() { return state; },
    onState(f) { listeners.push(f); },
    async join(code, name, team) {
      if (!url) return { ok: true };
      try { return await post({ action: "join", code, name, team }); }
      catch { return { ok: false, error: "could not reach the results sheet; check your connection" }; }
    },
    push(me, best) {
      if (!url || !me || !me.code || !me.name) return;
      last = { action: "lab", code: me.code, name: me.name, team: me.team,
               a1: me.a1, a2: me.a2, a4: me.a4, a5: me.a5, runs: me.runs || 0,
               best: best ? 0.6 * best.hit + 0.4 * best.recall : null };
      clearTimeout(timer);
      setState("pending");
      timer = setTimeout(() => this.flush(), 1500);
    },
    async flush() {
      if (!last) return;
      const body = last;
      setState("sending");
      try {
        const res = await post(body);
        setState(res && res.ok ? "sent" : "error:" + ((res && res.error) || "not saved"));
        if (res && res.ok && last === body) last = null;
        else if (res && res.ok && last) timer = setTimeout(() => this.flush(), 1500);   // newer answers arrived meanwhile
      } catch { setState("error:could not reach the results sheet"); }
    },
  };
})();
