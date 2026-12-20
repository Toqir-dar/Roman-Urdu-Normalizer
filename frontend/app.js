const state = {
  route: "progress",
  status: null,
  examples: [],
  sentimentPage: 1,
};

const $ = (id) => document.getElementById(id);

function langClass(lang) {
  return String(lang || "OTH").toLowerCase();
}

function fmt(n, d = 4) {
  if (n === null || n === undefined || Number.isNaN(n)) return "–";
  return Number(n).toFixed(d);
}

async function api(path, opts) {
  const res = await fetch(path, opts);
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    const detail = data.detail || res.statusText;
    throw new Error(typeof detail === "string" ? detail : JSON.stringify(detail));
  }
  return data;
}

function setRoute(route) {
  state.route = route;
  document.querySelectorAll(".view").forEach((el) => el.classList.add("hidden"));
  $("view-" + route).classList.remove("hidden");
  document.querySelectorAll(".nav a").forEach((a) => {
    a.classList.toggle("active", a.dataset.route === route);
  });
}

async function boot() {
  window.addEventListener("hashchange", onHash);
  $("nav").addEventListener("click", (e) => {
    const a = e.target.closest("a");
    if (!a) return;
  });
  try {
    state.status = await api("/api/status");
    const hw = state.status.hardware;
    $("rail-status").innerHTML = [
      hw.cuda ? "GPU available" : "CPU runtime",
      hw.adapter_ready ? "run2 adapter present" : "adapter missing — rules path",
      "Sentiment export: " + (state.status.progress.sentiment_export_rows || 0) + " rows",
    ].join("<br>");
  } catch (err) {
    $("rail-status").textContent = "API offline: " + err.message;
  }
  onHash();
}

function onHash() {
  const route = (location.hash || "#progress").slice(1);
  const allowed = ["progress", "normalize", "eval", "sentiment", "dataset"];
  setRoute(allowed.includes(route) ? route : "progress");
  const loaders = {
    progress: renderProgress,
    normalize: renderNormalize,
    eval: renderEval,
    sentiment: renderSentiment,
    dataset: renderDataset,
  };
  loaders[state.route]();
}

async function renderProgress() {
  const view = $("view-progress");
  view.innerHTML = `<h2>Progress so far</h2><p class="lead">Loading module status…</p>`;
  try {
    const data = await api("/api/progress");
    const status = state.status || (await api("/api/status"));
    view.innerHTML = `
      <h2>Progress so far</h2>
      <p class="lead">Modules 1–5 are built and connected. Module 6 (Urdu script) and Module 7 (sentiment F1) are next. The 19,417-row run2 sentiment export is already in the repo.</p>
      <div class="grid cards">
        <article class="card"><p>Connected pipeline</p><div class="stat">1–5</div><p>normalize → LID → protect → confidence</p></article>
        <article class="card"><p>Frozen model</p><div class="stat">run2</div><p>Qwen2.5-1.5B QLoRA adapter</p></article>
        <article class="card"><p>Sentiment rows</p><div class="stat">${status.progress.sentiment_export_rows || 0}</div><p>LLM-normalized UCI comments</p></article>
        <article class="card"><p>Runtime</p><div class="stat">${status.hardware.cuda ? "GPU" : "CPU"}</div><p>${status.hardware.adapter_ready ? "Adapter ready" : "Rules fallback"}</p></article>
      </div>
      <div class="grid two" style="margin-top:16px">
        <article class="card">
          <h3>Modules</h3>
          ${data.modules
            .map(
              (m) => `
            <div class="module-row">
              <div class="module-id">${m.id}</div>
              <div>
                <h3>${m.name}</h3>
                <p>${m.summary}</p>
              </div>
              <span class="pill ${m.status}">${m.status}${m.runtime ? " · live" : ""}</span>
            </div>`
            )
            .join("")}
        </article>
        <article class="card">
          <h3>Runtime order</h3>
          <div class="flow">${data.pipeline.map((s) => `<span>${s}</span>`).join("")}</div>
          <p style="margin-top:14px">Module 2 is an offline gold audit. It does not run on each sentence.</p>
          <p style="margin-top:10px">${data.sentiment_export.ready ? "Ready: " + data.sentiment_export.path : "Sentiment export missing."}</p>
          <div class="actions"><a class="btn" href="#normalize">Try a sentence</a></div>
        </article>
      </div>`;
  } catch (err) {
    view.innerHTML = `<h2>Progress so far</h2><div class="error-box">${err.message}</div>`;
  }
}

