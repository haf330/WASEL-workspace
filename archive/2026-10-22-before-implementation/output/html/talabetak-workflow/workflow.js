'use strict';

let scopes = window.WASEL_WORKFLOW.scopes;
let stages = window.WASEL_WORKFLOW.stages;
let pageData = window.WASEL_WORKFLOW.page;
const $ = selector => document.querySelector(selector);
const escapeHtml = value => String(value??'').replace(/[&<>"']/g, char => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[char]));
let overviewScroll = 0;
let selectedScope = null;
let currentScope = null;

function renderFork(paths) {
  if (!paths) return '';
  return `<div class="fork ${paths.length === 3 ? 'thirds' : ''}">${paths.map(p => `<div class="fork-path ${paths.length === 3 ? 'outcome' : ''}">${paths.length === 3 && p.link ? '' : `<strong>${escapeHtml(p.title)}</strong>`}${p.body ? `<p>${escapeHtml(p.body)}</p>` : ''}${p.link ? `<a href="#${p.link}" data-jump="${p.link}">${escapeHtml(p.linkText)}</a>` : ''}</div>`).join('')}</div>`;
}

function scopeButton(id) {
  const scope = scopes[id];
  return `<button type="button" class="scope-link ${scope.status === 'pending' ? 'pending' : ''}" data-scope="${id}" aria-controls="scope-view" aria-label="Open scope: ${escapeHtml(scope.title)}"><strong>${escapeHtml(scope.title)}</strong><span class="open-mark" aria-hidden="true"></span><small>${scope.status === 'pending' ? 'To review · open scope' : 'Discussed · open scope'}</small></button>`;
}

function renderMap() {
  $('.chapter-nav').innerHTML = stages.map(stage=>`<a href="#${stage.id}">${escapeHtml(stage.title)}</a>`).join('');
  $('#flow-map').innerHTML = stages.map(stage => `<section class="chapter" id="${stage.id}" aria-labelledby="${stage.id}-title"><div class="chapter-heading"><span class="chapter-number">${stage.number}</span><h2 id="${stage.id}-title">${escapeHtml(stage.title)}</h2></div><p class="chapter-caption">${escapeHtml(stage.caption)}</p>${stage.rows.map(row => `<div class="map-row ${row.scope ? 'has-scope' : ''}" id="${row.id}"><div class="flow-station ${row.end ? 'path-end' : ''}">${row.conditional ? `<p class="conditional">${escapeHtml(row.conditional)}</p>` : ''}<div class="flow-node ${row.manual ? 'manual' : ''}"><span class="role">${escapeHtml(row.role)}</span><h3>${escapeHtml(row.title)}</h3><p>${escapeHtml(row.body)}</p>${renderFork(row.fork)}${row.returnTo ? `<a href="#${row.returnTo}" data-jump="${row.returnTo}" class="node-return">${escapeHtml(row.returnText)}</a>` : ''}</div></div>${row.scope ? scopeButton(row.scope) : '<div aria-hidden="true"></div>'}</div>`).join('')}${stage.rule ? `<p class="chapter-rule"><strong>Operating rule.</strong> ${escapeHtml(stage.rule)}</p>` : ''}</section>`).join('');
}

function list(items, className = '') {
  return `<ul>${items.map(item => `<li class="${className}">${escapeHtml(item)}</li>`).join('')}</ul>`;
}

function renderScope(id) {
  const s = scopes[id];
  const status = s.status === 'pending' ? 'Candidate scope · to review' : 'Discussed working scope';
  $('#scope-view').innerHTML = `
    <header class="scope-header"><button type="button" class="back-button" data-back>Back to workflow</button><div class="scope-title-line"><h1 id="scope-heading" tabindex="-1">${escapeHtml(s.title)}</h1><span class="scope-state ${s.status === 'pending' ? 'pending' : ''}">${status}</span></div><p class="scope-description">${escapeHtml(s.description)}</p><p class="scope-location">Workflow point: ${escapeHtml(s.location)}</p></header>
    <div class="scope-grid">
      <section class="scope-diagram" aria-labelledby="operation-title"><h2 id="operation-title">How WASEL can operate here</h2>
        <div class="detail-diagram" role="group" aria-label="Scope operating diagram"><svg class="loop-wire" aria-hidden="true" focusable="false"><defs><marker id="loop-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><polygon points="0,0 10,5 0,10" fill="var(--teal-line)"/></marker></defs><path id="loop-path" marker-end="url(#loop-arrow)"/></svg>
          <div class="detail-node"><h3>Trigger</h3><p>${escapeHtml(s.trigger)}</p></div>
          <div class="detail-connector" aria-hidden="true"></div>
          <div class="detail-node agent"><h3>WASEL investigates</h3><p class="decision-question">${escapeHtml(s.question)}</p><p>Use current records and pending work. A known routine step can stay in ordinary code.</p></div>
          <div class="detail-connector" aria-hidden="true"></div>
          <div class="investigation-access"><div class="detail-node"><h3>Read and compare records</h3><p>${escapeHtml(s.inspect)}</p><p>Preserve original sources, identifiers and times.</p></div><div class="detail-node"><h3>Ask a focused question</h3><p>${escapeHtml(s.ask)}</p><p>Use only the permitted people and channels.</p></div></div>
          <p class="choice-label">The available facts and authority determine the next path</p>
          <div class="decision-paths"><div class="decision-path"><p class="path-tag">A supported action is available</p><div class="detail-node agent"><h3>Apply a permitted action</h3><p>${escapeHtml(s.action)}</p><p>Code checks permissions, required agreement and current records.</p></div></div><div class="decision-path"><p class="path-tag">A useful answer or confirmation is pending</p><div class="detail-node"><h3>Wait for a useful event</h3><p>${escapeHtml(s.wait)}</p><p>Persist the owner, question and deadline; end this run.</p></div></div></div>
          <div class="detail-followup"><h3>New reply, event or deadline: refresh and reassess</h3><p>Resume the same case with current facts. Check actual effects and remaining obligations; another question or action may be needed.</p></div>
          <div class="handover"><strong>At any point: hand over when autonomous work cannot continue</strong>${escapeHtml(s.escalate)} Include sources, attempts and the exact decision needed. Human takeover pauses WASEL’s effects; explicit handback is required to resume.</div>
        </div><p class="diagram-note">Possible capabilities, not a fixed call sequence. Complete current facts can make a question unnecessary; an authority limit can require immediate handover.</p>
      </section>
      <aside class="access-panel" aria-labelledby="access-title"><h2 id="access-title">Access and limits</h2><div class="access-groups"><section class="access-group"><h3>Read</h3>${list(s.read)}</section><section class="access-group"><h3>Contact</h3>${list(s.contacts)}</section><section class="access-group"><h3>Write or apply</h3>${list(s.writes)}</section><section class="access-group"><h3>Outside this scope</h3>${list(s.notAllowed,'not-allowed')}</section></div><p class="access-note"><strong>Confirm with Talabetak</strong><br>${escapeHtml(s.confirm)}</p></aside>
    </div>
    <section class="scope-example"><h2>Illustrative case to discuss</h2><p>${escapeHtml(s.example)}</p></section>
    <footer class="detail-footer"><p>Working proposal. No live system access, messaging or operational authority is implied.</p><button type="button" class="back-button" data-back>Back to workflow</button></footer>`;
}

function setTabs(detail) {
  $('#overview-tab').setAttribute('aria-selected', String(!detail));
  $('#scope-tab').setAttribute('aria-selected', String(detail));
  $('#overview-tab').tabIndex = detail ? -1 : 0;
  $('#scope-tab').tabIndex = detail ? 0 : -1;
}

function openScope(id, pushHistory = true) {
  if (!scopes[id]) return;
  if (!$('#overview').hidden) {
    overviewScroll = window.scrollY;
    if (pushHistory) history.replaceState({view:'overview',scroll:overviewScroll},'',location.href);
  }
  selectedScope = id;
  currentScope = id;
  document.querySelectorAll('[data-scope]').forEach(button => button.setAttribute('aria-current', String(button.dataset.scope === id)));
  renderScope(id);
  $('#overview').hidden = true;
  $('#scope-view').hidden = false;
  document.dispatchEvent(new Event('workflow:render'));
  $('#scope-tab').hidden = false;
  $('#scope-tab').textContent = scopes[id].short;
  setTabs(true);
  if (pushHistory) history.pushState({view:'scope',id,scroll:overviewScroll},'',`#scope/${id}`);
  document.title = `${scopes[id].title} — Talabetak × WASEL`;
  window.scrollTo({top:0,behavior:'instant'});
  $('#scope-heading').focus({preventScroll:true});
  requestAnimationFrame(drawLoop);
  $('#view-announcement').textContent = `${scopes[id].title} details opened.`;
}

function showOverview(pushHistory = true, scroll = overviewScroll) {
  $('#overview').hidden = false;
  $('#scope-view').hidden = true;
  setTabs(false);
  if (pushHistory) history.pushState({view:'overview',scroll},'','#workflow');
  document.title = 'Talabetak × WASEL — Workflow and scopes';
  requestAnimationFrame(() => {
    window.scrollTo({top:scroll,behavior:'instant'});
    if (selectedScope) document.querySelector(`[data-scope="${selectedScope}"]`)?.focus({preventScroll:true});
  });
  $('#view-announcement').textContent = 'Returned to the workflow.';
}

function jumpTo(id) {
  const target = document.getElementById(id);
  if (!target) return;
  target.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth',block:'start'});
  target.classList.add('flash-target');
  setTimeout(() => target.classList.remove('flash-target'),1400);
}

renderMap();
document.addEventListener('click', event => {
  const scope = event.target.closest('[data-scope]');
  if (scope) { openScope(scope.dataset.scope); return; }
  if (event.target.closest('[data-back]')) { showOverview(); return; }
  const jump = event.target.closest('[data-jump]');
  if (jump) { event.preventDefault(); jumpTo(jump.dataset.jump); return; }
  if (event.target.closest('.home')) { event.preventDefault(); showOverview(true,0); }
});
$('#overview-tab').addEventListener('click', () => { if ($('#overview').hidden) showOverview(); });
$('#scope-tab').addEventListener('click', () => { if (currentScope && $('#scope-view').hidden) openScope(currentScope); });
$('.view-tabs').addEventListener('keydown', event => {
  if (!['ArrowLeft','ArrowRight','Home','End'].includes(event.key) || $('#scope-tab').hidden) return;
  event.preventDefault();
  const detail = event.key === 'End' || (event.key !== 'Home' && $('#scope-view').hidden);
  if (detail) { openScope(currentScope); $('#scope-tab').focus(); }
  else { showOverview(); $('#overview-tab').focus(); }
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && !$('#scope-view').hidden && !document.querySelector('.editor-dialog[open]')) showOverview();
});
window.addEventListener('popstate', event => {
  const id = location.hash.startsWith('#scope/') ? location.hash.slice(7) : null;
  if (id && scopes[id]) openScope(id,false);
  else showOverview(false,event.state?.scroll ?? overviewScroll);
});
// Initial routing runs after the extended diagram renderer is installed.

function drawLoop() {
  if ($('#scope-view').hidden) return;
  const diagram = $('.detail-diagram');
  const agent = $('.detail-diagram .detail-node.agent');
  const followup = $('.detail-followup');
  if (!diagram || !agent || !followup || agent.hidden || followup.hidden) { $('#loop-path')?.removeAttribute('d'); return; }
  const root = diagram.getBoundingClientRect();
  const a = agent.getBoundingClientRect();
  const f = followup.getBoundingClientRect();
  const startX = f.left - root.left;
  const startY = f.top - root.top + f.height / 2;
  const endX = a.left - root.left;
  const endY = a.top - root.top + a.height / 2;
  $('#loop-path').setAttribute('d', `M ${startX} ${startY} H 5 V ${endY} H ${endX}`);
}
window.addEventListener('resize', drawLoop);

function renderPageCopy() {
  const heading = $('.intro h1');
  heading.replaceChildren(document.createTextNode(pageData.title), document.createElement('br'));
  const accent = document.createElement('span'); accent.textContent = pageData.accent; heading.append(accent);
  $('.intro-copy p').textContent = pageData.intro;
  $('.proposal-note').textContent = pageData.note;
  $('.agent-marker h2').textContent = pageData.agentName;
  $('.agent-marker p').textContent = pageData.agentDescription;
  $('.agent-caption').textContent = pageData.agentCaption;
  $('.header-wasel').textContent = pageData.agentName;
  $('.overview-footer p').textContent = pageData.footer;
  $('.overview-footer p+p').textContent = pageData.footerNote;
}
const originalRenderMap = renderMap;
renderMap = function() { originalRenderMap(); document.dispatchEvent(new Event('workflow:render')); };
const originalRenderScope = renderScope;
renderScope = function(id) {
  originalRenderScope(id);
  const config = scopes[id].diagram || {};
  const blocks = {
    trigger: $('.detail-diagram > .detail-node'), agent: $('.detail-diagram > .detail-node.agent'),
    read: $('.investigation-access > .detail-node:first-child'), ask: $('.investigation-access > .detail-node:last-child'),
    action: $('.decision-path:first-child'), wait: $('.decision-path:last-child'),
    resume: $('.detail-followup'), handover: $('.handover')
  };
  for (const [key,element] of Object.entries(blocks)) {
    element.dataset.diagramBlock = key;
    if ((config.hidden || []).includes(key)) element.hidden = true;
    const title = element.querySelector('h3, strong');
    if (title && config.titles?.[key]) title.textContent = config.titles[key];
  }
  for (const selector of ['.investigation-access','.decision-paths']) {
    const group = $(selector); group.hidden = [...group.children].every(e=>e.hidden);
  }
  $('.choice-label').hidden = $('.decision-paths').hidden;
  for (const connector of document.querySelectorAll('.detail-connector')) {
    if (connector.previousElementSibling?.hidden || connector.nextElementSibling?.hidden) connector.hidden = true;
  }
  const extras = document.createElement('div'); extras.className = 'custom-capabilities';
  for (const node of config.extra || []) {
    const element = document.createElement('div'); element.className = 'detail-node' + (node.tone === 'agent' ? ' agent' : '');
    element.dataset.extraNode = node.id;
    const title=document.createElement('h3'); title.textContent=node.title;
    const body=document.createElement('p'); body.textContent=node.body;
    element.append(title,body); extras.append(element);
  }
  $('.decision-paths').before(extras);
  document.dispatchEvent(new Event('workflow:render'));
};
renderPageCopy();
window.workflowApp = {
  openScope: (id,pushHistory=false) => openScope(id,pushHistory),
  getModel: () => structuredClone(window.WASEL_WORKFLOW),
  getCurrentScope: () => $('#scope-view').hidden ? null : currentScope,
  render: () => {renderPageCopy();renderMap();if (!$('#scope-view').hidden && scopes[currentScope]) {renderScope(currentScope);requestAnimationFrame(drawLoop);}},
  applyModel: model => {
    window.WorkflowModel.validate(model);
    window.WASEL_WORKFLOW=structuredClone(model); scopes=window.WASEL_WORKFLOW.scopes; stages=window.WASEL_WORKFLOW.stages;pageData=window.WASEL_WORKFLOW.page;
    if(currentScope && !scopes[currentScope]) {currentScope=null;selectedScope=null;$('#scope-tab').hidden=true;showOverview(false,0);}
    renderPageCopy();renderMap();
    if(!$('#scope-view').hidden && currentScope) {renderScope(currentScope);$('#scope-tab').textContent=scopes[currentScope].short;requestAnimationFrame(drawLoop);}
  }
};

if (location.hash.startsWith('#scope/') && scopes[location.hash.slice(7)]) openScope(location.hash.slice(7),false);
else history.replaceState({view:'overview',scroll:0},'',location.href);
