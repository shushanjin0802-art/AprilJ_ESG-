function bounded(value, min, max) {
  if (!Number.isFinite(value) || value < min || value > max) throw RangeError('Outside model bounds')
  return value
}

function stress([price, volume, free, hedge, pass, growth, costs, capex, reduction]) {
  bounded(price, 0, 250)
  bounded(volume, 0, 10)
  bounded(free, 0, 10)
  for (const rate of [hedge, pass, reduction]) bounded(rate, 0, 100)
  for (const rate of [growth, costs]) bounded(rate, -30, 30)
  bounded(capex, 0, 500)
  // Hypothetical EUR m business. Price is an incremental shock on exposed tonnes.
  const tonnes = Math.max(0, volume * (1 - reduction/100) - free)
  const burden = tonnes * price * (1 - hedge/100)
  const sales = 1000 * growth/100 + burden * pass/100
  const earnings = sales - 700 * costs/100 - burden
  return {Revenue:sales, EBITDA:earnings, EBIT:earnings, 'Cash proxy':earnings - capex}
}

function portfolio(rows, percent) {
  const w = bounded(percent, 0, 100)/100
  const companies = ['RWE','Enel'].map(name => rows.filter(r=>r.company===name))
  if (companies.some(a => a.length!==1 || !Number.isFinite(a[0].combined))) throw Error('Missing or duplicate issuer')
  return {WACI:w*companies[0][0].combined + (1-w)*companies[1][0].combined,
    concentration:w*w+(1-w)**2}
}

if (typeof module !== 'undefined') module.exports = {stress,portfolio}