async function renderNormalize() {
  const view = $("view-normalize");
  if (!state.examples.length) {
    try {
      state.examples = (await api("/api/examples")).examples;
    } catch (_) {
      state.examples = [];
    }
  }
  const defaults = (state.status && state.status.defaults) || {};
  const adapter = state.status && state.status.hardware.adapter_ready;
  view.innerHTML = `
    <h2>Normalize</h2>
    <p class="lead">Runs the connected pipeline. This PC defaults to the rules backend so a sentence returns immediately. LLM / hybrid / guarded load the frozen run2 adapter and are slower on CPU.</p>
    ${adapter ? "" : `<div class="warn-box">Run2 adapter was not found. LLM backends are disabled.</div>`}
    <div class="examples" id="example-row">
      ${state.examples
        .slice(0, 8)
        .map(
          (ex, i) =>
            `<button type="button" data-ex="${i}">${escapeHtml(ex.noisy).slice(0, 42)}${ex.noisy.length > 42 ? "…" : ""}</button>`
        )
        .join("")}
    </div>
    <article class="card">
      <label for="noisy">Noisy Roman Urdu</label>
      <textarea id="noisy">mujhy kl ghr jana h please Nawaz movie dekhni hai</textarea>
      <div class="controls">
        <div>
          <label for="backend">Backend</label>
          <select id="backend">
            <option value="rules">rules</option>
            <option value="hybrid" ${adapter ? "" : "disabled"}>hybrid</option>
            <option value="llm" ${adapter ? "" : "disabled"}>llm</option>
            <option value="guarded" ${adapter ? "" : "disabled"}>guarded</option>
          </select>
        </div>
        <div>
          <label for="threshold">Confidence τ</label>
          <input id="threshold" type="number" min="0" max="1" step="0.05" value="${defaults.confidence_threshold ?? 0.5}" />
        </div>
        <label class="check"><input id="lid" type="checkbox" checked /> LID + protect EN/NE</label>
        <label class="check"><input id="conf" type="checkbox" checked /> Confidence gate</label>
      </div>
      <div class="actions">
        <button id="run-btn" type="button">Run pipeline</button>
        <button id="lid-btn" class="secondary" type="button">LID only</button>
      </div>
      <div id="norm-status"></div>
      <div id="norm-result"></div>
    </article>`;

  $("example-row").onclick = (e) => {
    const btn = e.target.closest("button");
    if (!btn) return;
    $("noisy").value = state.examples[Number(btn.dataset.ex)].noisy;
  };
  $("run-btn").onclick = runNormalize;
  $("lid-btn").onclick = runLid;
}

async function runNormalize() {
  const btn = $("run-btn");
  const backend = $("backend").value;
  btn.disabled = true;
  $("norm-status").innerHTML =
    backend === "rules"
      ? `<div class="ok-box">Running rules + LID + confidence…</div>`
      : `<div class="warn-box">Loading / running run2 on this CPU can take a while the first time…</div>`;
  try {
    const lidOn = $("lid").checked;
    const payload = {
      text: $("noisy").value,
      backend,
      lid_enabled: lidOn,
      protect_en_ne: lidOn,
      confidence_enabled: $("conf").checked,
      confidence_threshold: Number($("threshold").value || 0.5),
      abstain_sentence: true,
    };
    const out = await api("/api/normalize", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    $("norm-status").innerHTML = `<div class="ok-box">${out.backend} · ${(out.stages || []).join(" → ")} · ${out.elapsed_ms} ms</div>`;
    $("norm-result").innerHTML = renderNormalizeResult(out);
  } catch (err) {
    $("norm-status").innerHTML = `<div class="error-box">${escapeHtml(err.message)}</div>`;
  } finally {
    btn.disabled = false;
  }
}

async function runLid() {
  $("norm-status").innerHTML = `<div class="ok-box">Tagging words…</div>`;
  try {
    const out = await api("/api/lid", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text: $("noisy").value }),
    });
    $("norm-status").innerHTML = `<div class="ok-box">LID tags · ${out.lid.length} tokens</div>`;
    $("norm-result").innerHTML = `
      <div class="flow">${out.lid
        .map((t) => `<span class="pill ${langClass(t.lang)}">${escapeHtml(t.word)}/${t.lang}</span>`)
        .join("")}</div>`;
  } catch (err) {
    $("norm-status").innerHTML = `<div class="error-box">${escapeHtml(err.message)}</div>`;
  }
}

