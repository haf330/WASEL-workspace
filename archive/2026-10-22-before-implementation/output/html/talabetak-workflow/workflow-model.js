'use strict';
window.WorkflowModel = (() => {
  const scalarFields=['title','short','location','description','trigger','question','inspect','ask','action','wait','escalate','example','confirm'];
  const arrayFields=['read','contacts','writes','notAllowed'];
  const pageFields=['title','accent','intro','note','agentName','agentDescription','agentCaption','footer','footerNote'];
  const blockKeys=['trigger','agent','read','ask','action','wait','resume','handover'];
  const safeId=id=>typeof id==='string' && /^[a-z][a-z0-9_-]{0,99}$/.test(id) && !['__proto__','prototype','constructor'].includes(id);
  function assert(condition,message){if(!condition)throw new Error(message);}
  function text(value,label,required=false){assert(typeof value==='string' && value.length<=20000,`${label} must be text under 20,000 characters.`);if(required)assert(value.trim(),`${label} is required.`);}
  function validate(model){
    assert(model && typeof model==='object' && model.schemaVersion===1,'This is not a supported workflow file.');
    assert(JSON.stringify(model).length<2000000,'The workflow is too large.');
    function safeKeys(value){if(value&&typeof value==='object')for(const [key,child]of Object.entries(value)){assert(!['__proto__','prototype','constructor'].includes(key),'The workflow contains an unsupported property.');safeKeys(child);}}
    safeKeys(model);text(model.revision,'Project version',true);
    assert(Array.isArray(model.stages) && model.stages.length<=100,'Use at most 100 stages.');
    assert(model.scopes && typeof model.scopes==='object' && !Array.isArray(model.scopes),'Scopes are missing.');
    assert(Object.keys(model.scopes).length<=300,'Use at most 300 scopes.');
    assert(model.page && typeof model.page==='object','Page text is missing.');
    for(const key of pageFields)text(model.page[key],`Page ${key}`);
    const ids=new Set();
    function identity(id){assert(safeId(id)&&!ids.has(id),'Stage and step identifiers must be unique.');ids.add(id);}
    for(const [id,scope] of Object.entries(model.scopes)){
      assert(safeId(id),'A scope identifier is invalid.');
      assert(scope && typeof scope==='object','A scope is invalid.');
      for(const key of scalarFields)text(scope[key],`Scope ${key}`,key==='title'||key==='short');
      assert(['pending','discussed'].includes(scope.status),'Choose a valid scope status.');
      for(const key of arrayFields){assert(Array.isArray(scope[key])&&scope[key].length<=100,`Scope ${key} must be a list.`);scope[key].forEach(v=>text(v,key));}
      if(scope.diagram){
        assert(Array.isArray(scope.diagram.hidden||[])&&(scope.diagram.hidden||[]).every(k=>blockKeys.includes(k)),'A diagram element is invalid.');
        for(const [key,value] of Object.entries(scope.diagram.titles||{})){assert(blockKeys.includes(key),'A diagram title is invalid.');text(value,'Diagram title');}
        assert(Array.isArray(scope.diagram.extra||[])&&(scope.diagram.extra||[]).length<=50,'Use at most 50 added diagram elements.');
        const extraIds=new Set();
        for(const node of scope.diagram.extra||[]){assert(safeId(node.id)&&!extraIds.has(node.id),'Diagram identifiers must be unique.');extraIds.add(node.id);text(node.title,'Diagram title',true);text(node.body,'Diagram text');assert(['neutral','agent'].includes(node.tone),'Choose a valid diagram style.');}
      }
    }
    for(const stage of model.stages){
      identity(stage.id);text(stage.title,'Stage title',true);text(stage.caption||'','Stage description');text(stage.rule||'','Operating rule');
      assert(Array.isArray(stage.rows)&&stage.rows.length<=200,'Use at most 200 steps per stage.');
      for(const row of stage.rows){identity(row.id);text(row.title,'Step title',true);text(row.role,'Role');text(row.body,'Step description');text(row.conditional||'','Condition');text(row.returnText||'','Return label');
        if(Object.hasOwn(row,'notes'))text(row.notes,'Meeting notes');
        if(row.scope)assert(Object.hasOwn(model.scopes,row.scope),'A step connects to a missing scope.');
        if(row.fork){assert(Array.isArray(row.fork)&&row.fork.length<=12,'Use at most 12 paths per decision.');for(const branch of row.fork){text(branch.title,'Path title',true);text(branch.body||'','Path description');text(branch.linkText||'','Path link label');}}
      }
    }
    for(const stage of model.stages)for(const row of stage.rows){
      if(row.returnTo)assert(ids.has(row.returnTo),'A return link points to a missing step or stage.');
      for(const path of row.fork||[])if(path.link)assert(ids.has(path.link),'A decision path points to a missing step or stage.');
    }
    return model;
  }
  function newId(prefix='item'){return prefix+'-'+crypto.randomUUID().slice(0,8);}
  function unlink(model,removed){for(const stage of model.stages)for(const row of stage.rows){if(removed.has(row.returnTo)){delete row.returnTo;delete row.returnText;}for(const branch of row.fork||[])if(removed.has(branch.link)){delete branch.link;delete branch.linkText;}}}
  return {validate,scalarFields,arrayFields,pageFields,blockKeys,newId,unlink};
})();
