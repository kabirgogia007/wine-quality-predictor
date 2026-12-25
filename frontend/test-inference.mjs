import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { predict } from './src/inference.js'
const model = JSON.parse(readFileSync(new URL('../backend/model.json', import.meta.url)))
model.samples.forEach((row, i) => assert.ok(Math.abs(predict(model, row) - model.sample_scores[i]) < 1e-10))
console.log('Browser model matches the Python fixtures.')