function renderNormalizeResult(out) {
  const tokens = out.token_confidence || [];
  const lid = out.lid || [];
  return `
    <div class="stage"><b>Noisy</b><div>${escapeHtml(out.noisy_text)}</div></div>
    <div class="stage"><b>Rules preview</b><div>${escapeHtml(out.rules_preview?.normalized_text || "–")}</div></div>
    ${out.llm_text ? `<div class="stage"><b>LLM</b><div>${escapeHtml(out.llm_text)}</div></div>` : ""}
    ${
      out.normalized_before_lid
        ? `<div class="stage"><b>Before LID protect</b><div>${escapeHtml(out.normalized_before_lid)}</div></div>`
        : ""
    }
    ${
      out.normalized_before_confidence
        ? `<div class="stage"><b>Before confidence</b><div>${escapeHtml(out.normalized_before_confidence)}</div></div>`
        : ""
    }
    <div class="out-final">${escapeHtml(out.normalized_text)}</div>
    ${
      "sentence_confidence" in out
        ? `<p class="muted">Sentence confidence ${fmt(out.sentence_confidence, 3)} · ${
            out.sentence_abstained ? "abstained to original" : "accepted"
          }</p>`
        : ""
    }
    ${
      lid.length
        ? `<div class="flow" style="margin:12px 0">${lid
            .map((t) => `<span class="pill ${langClass(t.lang)}">${escapeHtml(t.word)}/${t.lang}</span>`)
            .join("")}</div>`
        : ""
    }
    ${
      tokens.length
        ? `<table>
            <thead><tr><th>Noisy</th><th>LID</th><th>Proposed</th><th>Final</th><th>Conf</th><th>Gate</th></tr></thead>
            <tbody>
              ${tokens
                .map(
                  (t) => `<tr>
                    <td>${escapeHtml(t.noisy)}</td>
                    <td><span class="pill ${langClass(t.lang)}">${t.lang}</span></td>
                    <td>${escapeHtml(t.proposed)}</td>
                    <td>${escapeHtml(t.final)}</td>
                    <td>${fmt(t.confidence, 3)}</td>
                    <td>${
                      t.kept_original
                        ? "kept original"
                        : t.final === t.noisy
                          ? "unchanged"
                          : "rewritten"
                    }</td>
                  </tr>`
                )
                .join("")}
            </tbody>
          </table>`
        : ""
    }`;
}

