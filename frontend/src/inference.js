// The same numeric format as backend/model.py. Leaves already include shrinkage.
export function predict(model, row) {
  let score = model.bias
  for (const tree of model.trees) {
    let node = tree[0]
    while (node.length > 1) {
      const [index, split, left, right] = node
      node = tree[row[index] <= split ? left : right]
    }
    score += node[0]
  }
  return score
}

export function sensitivities(model, row) {
  const score = predict(model, row)
  return model.features.map((name, i) => {
    const changed = [...row]
    changed[i] = model.median[i]
    if (changed[5] > changed[6]) return null
    return { name, delta: score - predict(model, changed) }
  }).filter(Boolean).sort((a, b) => Math.abs(b.delta) - Math.abs(a.delta))
}
