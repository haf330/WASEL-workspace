
// Additive rollout layer: the existing workflow model, renderer and editor stay authoritative.
(() => {
  'use strict';
  const PHASE_MAP = Object.freeze({intake:1,data:1,routing:1,delay:1,cancel:1,pickup_req:2,pickup:2,handoff:2,transfer:2,dispatch:2,recipient_prep:2,returns:2});
  const TARGETS = [
    {id:'intake',stage:'01',label:'WhatsApp Order Intake',row:'order-entry'},
    {id:'data',stage:'02',label:'Order Data & OCR Completion',row:'record-check'},
    {id:'routing',stage:'02',label:'Smart Zone & Branch Routing',row:'sort-zone'},
    {id:'delay',stage:'05',label:'Delay Resolution & 72h SLA',row:'delay-coordination'},
    {id:'cancel',stage:'06',label:'Merchant Cancel Approval Loop',row:'cancel-approval'},
    {id:'pickup_req',stage:'01',label:'WhatsApp Pickup Requests',row:'pickup-request',optional:true},
    {id:'pickup',stage:'01',label:'Pickup Request & Issue Follow-up',row:'collection'},
    {id:'handoff',stage:'02',label:'Warehouse Handoff Evidence',row:'first-receipt'},
    {id:'transfer',stage:'02',label:'Inter-Branch Transfer Audit',row:'branch-transfer'},
    {id:'dispatch',stage:'03',label:'Morning Dispatch Blocker Check',row:'branch-plan'},
    {id:'recipient_prep',stage:'03',label:'Recipient GPS Pin & COD Prep',row:'driver-holder'},
    {id:'returns',stage:'06',label:'Return-to-Merchant Tracking',row:'returned'}
  ];
  const BANNERS = {
    '1':'Focus: High-ROI, deeply agentic workflows requiring zero physical changes on the warehouse floor. WASEL connects Official CS WhatsApp + Talabetak Order/Status APIs to automate Order Intake, Zone Routing, Delay Coordination (72h SLA), and Merchant Cancel Approvals.',
    '2':'Extension: Builds directly on top of the Phase 1 Brain. Extends WASEL into physical warehouse handoffs, inter-branch transfer manifests, morning route dispatch blockers, proactive recipient GPS pin collection, and merchant return receipts.',
    'all':'Full workflow: See both rollout phases in context. Follow every Talabetak step below, or select an operation here to inspect its WASEL scope.'
  };
  const dashboard=document.querySelector('.phase-dashboard');
  if(!dashboard)return;
  const architecture=dashboard.querySelector('.phase-architecture');
  const svg=dashboard.querySelector('.architecture-wires');
  const groups=dashboard.querySelector('.architecture-target-groups');
  const phaseOf=id=>PHASE_MAP[id]||2;
  let mode='1',drawFrame=0;
  function phaseText(phase){return phase===1?(mode==='2'?'Phase 1 Foundation':'Phase 1 · Core Agentic'):(mode==='1'?'Phase 2 · Later':'Phase 2 · Extension');}
  function badge(phase){const el=document.createElement('span');el.className='phase-badge';el.dataset.phase=String(phase);el.textContent=phaseText(phase);return el;}
  function updateBadges(){
    document.querySelectorAll('#flow-map .scope-link[data-scope]').forEach(button=>{
      const phase=phaseOf(button.dataset.scope);button.dataset.rolloutPhase=String(phase);
      let label=button.querySelector('.phase-badge');if(!label){label=badge(phase);button.append(label);}label.dataset.phase=String(phase);label.textContent=phaseText(phase);
    });
    const header=document.querySelector('.scope-header');
    const id=window.workflowApp.getCurrentScope();
    if(header&&id){let label=header.querySelector(':scope > .phase-badge');if(!label){label=badge(phaseOf(id));header.append(label);}label.dataset.phase=String(phaseOf(id));label.textContent=phaseText(phaseOf(id));}
  }
  function renderTargets(){
    const model=window.WASEL_WORKFLOW;
    const rows=new Map(model.stages.flatMap(s=>s.rows.map(r=>[r.id,r])));
    const known=new Set(TARGETS.map(t=>t.id));
    const targets=[...TARGETS,...Object.keys(model.scopes).filter(id=>!known.has(id)).map(id=>({id,stage:'',label:model.scopes[id].title}))];
    groups.replaceChildren();
    for(const phase of [1,2]){
      const group=document.createElement('div');group.className='architecture-target-group';group.dataset.targetPhase=String(phase);
      const title=document.createElement('h4');title.className='architecture-group-title';title.dataset.phaseGroupLabel=String(phase);group.append(title);
      for(const target of targets.filter(t=>phaseOf(t.id)===phase)){
        const scope=model.scopes[target.id],row=rows.get(target.row);
        if(!scope&&(!row||target.optional))continue;
        const button=document.createElement('button');button.type='button';button.className='arch-target';button.dataset.nodePhase=String(phase);
        if(scope){button.dataset.scope=target.id;button.setAttribute('aria-controls','scope-view');button.setAttribute('aria-label','Open rollout scope: '+scope.title);}
        else{button.dataset.architectureJump=target.row;button.setAttribute('aria-label','Go to workflow step: '+row.title);}
        const number=document.createElement('span');number.className='target-stage';number.textContent=target.stage;
        const label=document.createElement('span');label.className='target-label';label.textContent=target.label;
        const arrow=document.createElement('span');arrow.className='target-arrow';arrow.setAttribute('aria-hidden','true');button.append(number,label,arrow);group.append(button);
      }
      if(group.children.length>1)groups.append(group);
    }
    updateGroupTitles();scheduleDraw();
  }
  function updateGroupTitles(){
    dashboard.querySelectorAll('[data-phase-group-label]').forEach(el=>{el.textContent=el.dataset.phaseGroupLabel==='1'?(mode==='2'?'Phase 1 Foundation':'Phase 1 · Core Targets'):(mode==='1'?'Phase 2 Extension · Preview':'Phase 2 Extension');});
  }
  function setMode(next){
    if(!Object.hasOwn(BANNERS,next))return;
    mode=next;dashboard.dataset.phaseMode=mode;
    document.body.classList.remove('rollout-mode-1','rollout-mode-2','rollout-mode-all');document.body.classList.add('rollout-mode-'+mode);
    dashboard.querySelectorAll('[data-phase-mode-button]').forEach(button=>{const active=button.dataset.phaseModeButton===mode;button.setAttribute('aria-selected',String(active));button.tabIndex=active?0:-1;});
    dashboard.querySelector('[role=tabpanel]').setAttribute('aria-labelledby','phase-mode-'+mode);
    dashboard.querySelector('.phase-banner').textContent=BANNERS[mode];
    updateGroupTitles();updateBadges();scheduleDraw();
  }
  function scheduleDraw(){if(drawFrame)cancelAnimationFrame(drawFrame);drawFrame=requestAnimationFrame(drawConnections);}
  function drawConnections(){
    drawFrame=0;
    if(document.querySelector('#overview').hidden)return;
    const frame=architecture.getBoundingClientRect();if(!frame.width||!frame.height)return;
    const core=architecture.querySelector('.architecture-core').getBoundingClientRect();
    const input=architecture.querySelector('.architecture-inputs').getBoundingClientRect();
    const horizontal=core.left>=input.right-1;
    const x=n=>Math.round((n-frame.left)*10)/10,y=n=>Math.round((n-frame.top)*10)/10;
    const lines=[];
    function add(path,phase){const el=document.createElementNS('http://www.w3.org/2000/svg','path');el.setAttribute('d',path);el.dataset.wirePhase=String(phase);lines.push(el);}
    const channels=[...architecture.querySelectorAll('[data-channel]')];
    channels.forEach((el,i)=>{
      const r=el.getBoundingClientRect(),phase=Number(el.dataset.nodePhase);
      if(horizontal){const sx=x(r.right),sy=y(r.top+r.height/2),ex=x(core.left),ey=y(core.top+core.height*(i+1)/(channels.length+1)),mid=(sx+ex)/2;add(`M ${sx} ${sy} C ${mid} ${sy}, ${mid} ${ey}, ${ex} ${ey}`,phase);}
      else{const left=i%2===0,sx=x(left?r.left:r.right),sy=y(r.top+r.height/2),rail=left?6:frame.width-6,ex=x(core.left+core.width*(left?.28:.72)),ey=y(core.top);add(`M ${sx} ${sy} H ${rail} V ${ey-16} H ${ex} V ${ey}`,phase);}
    });
    const targets=[...architecture.querySelectorAll('.arch-target')];
    targets.forEach((el,i)=>{
      const r=el.getBoundingClientRect(),phase=Number(el.dataset.nodePhase);
      if(horizontal){const sx=x(core.right),sy=y(core.top+core.height*(i+1)/(targets.length+1)),ex=x(r.left),ey=y(r.top+r.height/2),mid=(sx+ex)/2;add(`M ${sx} ${sy} C ${mid} ${sy}, ${mid} ${ey}, ${ex} ${ey}`,phase);}
      else{const left=phase===1,sx=x(core.left+core.width*(left?.28:.72)),sy=y(core.bottom),rail=left?6:frame.width-6,ex=x(left?r.left:r.right),ey=y(r.top+r.height/2);add(`M ${sx} ${sy} V ${sy+16} H ${rail} V ${ey} H ${ex}`,phase);}
    });
    svg.setAttribute('viewBox',`0 0 ${frame.width} ${frame.height}`);svg.replaceChildren(...lines);
  }
  dashboard.querySelector('.phase-switcher').addEventListener('click',event=>{const button=event.target.closest('[data-phase-mode-button]');if(button)setMode(button.dataset.phaseModeButton);});
  dashboard.querySelector('.phase-switcher').addEventListener('keydown',event=>{
    if(!['ArrowLeft','ArrowRight','Home','End'].includes(event.key))return;
    const buttons=[...dashboard.querySelectorAll('[data-phase-mode-button]')];const index=buttons.indexOf(event.target);if(index<0)return;
    event.preventDefault();const next=event.key==='Home'?0:event.key==='End'?buttons.length-1:(index+(event.key==='ArrowRight'?1:-1)+buttons.length)%buttons.length;
    setMode(buttons[next].dataset.phaseModeButton);buttons[next].focus();
  });
  dashboard.addEventListener('click',event=>{const button=event.target.closest('[data-architecture-jump]');if(!button)return;const target=document.getElementById(button.dataset.architectureJump);if(!target)return;jumpTo(button.dataset.architectureJump);const heading=target.querySelector('h3');if(heading){heading.tabIndex=-1;heading.focus({preventScroll:true});}});
  document.addEventListener('workflow:render',()=>{renderTargets();updateBadges();});
  window.addEventListener('resize',scheduleDraw);
  window.addEventListener('beforeprint',drawConnections);window.addEventListener('afterprint',scheduleDraw);
  if(typeof ResizeObserver!=='undefined')new ResizeObserver(scheduleDraw).observe(architecture);
  new MutationObserver(scheduleDraw).observe(document.querySelector('#overview'),{attributes:true,attributeFilter:['hidden']});
  renderTargets();setMode('1');
})();
