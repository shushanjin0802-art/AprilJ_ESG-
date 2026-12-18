const main = document.querySelector('main')
const repo = 'https://github.com/shushanjin0802-art/AprilJ_ESG-'
const tree = repo+'/tree/research/april-lab/'
const number = n => Number.isFinite(n) ? n.toLocaleString('en-GB',{maximumFractionDigits:2}) : 'Unavailable'
const byId = id => document.getElementById(id)
let data, cases

// Original vector landscape with a layered ridge line and offshore turbines.
function landscape(){
  const turbine = (x,y,s,a)=>`<g transform="translate(${x} ${y}) scale(${s})" fill="#326557">
    <path d="M-2 0L-5 188H5L2 0Z"/>
    <g transform="rotate(${a})">${[0,120,240].map(r=>`<path transform="rotate(${r})" d="M0 0Q-12 -23 0 -134Q4 -88 2 0Z"/>`).join('')}</g>
    <circle r="5"/></g>`
  return `<svg viewBox="0 0 720 510" preserveAspectRatio="xMaxYMax meet" aria-hidden="true">
  <defs><linearGradient id="fade"><stop stop-color="#e5eee6"/><stop offset=".45" stop-color="#e5eee6" stop-opacity="0"/></linearGradient></defs>
  <circle cx="495" cy="210" r="127" fill="#efd5a2"/>
  <path fill="#bdd5c8" d="M0 360Q157 350 280 300T490 290Q624 244 720 248V510H0Z"/>
  <path fill="#83ac99" d="M0 409Q215 301 367 333T720 278V510H0Z"/>
  ${turbine(247,267,.58,21)}${turbine(614,222,.78,41)}${turbine(424,176,1.15,-14)}
  <path fill="#417b6b" d="M0 397Q146 335 362 379T720 332V510H0Z"/>
  <path fill="#144f43" d="M0 442Q220 382 394 421T720 380V510H0Z"/>
  ${Array.from({length:26},(_,i)=>`<path d="M0 ${425+i*5} Q220 ${361+i*4} 394 ${405+i*4}T720 ${365+i*7}" stroke="#c6d9bb" opacity=".54" fill="none"/>`).join('')}
  <path fill="url(#fade)" d="M0 0H720V510H0Z"/></svg>`
}

function projects(){
  return `<section class="wrap"><div class="eyebrow">Research index</div><h2>Research projects</h2><div class="grid">${cases.map((c,i)=>`
  <a class="card" href="#${c.id}"><div class="row"><span class="eyebrow">0${i+1} / ${c.label.split(' · ')[0]}</span><span class="arrow">→</span></div>
  <h3>${c.title}</h3><p>${c.question}</p><small>In development</small></a>`).join('')}</div></section>`
}
function home(){
  return `<div class="hero">${landscape()}<div class="wrap">
  <div class="eyebrow">April Jin &nbsp; / &nbsp; Finance & Sustainability Analyst</div>
  <h1>Sustainable Finance<br>& ESG Research Lab</h1>
  <p>Financial due diligence, ESG analytics and climate risk through the lens of European energy companies.</p>
  <div class="actions"><a class="button" href="#rwe">Explore the RWE case →</a><a class="textlink" href="#projects">All research →</a></div>
  </div></div>${projects()}`
}

