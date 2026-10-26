'use strict';
(() => {
  const app=window.workflowApp, modelTools=window.WorkflowModel;
  const esc=value=>String(value??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const baseDocument=document.documentElement.cloneNode(true);
  const storageKey='wasel-workflow-draft-v1:'+location.pathname;
  const state={editing:false,undo:[],redo:[],dirty:false,projectRevision:app.getModel().revision,canSave:false,saving:false,conflict:null,generation:0};
  let dialogReturnFocus=null;
  const top=document.createElement('div');top.className='editor-top-actions';
  top.innerHTML='<span class="save-indicator" role="status" aria-live="polite">Project version</span><button type="button" class="editor-button" id="edit-toggle" aria-pressed="false" aria-label="Edit workflow"><span class="edit-long">Edit workflow</span><span class="edit-short">Edit</span></button>';
  document.querySelector('.header-inner').append(top);
  const toolbar=document.createElement('section');toolbar.className='editor-toolbar';toolbar.hidden=true;toolbar.setAttribute('aria-label','Workflow editing tools');
  toolbar.innerHTML='<p class="editor-help">Edit a stage, step or scope with its controls. Changes are saved as a browser draft.</p><button type="button" class="editor-button primary" data-global="save">Save to project</button><button type="button" class="editor-button" data-global="undo">Undo</button><button type="button" class="editor-button" data-global="redo">Redo</button><button type="button" class="editor-button" data-global="stage">Add stage</button><button type="button" class="editor-button" data-global="page">Page text</button><button type="button" class="editor-button" data-global="scopes">Manage scopes</button><button type="button" class="editor-button" data-global="html">Download HTML</button><button type="button" class="editor-button" data-global="json">Export backup</button><button type="button" class="editor-button" data-global="import">Import backup</button><p class="editor-status" role="status" aria-live="polite"></p>';
  document.getElementById('main-content').prepend(toolbar);
  const dialog=document.createElement('dialog');dialog.className='editor-dialog';dialog.setAttribute('aria-labelledby','editor-dialog-title');document.body.append(dialog);
  const upload=document.createElement('input');upload.type='file';upload.accept='.json,application/json';upload.className='editor-file-input';document.body.append(upload);
  const notesFeedback=document.createElement('p');notesFeedback.className='notes-feedback';notesFeedback.setAttribute('role','status');notesFeedback.hidden=true;document.body.append(notesFeedback);
  let notesFeedbackTimer;
  function notifyNotes(message){clearTimeout(notesFeedbackTimer);notesFeedback.textContent=message;notesFeedback.hidden=false;notesFeedbackTimer=setTimeout(()=>{notesFeedback.hidden=true;},7000);}
  const status=(message,error=false)=>{const line=toolbar.querySelector('.editor-status');line.textContent=message;line.classList.toggle('editor-error',error);};
  const copy=()=>app.getModel();
  const locate=(model,id)=>{for(const stage of model.stages){const index=stage.rows.findIndex(r=>r.id===id);if(index>=0)return{stage,row:stage.rows[index],index};}throw new Error('This step no longer exists.');};
  const buttons=(items)=>items.map(([label,action,id,disabled=false,danger=false])=>`<button type="button" class="edit-control ${danger?'danger':''}" data-edit-action="${action}" data-id="${esc(id)}" ${disabled?'disabled':''}>${esc(label)}</button>`).join('');
  function updateToolbar(){
    toolbar.querySelector('[data-global="undo"]').disabled=!state.undo.length;
    toolbar.querySelector('[data-global="redo"]').disabled=!state.redo.length;
    const save=toolbar.querySelector('[data-global="save"]');save.disabled=!state.canSave||state.saving||!state.dirty;save.textContent=state.saving?'Saving…':'Save to project';
    top.querySelector('.save-indicator').textContent=state.dirty?'Browser draft':'Project version';
  }
  function persist(){
    try{localStorage.setItem(storageKey,JSON.stringify({baseRevision:state.projectRevision,savedAt:new Date().toISOString(),model:copy()}));status(state.canSave?'Draft saved in this browser. Save to project to update the file.':'Draft saved in this browser. Download HTML to keep a portable copy.');}
    catch{status('Browser draft could not be saved. Download HTML or save to project before closing.',true);}
  }
  function commit(change){
    const before=copy(),after=structuredClone(before);change(after);modelTools.validate(after);
    after.stages.forEach((s,i)=>s.number=String(i+1).padStart(2,'0'));
    state.undo.push(before);if(state.undo.length>50)state.undo.shift();state.redo=[];
    app.applyModel(after);state.generation++;state.dirty=true;persist();updateToolbar();decorate();
  }
  function restore(direction){
    const from=state[direction],to=state[direction==='undo'?'redo':'undo'];if(!from.length)return;
    to.push(copy());app.applyModel(from.pop());state.generation++;state.dirty=true;persist();updateToolbar();decorate();
  }
  function decorate(){
    document.querySelectorAll('.scope-slot').forEach(e=>{const button=e.querySelector('.scope-link');if(button)e.replaceWith(button);else{const placeholder=document.createElement('div');placeholder.setAttribute('aria-hidden','true');e.replaceWith(placeholder);}});
    document.querySelectorAll('.node-actions,.stage-add,.editor-empty').forEach(e=>e.remove());
    for(const stage of copy().stages)for(const row of stage.rows){
      const node=document.getElementById(row.id)?.querySelector('.flow-node');if(!node)continue;
      let meta=node.querySelector('.step-meta');if(!meta){meta=document.createElement('div');meta.className='step-meta';node.querySelector('.role').before(meta);meta.append(node.querySelector('.role'));}
      let noteButton=meta.querySelector('[data-notes]');if(!noteButton){noteButton=document.createElement('button');noteButton.type='button';noteButton.className='meeting-notes-button';noteButton.dataset.notes=row.id;meta.append(noteButton);}
      const hasNotes=Boolean(row.notes?.trim());noteButton.classList.toggle('has-notes',hasNotes);noteButton.setAttribute('aria-label',`Meeting notes for ${row.title}${hasNotes?' (has notes)':''}`);noteButton.title=hasNotes?'Open your meeting notes':'Add meeting notes';
      noteButton.innerHTML='<svg width="14" height="14" viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M5 2.5h7l3 3v12H5zM12 2.5v4h3M8 10h4M8 13h4" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg><span>Notes</span>'+(hasNotes?'<span class="notes-dot" aria-hidden="true"></span>':'');
    }
    if(!state.editing)return;
    const model=copy();
    model.stages.forEach((stage,stageIndex)=>{
      const section=document.getElementById(stage.id);if(!section)return;
      const controls=document.createElement('div');controls.className='node-actions stage-actions';
      controls.innerHTML=buttons([['Edit stage','stage',stage.id],['Up','stage-up',stage.id,stageIndex===0],['Down','stage-down',stage.id,stageIndex===model.stages.length-1],['Remove','remove-stage',stage.id,false,true]]);section.querySelector('.chapter-heading').after(controls);
      stage.rows.forEach((row,rowIndex)=>{
        const element=document.getElementById(row.id);const actions=document.createElement('div');actions.className='node-actions';
        actions.innerHTML=buttons([['Edit step','row',row.id],['Up','row-up',row.id,rowIndex===0],['Down','row-down',row.id,rowIndex===stage.rows.length-1],['Remove','remove-row',row.id,false,true]]);element.querySelector('.flow-node').append(actions);
        const scope=element.querySelector('.scope-link');
        if(scope){const slot=document.createElement('div');slot.className='scope-slot';scope.replaceWith(slot);slot.append(scope);const controls=document.createElement('div');controls.className='node-actions';controls.innerHTML=buttons([['Edit scope','scope',row.scope],['Disconnect','disconnect',row.id]]);slot.append(controls);}
        else{const slot=document.createElement('div');slot.className='scope-slot empty-slot';slot.innerHTML=buttons([['Connect WASEL','row',row.id]]);element.lastElementChild.replaceWith(slot);}
      });
      const add=document.createElement('div');add.className='stage-add';add.innerHTML=`<button type="button" class="editor-button" data-edit-action="add-row" data-id="${stage.id}">Add step</button>`;
      const rule=section.querySelector('.chapter-rule');if(rule)rule.before(add);else section.append(add);
    });
    if(!model.stages.length){const empty=document.createElement('div');empty.className='editor-empty';empty.textContent='No stages yet. Use Add stage to begin.';document.getElementById('flow-map').append(empty);}
    const id=app.getCurrentScope();if(id){const actions=document.createElement('div');actions.className='node-actions';actions.innerHTML=buttons([['Edit this scope','scope',id]]);document.querySelector('.scope-title-line').append(actions);}
  }
  function closeDialog(){dialog.close();const noteId=dialogReturnFocus?.dataset.notes;const replacement=noteId?document.querySelector(`[data-notes="${noteId}"]`):null;(dialogReturnFocus?.isConnected?dialogReturnFocus:replacement||top.querySelector('#edit-toggle')).focus({preventScroll:true});}
  function showDialog(title,body,onSave,saveLabel='Save changes'){
    dialogReturnFocus=document.activeElement;if(dialog.open)dialog.close();
    dialog.innerHTML=`<div class="dialog-header"><h2 id="editor-dialog-title">${esc(title)}</h2><button type="button" class="dialog-close" data-cancel>Close</button></div><form class="editor-form"><div class="form-content">${body}</div><p class="form-error" role="alert"></p><div class="form-footer"><button type="button" class="editor-button" data-cancel>Cancel</button>${onSave?`<button type="submit" class="editor-button primary">${esc(saveLabel)}</button>`:''}</div></form>`;
    dialog.querySelectorAll('[data-cancel]').forEach(b=>b.addEventListener('click',closeDialog));
    dialog.querySelector('form').addEventListener('submit',event=>{event.preventDefault();try{onSave?.(new FormData(event.target),event.target);closeDialog();}catch(error){dialog.querySelector('.form-error').textContent=error.message;}});
    dialog.showModal();
  }
  function field(name,label,value='',options={}){
    const wide=options.wide?' wide':'';const attrs=`name="${esc(name)}" aria-label="${esc(label)}" ${options.required?'required':''}`;
    let control;if(options.options)control=`<select ${attrs}>${options.options.map(([v,t])=>`<option value="${esc(v)}" ${String(v)===String(value)?'selected':''}>${esc(t)}</option>`).join('')}</select>`;
    else if(options.multiline)control=`<textarea ${attrs} rows="${options.rows||3}" dir="auto">${esc(value)}</textarea>`;
    else control=`<input ${attrs} value="${esc(value)}" dir="auto">`;
    return `<label class="field${wide}"><span>${esc(label)}</span>${control}${options.hint?`<p class="field-hint">${esc(options.hint)}</p>`:''}</label>`;
  }
  function check(name,label,value){return `<label class="check-field"><input type="checkbox" name="${esc(name)}" ${value?'checked':''}>${esc(label)}</label>`;}
  function editNotes(id){
    const row=locate(copy(),id).row;
    showDialog('Meeting notes',`<p class="notes-step-title">${esc(row.title)}</p>${field('notes','Questions and notes',row.notes||'',{multiline:true,rows:7,hint:'Only visible when you open Notes. Clear the text and save to remove a note.'})}`,(data)=>{
      commit(model=>{const target=locate(model,id).row;const value=String(data.get('notes')||'');if(value.trim())target.notes=value;else delete target.notes;});
      if(state.canSave&&!state.saving){saveProject().then(saved=>notifyNotes(saved&&!state.dirty?'Notes saved to the project.':'Notes kept in this browser draft. Use Edit workflow → Save to project to save them to the file.'));}
      else notifyNotes('Notes saved in this browser draft. Use Download HTML in Edit workflow to keep a portable copy.');
    },'Save notes');
  }
  function confirmChange(title,message,action){showDialog(title,`<p class="confirm-copy">${esc(message)} You can undo this change.</p>`,()=>action(),'Remove');}
  function destinations(model){return[['','No jump link'],...model.stages.flatMap(s=>[[s.id,'Stage: '+s.title],...s.rows.map(r=>[r.id,r.title])])];}
  function editStage(id){
    const model=copy(),stage=id?model.stages.find(s=>s.id===id):{title:'',caption:'',rule:'',rows:[]};
    showDialog(id?'Edit stage':'Add stage',`<div class="form-grid">${field('title','Stage title',stage.title,{required:true,wide:true})}${field('caption','Description',stage.caption,{multiline:true,wide:true})}${field('rule','Operating rule',stage.rule,{multiline:true,wide:true})}</div>`,data=>commit(m=>{
      const target=id?m.stages.find(s=>s.id===id):{id:modelTools.newId('stage'),rows:[]};target.title=data.get('title').trim();target.caption=data.get('caption');target.rule=data.get('rule');if(!id)m.stages.push(target);
    }),id?'Save stage':'Add stage');
  }
  function pathRow(path,model){return `<div class="repeat-row" data-path><div class="form-grid">${field('path-title','Path title',path.title,{required:true})}${field('path-link','Jump to',path.link||'',{options:destinations(model)})}${field('path-body','Path description',path.body||'',{multiline:true,wide:true})}${field('path-linkText','Link label',path.linkText||'',{wide:true})}</div><div class="repeat-actions"><button type="button" class="edit-control" data-repeat="up">Up</button><button type="button" class="edit-control" data-repeat="down">Down</button><button type="button" class="edit-control danger" data-repeat="remove">Remove path</button></div></div>`;}
  function wireRepeats(container,selector){container.addEventListener('click',event=>{const button=event.target.closest('[data-repeat]');if(!button)return;const row=button.closest(selector);if(button.dataset.repeat==='remove')row.remove();if(button.dataset.repeat==='up'&&row.previousElementSibling)row.previousElementSibling.before(row);if(button.dataset.repeat==='down'&&row.nextElementSibling)row.nextElementSibling.after(row);});}
  function editRow(id,stageId){
    const model=copy(),found=id?locate(model,id):null;const row=found?.row||{role:'',title:'',body:''};
    const scopeOptions=[['','No WASEL connection'],...Object.entries(model.scopes).map(([key,s])=>[key,s.title]),['__new__','Create a new scope…']];
    const content=`<div class="form-grid">${field('stage','Stage',found?.stage.id||stageId,{options:model.stages.map(s=>[s.id,s.title])})}${field('role','Responsible role',row.role)}${field('title','Step title',row.title,{required:true,wide:true})}${field('body','Description',row.body,{multiline:true,wide:true})}${field('conditional','Condition / only applies when',row.conditional||'',{wide:true})}${field('scope','WASEL connection',row.scope||'',{options:scopeOptions,wide:true})}<div class="field wide" id="new-scope-fields" hidden>${field('new-scope-title','New scope title','')}${field('new-scope-description','Scope purpose','',{multiline:true})}</div>${field('returnTo','Return / continue link',row.returnTo||'',{options:destinations(model)})}${field('returnText','Link label',row.returnText||'')}${check('manual','Manual step',row.manual)}${check('end','End of this path',row.end)}</div><section class="form-section"><h3>Decision paths</h3><div id="path-list">${(row.fork||[]).map(p=>pathRow(p,model)).join('')}</div><button type="button" class="editor-button" id="add-path">Add decision path</button></section>`;
    showDialog(id?'Edit workflow step':'Add workflow step',content,(data,form)=>commit(m=>{
      let target;if(id){const current=locate(m,id);target=current.row;if(current.stage.id!==data.get('stage')){current.stage.rows.splice(current.index,1);m.stages.find(s=>s.id===data.get('stage')).rows.push(target);}}
      else{target={id:modelTools.newId('step')};m.stages.find(s=>s.id===data.get('stage')).rows.push(target);}
      for(const key of ['role','title','body','conditional','returnText'])target[key]=data.get(key)||'';
      target.manual=data.has('manual');target.end=data.has('end');
      if(data.get('returnTo'))target.returnTo=data.get('returnTo');else delete target.returnTo;
      const selected=data.get('scope');
      if(selected==='__new__'){
        const title=data.get('new-scope-title').trim();if(!title)throw new Error('Enter a title for the new scope.');
        const key=modelTools.newId('scope');m.scopes[key]=newScope(title);m.scopes[key].description=data.get('new-scope-description');target.scope=key;
      }else if(selected)target.scope=selected;else delete target.scope;
      target.fork=[...form.querySelectorAll('[data-path]')].map(element=>{const get=name=>element.querySelector(`[name="path-${name}"]`).value;const p={title:get('title').trim(),body:get('body')};if(get('link')){p.link=get('link');p.linkText=get('linkText')||p.title;}return p;});if(!target.fork.length)delete target.fork;
    }),id?'Save step':'Add step');
    const select=dialog.querySelector('[name="scope"]');select.addEventListener('change',()=>{dialog.querySelector('#new-scope-fields').hidden=select.value!=='__new__';});
    dialog.querySelector('#add-path').addEventListener('click',()=>dialog.querySelector('#path-list').insertAdjacentHTML('beforeend',pathRow({title:'',body:''},model)));
    wireRepeats(dialog.querySelector('#path-list'),'[data-path]');
  }
  function newScope(title=''){return{...Object.fromEntries(modelTools.scalarFields.map(k=>[k,''])),...Object.fromEntries(modelTools.arrayFields.map(k=>[k,[]])),title,short:title,status:'pending'};}
  const blockNames={trigger:'Trigger',agent:'WASEL investigation',read:'Read and compare records',ask:'Ask a focused question',action:'Apply a permitted action',wait:'Wait for a useful event',resume:'Refresh and reassess',handover:'Human handover'};
  function extraRow(node){return `<div class="repeat-row" data-extra data-node-id="${esc(node.id)}"><div class="form-grid">${field('extra-title','Element title',node.title,{required:true})}${field('extra-tone','Style',node.tone||'neutral',{options:[['neutral','Neutral information'],['agent','WASEL capability']]})}${field('extra-body','Description',node.body,{multiline:true,wide:true})}</div><div class="repeat-actions"><button type="button" class="edit-control" data-repeat="up">Up</button><button type="button" class="edit-control" data-repeat="down">Down</button><button type="button" class="edit-control danger" data-repeat="remove">Remove element</button></div></div>`;}
  function editScope(id){
    const model=copy(),s=id?model.scopes[id]:newScope(),config=s.diagram||{};
    const labels={description:'Scope purpose',trigger:'Trigger',question:'Question WASEL investigates',inspect:'What it reads and compares',ask:'What it asks',action:'What it can do',wait:'What it waits for',escalate:'When it hands over',example:'Illustrative case',confirm:'What to confirm with Talabetak',location:'Workflow location'};
    const content=`<div class="form-grid">${field('title','Scope title',s.title,{required:true})}${field('short','Tab title',s.short)}${field('status','Discussion status',s.status,{options:[['pending','To review'],['discussed','Discussed']]})}${field('location',labels.location,s.location)}${field('description',labels.description,s.description,{multiline:true,wide:true})}</div><details class="form-section" open><summary>Operating diagram</summary><div class="form-grid">${['trigger','question','inspect','ask','action','wait','escalate'].map(key=>field(key,labels[key],s[key],{multiline:true,wide:true})).join('')}</div></details><details class="form-section"><summary>Diagram elements</summary><p class="field-hint">Show or hide standard elements and change their headings. Added capabilities appear before the action/wait paths.</p>${modelTools.blockKeys.map(key=>`<div class="diagram-item">${check('show-'+key,blockNames[key],!(config.hidden||[]).includes(key))}${field('label-'+key,'Custom heading',config.titles?.[key]||'',{hint:'Leave blank to use the standard heading.'})}</div>`).join('')}<div id="extra-list">${(config.extra||[]).map(extraRow).join('')}</div><button type="button" class="editor-button" id="add-extra">Add diagram element</button></details><details class="form-section"><summary>Access and limits</summary><div class="form-grid">${[['read','Read access'],['contacts','Who it may contact'],['writes','Permitted writes / actions'],['notAllowed','Outside this scope']].map(([key,label])=>field(key,label,s[key].join('\n'),{multiline:true,wide:true,hint:'One item per line.'})).join('')}</div></details><details class="form-section"><summary>Example and open questions</summary><div class="form-grid">${['example','confirm'].map(key=>field(key,labels[key],s[key],{multiline:true,wide:true})).join('')}</div></details>`;
    showDialog(id?'Edit WASEL scope':'Add WASEL scope',content,(data,form)=>commit(m=>{
      const key=id||modelTools.newId('scope'),target=id?m.scopes[id]:newScope();
      for(const field of modelTools.scalarFields)target[field]=data.get(field)||'';target.title=target.title.trim();target.short=target.short.trim()||target.title;target.status=data.get('status');
      for(const field of modelTools.arrayFields)target[field]=String(data.get(field)||'').split(/\r?\n/).map(x=>x.trim()).filter(Boolean);
      target.diagram={hidden:modelTools.blockKeys.filter(k=>!data.has('show-'+k)),titles:Object.fromEntries(modelTools.blockKeys.filter(k=>data.get('label-'+k).trim()).map(k=>[k,data.get('label-'+k).trim()])),extra:[...form.querySelectorAll('[data-extra]')].map(row=>({id:row.dataset.nodeId,title:row.querySelector('[name="extra-title"]').value.trim(),body:row.querySelector('[name="extra-body"]').value,tone:row.querySelector('[name="extra-tone"]').value}))};m.scopes[key]=target;
    }),id?'Save scope':'Add scope');
    dialog.querySelector('#add-extra').addEventListener('click',()=>dialog.querySelector('#extra-list').insertAdjacentHTML('beforeend',extraRow({id:modelTools.newId('node'),title:'',body:'',tone:'agent'})));
    wireRepeats(dialog.querySelector('#extra-list'),'[data-extra]');
  }
  function editPage(){const model=copy(),labels={title:'Main title',accent:'Second title line',intro:'Introduction',note:'Proposal note',agentName:'Agent name',agentDescription:'Agent description',agentCaption:'Agent note',footer:'Source note',footerNote:'Discussion status note'};showDialog('Edit page text',`<div class="form-grid">${modelTools.pageFields.map(key=>field(key,labels[key],model.page[key],{multiline:!['title','accent','agentName'].includes(key),wide:true})).join('')}</div>`,data=>commit(m=>{for(const key of modelTools.pageFields)m.page[key]=data.get(key)||'';}));}
  function scopeLibrary(){
    const model=copy();const content=`<div class="scope-library">${Object.entries(model.scopes).map(([id,s])=>{const count=model.stages.flatMap(s=>s.rows).filter(r=>r.scope===id).length;return `<div class="library-item"><div><p>${esc(s.title)}</p><small>${count?count+' connected step'+(count===1?'':'s'):'Not connected'}</small></div><div class="library-actions">${buttons([['Edit','scope',id],['Remove','remove-scope',id,false,true]])}</div></div>`;}).join('')||'<p>No scopes yet.</p>'}</div><div class="repeat-actions"><button type="button" class="editor-button" data-edit-action="add-scope">Add scope</button></div>`;
    showDialog('Manage WASEL scopes',content,null);
  }
  function action(name,id){
    if(name==='stage')return editStage(id);if(name==='row')return editRow(id);if(name==='add-row')return editRow(null,id);if(name==='scope')return editScope(id);if(name==='add-scope')return editScope();
    if(name==='disconnect')return commit(m=>delete locate(m,id).row.scope);
    if(name==='stage-up'||name==='stage-down')return commit(m=>{const i=m.stages.findIndex(s=>s.id===id),j=i+(name.endsWith('up')?-1:1);if(j>=0&&j<m.stages.length)[m.stages[i],m.stages[j]]=[m.stages[j],m.stages[i]];});
    if(name==='row-up'||name==='row-down')return commit(m=>{const{stage,index}=locate(m,id),j=index+(name.endsWith('up')?-1:1);if(j>=0&&j<stage.rows.length)[stage.rows[index],stage.rows[j]]=[stage.rows[j],stage.rows[index]];});
    if(name==='remove-row')return confirmChange('Remove workflow step?','The step and links pointing to it will be removed. Its WASEL scope stays available in Manage scopes.',()=>commit(m=>{const{stage,index}=locate(m,id);stage.rows.splice(index,1);modelTools.unlink(m,new Set([id]));}));
    if(name==='remove-stage')return confirmChange('Remove stage?','This removes the stage, its steps and links pointing to them. Scope definitions remain available.',()=>commit(m=>{const index=m.stages.findIndex(s=>s.id===id),stage=m.stages[index];m.stages.splice(index,1);modelTools.unlink(m,new Set([stage.id,...stage.rows.map(r=>r.id)]));}));
    if(name==='remove-scope')return confirmChange('Remove WASEL scope?','This removes its details and every connection to it.',()=>commit(m=>{delete m.scopes[id];for(const stage of m.stages)for(const row of stage.rows)if(row.scope===id)delete row.scope;}));
  }
  function download(name,content,type){const url=URL.createObjectURL(new Blob([content],{type}));const a=document.createElement('a');a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),1500);}
  function readInline(name){return document.querySelector(`[data-export-asset="${name}"]`)?.textContent;}
  const assetsPromise=(async()=>{
    const files={style:'workflow.css',editorStyle:'editor.css',model:'workflow-model.js',app:'workflow.js',editor:'editor.js'};
    const assets={};for(const [key,file]of Object.entries(files)){const inline=readInline(key);if(inline){assets[key]=inline;continue;}const response=await fetch(file,{cache:'no-store'});if(!response.ok)throw new Error('Open this workflow through its local web address to download HTML.');assets[key]=await response.text();}
    const image=document.querySelector('.home img');if(image.src.startsWith('data:'))assets.logo=image.src;else{const blob=await(await fetch(image.src)).blob();assets.logo=await new Promise((resolve,reject)=>{const r=new FileReader();r.onload=()=>resolve(r.result);r.onerror=reject;r.readAsDataURL(blob);});}return assets;
  })();assetsPromise.catch(()=>{});
  async function exportHtml(){
    status('Preparing portable HTML…');
    try{const assets=await assetsPromise,html=baseDocument.cloneNode(true);html.querySelectorAll('script,link[rel="stylesheet"],style[data-export-asset]').forEach(e=>e.remove());html.querySelectorAll('.editor-toolbar,.editor-top-actions,.editor-dialog,.editor-file-input').forEach(e=>e.remove());
      html.querySelector('#overview').hidden=false;html.querySelector('#scope-view').hidden=true;html.querySelector('#scope-view').replaceChildren();html.querySelector('#scope-tab').hidden=true;html.querySelector('#overview-tab').setAttribute('aria-selected','true');html.querySelector('.home img').setAttribute('src',assets.logo);html.querySelector('body').classList.remove('edit-mode');
      for(const name of ['style','editorStyle']){const style=document.createElement('style');style.dataset.exportAsset=name;style.textContent=assets[name];html.querySelector('head').append(style);}
      const data='window.WASEL_WORKFLOW = JSON.parse('+JSON.stringify(JSON.stringify(copy())).replace(/</g,'\\u003c')+');';
      for(const [name,source]of [['model',assets.model],['data',data],['app',assets.app],['editor',assets.editor]]){const script=document.createElement('script');script.dataset.exportAsset=name;script.textContent=source.replace(/<\/script/gi,'<\\/script');html.querySelector('body').append(script);}
      download('talabetak-wasel-workflow.html','<!doctype html>\n'+html.outerHTML,'text/html;charset=utf-8');status('Downloaded portable HTML with your current changes.');
    }catch(error){status(error.message||'HTML could not be prepared. Export a backup instead.',true);}
  }
  async function saveProject(){
    if(!state.canSave||state.saving)return false;const submitted=copy(),submittedGeneration=state.generation;state.saving=true;updateToolbar();status('Saving to project…');
    try{const response=await fetch('api/workflow',{method:'POST',headers:{'Content-Type':'application/json','X-WASEL-Editor':'1','If-Match':state.projectRevision},body:JSON.stringify(submitted),signal:AbortSignal.timeout(10000)});const result=await response.json();if(!response.ok)throw new Error(result.error||'Project save failed.');state.projectRevision=result.revision;const model=copy();model.revision=result.revision;const focusedNote=document.activeElement?.dataset.notes;app.applyModel(model);if(focusedNote)document.querySelector(`[data-notes="${focusedNote}"]`)?.focus({preventScroll:true});if(state.generation===submittedGeneration){state.dirty=false;try{localStorage.removeItem(storageKey);}catch{}status('Saved to the project file. A previous version was backed up.');}else{state.dirty=true;persist();status('Earlier changes saved. Newer edits remain in your browser draft; save again to include them.');}}
    catch(error){status(error.name==='TimeoutError'?'Save timed out. Your browser draft is retained; check the project before retrying.':error.message,true);return false;}finally{state.saving=false;updateToolbar();decorate();}
    return true;
  }
  async function detectServer(){if(!['http:','https:'].includes(location.protocol)){status('Use Download HTML for this portable file. Project saving requires the local editor server.');return;}
    try{const response=await fetch('api/editor-status',{cache:'no-store',signal:AbortSignal.timeout(4000)});if(response.ok){const result=await response.json();state.canSave=result.editor===true;if(result.revision!==state.projectRevision)status('The project has changed. Reload before saving, or download your draft.',true);else status(state.dirty?'Browser draft restored. Save to project to update the file.':'Edit mode is ready. Changes first save as a browser draft.');}}
    catch{status('Project saving is unavailable here. Browser drafts and downloads still work.');}updateToolbar();
  }
  function loadDraft(){try{const saved=JSON.parse(localStorage.getItem(storageKey)||'null');if(!saved)return;modelTools.validate(saved.model);if(saved.baseRevision===state.projectRevision){app.applyModel(saved.model);state.dirty=true;status('Browser draft restored.');}else{state.conflict=saved;const note=document.createElement('div');note.className='draft-conflict';note.innerHTML='<p>A browser draft belongs to an earlier project version. Choose whether to load it; the project file will stay unchanged until you save.</p><button type="button" class="editor-button" data-conflict="load">Load earlier draft</button> <button type="button" class="editor-button" data-conflict="discard">Discard draft</button>';toolbar.after(note);note.addEventListener('click',event=>{const action=event.target.dataset.conflict;if(!action)return;if(action==='load'){const before=copy();app.applyModel(state.conflict.model);state.undo.push(before);state.generation++;state.dirty=true;persist();}else localStorage.removeItem(storageKey);note.remove();state.conflict=null;updateToolbar();});}}catch{status('A browser draft could not be read. The project version is displayed.',true);}}
  top.querySelector('#edit-toggle').addEventListener('click',()=>{state.editing=!state.editing;document.body.classList.toggle('edit-mode',state.editing);toolbar.hidden=!state.editing;top.querySelector('#edit-toggle').setAttribute('aria-pressed',String(state.editing));top.querySelector('.edit-long').textContent=state.editing?'Finish editing':'Edit workflow';top.querySelector('.edit-short').textContent=state.editing?'Done':'Edit';decorate();});
  document.addEventListener('workflow:render',decorate);
  document.addEventListener('click',event=>{const button=event.target.closest('[data-notes]');if(!button)return;event.preventDefault();editNotes(button.dataset.notes);});
  document.addEventListener('click',event=>{const button=event.target.closest('[data-edit-action]');if(!button)return;event.preventDefault();event.stopPropagation();try{action(button.dataset.editAction,button.dataset.id);}catch(error){status(error.message,true);}});
  toolbar.addEventListener('click',event=>{const name=event.target.closest('[data-global]')?.dataset.global;if(!name)return;
    if(name==='undo'||name==='redo')restore(name);if(name==='stage')editStage();if(name==='page')editPage();if(name==='scopes')scopeLibrary();if(name==='save')saveProject();if(name==='html')exportHtml();if(name==='json'){download('talabetak-wasel-backup.json',JSON.stringify(copy(),null,2),'application/json');status('Downloaded an editable backup.');}if(name==='import')upload.click();});
  upload.addEventListener('change',async()=>{const file=upload.files[0];upload.value='';if(!file)return;try{if(file.size>2000000)throw new Error('Choose a workflow backup under 2 MB.');const model=JSON.parse(await file.text());modelTools.validate(model);showDialog('Replace the current workflow?',`<p class="confirm-copy">Import ${esc(file.name)}? This replaces the current draft. You can undo the import. The project file changes only when you save.</p>`,()=>commit(m=>{for(const key of Object.keys(m))delete m[key];Object.assign(m,model);}),'Import workflow');}catch(error){status('Backup not imported: '+error.message,true);}});
  dialog.addEventListener('cancel',event=>{event.preventDefault();closeDialog();});
  document.addEventListener('keydown',event=>{if(!state.editing||dialog.open||!event.ctrlKey&&!event.metaKey||event.altKey)return;if(event.target.closest('input,textarea,select,[contenteditable]'))return;if(event.key.toLowerCase()==='z'){event.preventDefault();restore(event.shiftKey?'redo':'undo');}});
  loadDraft();
  const initialScope=location.hash.startsWith('#scope/')?location.hash.slice(7):null;
  if(initialScope&&app.getModel().scopes[initialScope]&&app.getCurrentScope()!==initialScope)app.openScope(initialScope,false);
  decorate();updateToolbar();detectServer();
})();