async function renderEval() {
  const view = $("view-eval");
  view.innerHTML = `<h2>Results</h2><p class="lead">Loading frozen run2 numbers…</p>`;
  try {
    const data = await api("/api/eval");
    const splits = data.run2.splits || {};
    const rows = [];
    for (const [split, backends] of Object.entries(splits)) {
      for (const [backend, m] of Object.entries(backends)) {
        rows.push({ split, backend, ...m });
      }
    }
    view.innerHTML = `
      <h2>Results</h2>
      <p class="lead">Frozen Module 3 run2. Lower CER/WER is better. Social comments still prefer rules; Dakshina <code>test_real</code> prefers the LLM.</p>
      <div class="grid cards">
        <article class="card"><p>Module 2 audit</p><div class="stat">40/40</div><p>${data.module2.note}</p></article>
        <article class="card"><p>Social default</p><div class="stat">rules</div><p>Best WER on test_social</p></article>
        <article class="card"><p>Dakshina default</p><div class="stat">llm</div><p>WER 0.140 vs rules 0.187</p></article>
      </div>
      <article class="card" style="margin-top:16px">
        <h3>Run2 CER / WER</h3>
        <table>
          <thead><tr><th>Split</th><th>Backend</th><th>n</th><th>CER</th><th>WER</th><th>ΔWER vs rules</th></tr></thead>
          <tbody>
            ${rows
              .map((r) => {
                const delta = r.delta_wer_vs_rules ? r.delta_wer_vs_rules.delta : null;
                return `<tr>
                  <td>${r.split}</td>
                  <td>${r.backend}</td>
                  <td>${r.n}</td>
                  <td>${fmt(r.cer)}</td>
                  <td>${fmt(r.wer)}</td>
                  <td>${delta === null ? "–" : (delta > 0 ? "+" : "") + fmt(delta)}</td>
                </tr>`;
              })
              .join("")}
          </tbody>
        </table>
      </article>
      <article class="card" style="margin-top:16px">
        <h3>Module 5 gate (rules, τ = 0.50)</h3>
        <table>
          <thead><tr><th>Split</th><th>n</th><th>WER before</th><th>WER after</th><th>ECE</th><th>Keep %</th></tr></thead>
          <tbody>
            ${data.module5_rules
              .map(
                (r) => `<tr>
                  <td>${r.split}</td><td>${r.n}</td>
                  <td>${fmt(r.wer_before)}</td><td>${fmt(r.wer_after)}</td>
                  <td>${fmt(r.ece)}</td><td>${fmt(r.keep_pct, 1)}</td>
                </tr>`
              )
              .join("")}
          </tbody>
        </table>
      </article>
      <article class="card" style="margin-top:16px">
        <h3>Hardest run2 misses · test_social / rules</h3>
        <div id="eval-misses" class="muted">Loading examples…</div>
      </article>`;
    const err = await api("/api/eval/errors?split=test_social&backend=rules&limit=6");
    $("eval-misses").innerHTML = `
      <table>
        <thead><tr><th>Noisy</th><th>Gold</th><th>Pred</th><th>WER</th></tr></thead>
        <tbody>
          ${err.misses
            .map(
              (r) => `<tr>
                <td>${escapeHtml(r.noisy)}</td>
                <td>${escapeHtml(r.gold)}</td>
                <td>${escapeHtml(r.pred)}</td>
                <td>${fmt(r.wer, 3)}</td>
              </tr>`
            )
            .join("")}
        </tbody>
      </table>`;
  } catch (err) {
    view.innerHTML = `<h2>Results</h2><div class="error-box">${err.message}</div>`;
  }
}

async function renderSentiment() {
  const view = $("view-sentiment");
  view.innerHTML = `<h2>Sentiment export</h2><p class="lead">Loading the 19,417-row run2 file…</p>`;
  try {
    const stats = await api("/api/sentiment/stats");
    view.innerHTML = `
      <h2>Sentiment export</h2>
      <p class="lead">Run2 LLM normalizations for every UCI sentiment comment. Original IDs, labels, and splits are kept. Join later Module 7 work on <code>id</code>.</p>
      <div class="grid cards">
        <article class="card"><p>Rows</p><div class="stat">${stats.n}</div><p>${escapeHtml(stats.path)}</p></article>
        <article class="card"><p>Labels</p><div class="stat">${stats.labels.neu || 0}</div><p>neu ${stats.labels.neu || 0} · pos ${stats.labels.pos || 0} · neg ${stats.labels.neg || 0}</p></article>
        <article class="card"><p>Rewritten by LLM</p><div class="stat">${stats.changed_by_llm}</div><p>${stats.hit_token_limit} hit the token limit</p></article>
      </div>
      <article class="card" style="margin-top:16px">
        <div class="toolbar">
          <input id="sent-q" placeholder="Search id, text, or normalized" />
          <select id="sent-split">
            <option value="">All splits</option>
            <option value="train">train</option>
            <option value="dev">dev</option>
            <option value="test">test</option>
          </select>
          <select id="sent-label">
            <option value="">All labels</option>
            <option value="pos">pos</option>
            <option value="neu">neu</option>
            <option value="neg">neg</option>
          </select>
          <button id="sent-search" type="button">Search</button>
        </div>
        <div id="sent-table"></div>
        <div class="pager">
          <button class="secondary" id="sent-prev" type="button">Prev</button>
          <span id="sent-page" class="muted"></span>
          <button class="secondary" id="sent-next" type="button">Next</button>
        </div>
      </article>`;
    $("sent-search").onclick = () => {
      state.sentimentPage = 1;
      loadSentimentPage();
    };
    $("sent-prev").onclick = () => {
      state.sentimentPage = Math.max(1, state.sentimentPage - 1);
      loadSentimentPage();
    };
    $("sent-next").onclick = () => {
      state.sentimentPage += 1;
      loadSentimentPage();
    };
    $("sent-q").addEventListener("keydown", (e) => {
      if (e.key === "Enter") {
        state.sentimentPage = 1;
        loadSentimentPage();
      }
    });
    await loadSentimentPage();
  } catch (err) {
    view.innerHTML = `<h2>Sentiment export</h2><div class="error-box">${err.message}</div>`;
  }
}