function bars(entries, caption){
  const max = Math.max(1,...entries.map(([,v])=>Math.abs(v)))
  const signed = entries.some(([,v])=>v<0)
  return `<figure>${entries.map(([label,value])=>{
    const width=Math.abs(value)/max*(signed?50:100)
    return `<div class="bar"><span>${label}</span><div class="track"><i class="${value<0?'neg':''}" style="left:${signed?50-(value<0?width:0):0}%;width:${width}%"></i></div><b>${number(value)}</b></div>`
  }).join('')}<figcaption>${caption}</figcaption></figure>`
}
function pick(labels,render){
  byId('controls').innerHTML=`<label>View &nbsp;<select>${labels.map(l=>`<option>${l}</option>`).join('')}</select></label>`
  const select=document.querySelector('select')
  select.onchange=()=>byId('result').innerHTML=render(select.selectedIndex)
  select.onchange()
}
function sliders(fields,render){
  byId('controls').innerHTML='<div class="controls">'+fields.map(([label,max,v,min=0])=>
    `<label>${label} &nbsp; <output></output><input type="range" min="${min}" max="${max}" value="${v}"></label>`).join('')+'</div>'
  const inputs=[...document.querySelectorAll('input')]
  function update(){
    inputs.forEach(x=>x.previousElementSibling.value=x.value)
    byId('result').innerHTML=render(inputs.map(x=>+x.value))
  }
  inputs.forEach(x=>x.oninput=update)
  update()
}
function chart(id){
  const annual=values=>data.years.map((y,i)=>['FY'+y,values[i]])
  if(id==='rwe') pick(['Adjusted EBITDA bridge','Growth',...Object.keys(data.metrics)],i=>{
    if(!i)return bars(Object.entries(data.bridge),'RWE core · FY2025 less FY2024 · €m · adjusted-ebitda rows 7–11. Total change €m '+number(Object.values(data.bridge).reduce((a,b)=>a+b)))
    if(i===1)return bars([['Group sales',data.growth.revenue],['Adj. EBITDA',data.growth.adj_ebitda],['Group CFO',data.growth.cfo]],'RWE · FY2025 vs FY2024 · % · Annual Report Tables')
    return bars(annual(Object.values(data.metrics)[i-2]),'RWE · Annual Report Tables · '+Object.keys(data.metrics)[i-2])
  })
  if(id==='carbon') pick(['Scope 1 intensity','Scope 1 + 2 market','Scope 1 change'],i=>
    bars(data.peers.filter(r=>i!==2||r.delta!==null).map(r=>[r.company+' '+r.year,r[['direct','combined','delta'][i]]]),
    'RWE p.114 & Enel p.147 · '+(i===2?'annual change in MtCO₂e':'tCO₂e / €m sales')))
  if(id==='risk') {
    byId('intro').textContent=`EEA stationary installations, 2005–25 · ${data.ets_change}% emissions change. Illustrative annual base below: €1,000m sales and €700m cash costs.`
    sliders([['Price increase €/t',250,50],['Covered Mt',10,4],['Free allowances m',10,1],['Hedged %',100,20],['Pass-through %',100,40],['Sales growth %',30,0,-30],['Cost growth %',30,0,-30],['Extra capex €m',500,50],['Abatement %',100,10]],
      v=>bars(Object.entries(stress(v)),'Illustrative annual changes · €m · user assumptions')+
      bars([0,50,100].map(p=>['€'+p+'/t',stress([p,...v.slice(1)]).EBITDA]),'EBITDA sensitivity · €m change at alternative shocks'))
  }
  if(id==='portfolio')sliders([['RWE weight %',100,50]],([w])=>{
    const rows=data.peers.filter(r=>r.year===2025), p=portfolio(rows,w)
    return `<p>Enel ${100-w}% · Concentration ${number(p.concentration)}</p>`+
    bars([['Selected',p.WACI],['Equal weight',portfolio(rows,50).WACI]],'Illustrative WACI · tCO₂e / €m · FY2025 · RWE & Enel reports')
  })
  if(id==='reporting')pick(data.years,i=>`<h3>${data.gaps[i]?'Review required':'Agrees at reported precision'}</h3><p>FY${data.years[i]} · Difference ${number(data.gaps[i])} MtCO₂e · RWE pp. 114–115</p>`)
  if(id==='data')pick(data.sources.map(r=>r.provider+' · '+r.dataset),i=>{
    const r=data.sources[i]
    return `<p>${r.reporting_boundary} · ${r.original_unit} · ${r.source_page}</p><p>${r.reporting_year} · Retrieved ${r.retrieved_at} · ${r.verification_status}</p><details open><summary>SHA-256</summary>${r.checksum}</details>`
  })
}
function study(c){
  const folder='projects/0'+(cases.indexOf(c)+1)+'_'+c.id
  return `<article class="wrap"><a class="back" href="#projects">← Research projects</a>
    <h1>${c.title}</h1><div class="eyebrow">${c.label} · In development · 18 Dec 2026</div>
    <p class="lead">${c.question}</p><p>${c.context}</p>
    <div class="panel"><div class="eyebrow">${['portfolio','risk'].includes(c.id)?'Illustrative scenario':'Source review'} · ${c.label}</div>
    <p id="intro"></p><div id="controls"></div><div id="result" aria-live="polite"></div></div>
    <div class="split"><div><h3>What the evidence shows</h3><p>${c.finding}</p><h3>Financial implications</h3><p>${c.implication}</p><h3>Limitations</h3><p>${c.limit}</p></div>
    <div><h3>Method</h3><p>${c.method}</p><h3>Sources & materials</h3>
    <ul>${data.sources.filter(r=>c.sources.includes(r.source_id)).map(r=>`<li><a href="${r.source_url}">${r.provider} · ${r.dataset}</a> — ${r.source_page}</li>`).join('')}</ul>
    <a href="research.json" download>Derived data →</a> · <a href="${tree+folder}">Study guide</a> · <a href="${tree}src">Code</a>
    <p class="note">${c.skills}</p><p class="note">April’s study topic. AI-assisted implementation and draft interpretation. Calculations are automated. Personal analysis and review are pending.</p></div></div></article>`
}
function render(){
  const id=location.hash.slice(1)
  const c=cases.find(x=>x.id===id)
  const pages={
    about:['About April','April Jin (Shushan Jin) holds a BSc in Accounting & Finance from Bayes Business School, an MSc in Management and the CFA Institute Sustainable Investing Certificate.','Her current focus is financial analysis, due diligence and sustainability reporting. She is developing Excel modelling through the RWE study alongside Python, SQL, Power Query and Power BI. The code illustrates research methods under study.'],
    learning:['Learning & Development','Start with a statement reconciliation. Then trace an emissions figure, change a scenario and test a data import.','<a href="'+tree+'learning">Four levels of practice →</a> · <a href="'+tree+'OPEN_SOURCE.md">Open-source reading list →</a>'],
    contact:['Contact','For research discussions, visit <a href="https://github.com/shushanjin0802-art">April’s GitHub profile →</a>.','<a href="'+repo+'">Browse the research repository →</a>']
  }
  const p=Object.hasOwn(pages,id)&&pages[id]
  main.innerHTML=c?study(c):p?`<article class="wrap"><a class="back" href="#home">← Home</a><h1>${p[0]}</h1><p class="lead">${p[1]}</p><p>${p[2]}</p></article>`:id==='projects'?projects():home()
  if(c) chart(id)
  document.title=(c?.title||p?.[0]||'Sustainable Finance & ESG Research Lab')+' — April Jin'
  main.focus({preventScroll:true})
  window.scrollTo(0,0)
}
Promise.all(['research','cases'].map(name=>fetch(name+'.json').then(r=>r.json()))).then(values=>{
  ;[data,cases]=values
  render()
  window.onhashchange=render
}).catch(()=>main.innerHTML='<p class="wrap">Research unavailable. Check the data files and serve the site over HTTP.</p>')
