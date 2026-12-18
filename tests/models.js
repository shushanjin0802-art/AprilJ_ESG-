const assert = require('node:assert/strict')
const {portfolio,stress}=require('../docs/models')
const rows=require('../docs/research.json').peers.filter(r=>r.year===2025)
const base=[100,5,1,50,25,10,10,20,0]
assert.deepEqual(stress(base),{Revenue:150,EBITDA:-120,EBIT:-120,'Cash proxy':-140})
for (const index of [3,4,8]) {
  const values=base.slice()
  values[index]=100
  assert.equal(stress(values).EBITDA,30)
}
assert.equal(stress([50,1,2,0,0,0,0,0,0]).EBITDA,0)
for (let i=0;i<base.length;i++) assert.throws(()=>stress(base.map((v,j)=>i===j?999:v)))
assert.equal(portfolio(rows,50).concentration,.5)
assert.equal(portfolio(rows,100).WACI,rows.find(r=>r.company==='RWE').combined)
assert.equal(portfolio(rows,0).WACI,rows.find(r=>r.company==='Enel').combined)
for (const w of [-1,101,NaN,null]) assert.throws(()=>portfolio(rows,w))
assert.throws(()=>portfolio(rows.slice(1),50))
assert.throws(()=>portfolio(rows.concat(rows),50))
