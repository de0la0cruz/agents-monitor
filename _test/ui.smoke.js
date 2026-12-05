// node _test/ui.smoke.js : runs site/app.js against a tiny fake DOM and the real state/ JSON; fails on any exception
const fs = require('fs'), path = require('path'), vm = require('vm'), assert = require('assert');
const root = path.join(__dirname, '..');
const STATE = process.env.SMOKE_STATE || path.join(root, 'state', 'monitor-data');
function El(tag) { this.tag = tag; this.children = []; this.attrs = {}; this._text = ''; this.hidden = false; this.className = ''; this.open = false; this.value = ''; this.listeners = {}; }
El.prototype.appendChild = function (c) { this.children.push(c); return c; };
El.prototype.setAttribute = function (k, v) { this.attrs[k] = v; };
El.prototype.addEventListener = function (k, f) { this.listeners[k] = f; };
Object.defineProperty(El.prototype, 'textContent', { get() { return this._text + this.children.map(c => c.textContent || '').join(''); }, set(v) { this._text = v; this.children = []; } });
const els = {};
const doc = { createElement: t => new El(t), createTextNode: t => ({ textContent: String(t) }),
  getElementById: id => els[id] || (els[id] = new El('div')), querySelector: () => new El('a') };
const files = { 'monitor-data/agents.json': 'agents.json', 'monitor-data/agents-work.json': 'agents-work.json', 'monitor-data/apps.json': 'apps.json',
  'monitor-data/tasks.json': 'tasks.json', 'monitor-data/critical-path.json': 'critical-path.json', 'monitor-data/memory.json': 'memory.json', 'monitor-data/beats.json': 'beats.json' };
const fetch = url => files[url] && fs.existsSync(path.join(STATE, files[url]))
  ? Promise.resolve({ ok: true, json: () => Promise.resolve(JSON.parse(fs.readFileSync(path.join(STATE, files[url]), 'utf8'))) })
  : Promise.resolve({ ok: false, status: 404, json: () => Promise.resolve({}) });
const win = { addEventListener() {} };
const ctx = { document: doc, fetch, location: { hash: process.env.SMOKE_TAB || '#apps' }, window: win, setInterval() {}, console, Date, JSON, Promise };
ctx.addEventListener = () => {}; ctx.window = ctx; vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(root, 'site', 'app.js'), 'utf8'), ctx);
setTimeout(() => {
  const banner = els['banner'];
  assert.ok(!banner || banner.hidden !== false || !/Could not load/.test(banner.textContent), 'banner: ' + (banner && banner.textContent));
  const apps = (els['view-apps'] || {}).textContent || '', work = (els['view-work'] || {}).textContent || '';
  assert.ok(/Complete in manifest/.test(apps), 'apps view rendered');
  assert.ok(/the private seat/.test(work) && /WRITE_FORWARD|backlog/.test(work), 'work view rendered');
  assert.ok(!/\b(GREEN|LIVE)\b/.test(apps + work), 'no GREEN/LIVE on the page');
  console.log('ui smoke passed');
}, 300);