async function loadSentimentPage() {
  const q = $("sent-q") ? $("sent-q").value : "";
  const split = $("sent-split") ? $("sent-split").value : "";
  const label = $("sent-label") ? $("sent-label").value : "";
  const params = new URLSearchParams({
    q,
    split,
    label,
    page: String(state.sentimentPage),
    page_size: "12",
  });
  const data = await api("/api/sentiment?" + params.toString());
  if (state.sentimentPage > data.pages) {
    state.sentimentPage = data.pages;
  }
  $("sent-page").textContent = `Page ${data.page} / ${data.pages} · ${data.total} rows`;
  $("sent-table").innerHTML = `
    <table>
      <thead><tr><th>ID</th><th>Split</th><th>Label</th><th>Original</th><th>LLM normalized</th></tr></thead>
      <tbody>
        ${data.rows
          .map(
            (r) => `<tr>
              <td>${escapeHtml(r.id)}</td>
              <td>${escapeHtml(r.split)}</td>
              <td><span class="pill ${escapeHtml(r.label)}">${escapeHtml(r.label)}</span></td>
              <td>${escapeHtml(r.text)}</td>
              <td>${escapeHtml(r.llm_normalized || "—")}${r.hit_token_limit ? " <span class='pill pending'>token limit</span>" : ""}</td>
            </tr>`
          )
          .join("")}
      </tbody>
    </table>`;
}

async function renderDataset() {
  const view = $("view-dataset");
  view.innerHTML = `<h2>Dataset</h2><p class="lead">Loading v4 gold…</p>`;
  try {
    const data = await api("/api/dataset");
    const sample = await api("/api/dataset/sample?split=test_social&limit=8");
    const rec = data.stats.records || {};
    view.innerHTML = `
      <h2>Dataset</h2>
      <p class="lead">v4 gold lives in <code>dataset/data/v4</code>. Eval splits stay separate: Dakshina <code>test_real</code>, reviewed social <code>test_social</code>, and UCI <code>test_social_uci</code>.</p>
      <div class="grid cards">
        ${Object.entries(data.splits)
          .map(
            ([name, n]) =>
              `<article class="card"><p>${name}</p><div class="stat">${n}</div><p>stats records: ${rec[name] ?? "–"}</p></article>`
          )
          .join("")}
      </div>
      <article class="card" style="margin-top:16px">
        <h3>Sample · test_social</h3>
        <table>
          <thead><tr><th>ID</th><th>Noisy</th><th>Gold</th></tr></thead>
          <tbody>
            ${sample.rows
              .map(
                (r) => `<tr>
                  <td>${escapeHtml(r.id)}</td>
                  <td>${escapeHtml(r.noisy)}</td>
                  <td>${escapeHtml(r.normalized || "–")}</td>
                </tr>`
              )
              .join("")}
          </tbody>
        </table>
      </article>`;
  } catch (err) {
    view.innerHTML = `<h2>Dataset</h2><div class="error-box">${err.message}</div>`;
  }
}

function escapeHtml(value) {
  return String(value ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

boot();
