// Shared runtime for the archived cycle and steam/water worksheets.
const fs = require('fs');
const path = require('path');
const engine = process.env.HURMET_ENGINE;
if (!engine) throw Error('Set HURMET_ENGINE to the official Hurmet bundle');
const sibling = name => path.join(path.dirname(engine), name);
const temml = require(process.env.TEMML_ENGINE ||
  sibling(fs.existsSync(sibling('temml.cjs')) ? 'temml.cjs' : 'temml.mjs'));
globalThis.temml = temml.default || temml;
module.exports = require('../../calculations/hurmet_display.cjs').checkingEngine(require(engine));
