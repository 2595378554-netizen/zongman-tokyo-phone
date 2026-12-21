// Run with node tests/save_regression.js after building the phone.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { isDeepStrictEqual } = require('node:util');
const vm = require('node:vm');

const noop = () => {};
const document = {
  head: { appendChild: noop }, body: { appendChild: noop },
  createElement: () => ({ style: {}, addEventListener: noop }),
  getElementById: () => null
};
const window = {
  document, addEventListener: noop,
  SillyTavern: { getContext: () => ({ chatId: chat.id }) }
};
const greeting = { message_id: 0, role: 'assistant', message: '开场' };
const original = { id: 'original', messages: [greeting], vars: { other: 'preserved' } };
let chat = original;
const events = new Map();
const timers = [];
const host = {
  window, document, console,
  setInterval: noop, clearInterval: noop, clearTimeout: noop,
  setTimeout: fn => timers.push(fn),
  tavern_events: { CHAT_CHANGED: 'change', GENERATION_ENDED: 'end' },
  eventOn(name, fn) {
    if (!events.has(name)) events.set(name, []);
    events.get(name).push(fn);
  },
  getLastMessageId: () => chat.messages.length - 1,
  getChatMessages: () => chat.messages.slice(),
  getVariables: ({ type }) => type === 'chat' ? structuredClone(chat.vars) : {},
  replaceVariables(vars, { type }) {
    assert.equal(type, 'chat');
    chat.vars = structuredClone(vars);
  }
};
const bundle = path.resolve(__dirname, '../dist/tokyo_phone.bundle.js');
vm.runInNewContext(fs.readFileSync(bundle, 'utf8'), host, { filename: bundle });
const api = window.__ZM_API;
const [fromStory, fromPhone] = Object.keys(api.zmState().角色);
function check(story, phone) {
  const roles = chat.vars.zm_status.角色;
  assert.equal(roles[fromStory].好感, story);
  assert.equal(roles[fromPhone].好感, phone);
}
function switchTo(next) {
  chat = next;
  timers.length = 0;
  events.get('change').forEach(fn => fn());
  timers.splice(0).forEach(fn => fn());
}

chat.messages.push({ message_id: 1, role: 'user', message: '继续' }, {
  message_id: 2, role: 'assistant',
  message: `<状态更新>\n${fromStory}：好感+15\n</状态更新>`
});
api.zmRecompute();
api.zmLedger([`${fromPhone}：好感+5（私聊·免限）`]);
check(15, 5);

// An inaccessible source must never turn a successful save into an empty one.
const fail = () => { throw new Error('simulated unavailable chat'); };
const end = () => events.get('end').forEach(fn => fn());
for (const [method, mock] of [
  ['getChatMessages', fail],
  ['getChatMessages', () => []],
  ['getChatMessages', () => chat.messages.slice(1)],
  ['getLastMessageId', () => -1],
  ['getVariables', opts => opts.type === 'chat' ? fail() : {}]
]) {
  const read = host[method];
  const previous = structuredClone(chat.vars);
  host[method] = mock;
  end();
  assert.equal(api.zmState().角色[fromPhone].好感, 5);
  api.zmLedger(['钱包：+1']); // Never anchor a new purchase at a fabricated floor zero.
  host[method] = read;
  assert.ok(isDeepStrictEqual(chat.vars, previous), method + ' overwrote a valid save');
  api.zmRecompute();
  check(15, 5);
}

// A failed variable write must not mark this state as successfully synced.
chat.messages.push({ message_id: 3, role: 'assistant',
  message: `<状态更新>\n${fromStory}：好感+2\n</状态更新>` });
const replace = host.replaceVariables;
host.replaceVariables = fail;
end();
check(15, 5);
host.replaceVariables = replace;
end();
check(17, 5);
chat.messages.pop();

// Real rollbacks must still respect the surviving floors and their ledger anchors.
const removed = chat.messages.pop();
api.zmRecompute();
check(0, 0);
chat.messages.push(removed);
api.zmRecompute();
check(15, 5);
switchTo({ id: 'other', messages: [greeting], vars: {} });
check(0, 0);
switchTo(original);
check(15, 5);

// No shop. Adding the 401st entry used to erase the first phone gain.
for (let i = 0; i < 400; i++) api.zmLedger(['钱包：+1']);
assert.equal(chat.vars.zm_ledger_v2.length, 401);
check(15, 5);
assert.equal(chat.vars.other, 'preserved');

// A fresh empty chat begins at zero. Its snapshots stay local across switches.
const fresh = { id: 'fresh', messages: [], vars: {} };
switchTo(fresh);
check(0, 0);
assert.equal(api.zmFavBackups().length, 0);
chat.messages.push(...original.messages);
api.zmRecompute();
api.zmLedger([`${fromPhone}：好感+5`]);
const snapshot = api.zmFavBackups()[0];
assert.ok(snapshot.bonds[fromStory] && snapshot.bonds[fromPhone]);
chat.messages.pop();
api.zmRecompute();
check(0, 0);
api.zmLedger([`${fromPhone}：好感+12`]);
check(0, 12);
const xp = chat.vars.zm_status.经验;
assert.equal(api.zmRestoreFav(snapshot.t).ok, true);
api.zmRecompute();
check(15, 12);
assert.equal(chat.vars.zm_status.经验, xp);
assert.ok(api.zmFavBackups().length <= 3);
switchTo(original);
check(15, 5);
switchTo(fresh);
check(15, 12);

// A restored DM gain is already included when its old floor becomes reachable again.
switchTo({ id: 'branch', messages: [greeting, ...original.messages.slice(1, 2)], vars: {} });
const baseCash = api.zmState().钱包;
api.zmLedger(['钱包：-500', `${fromPhone}：好感+5（私聊·免限）｜醋意+1`]);
const beforeDelete = api.zmFavBackups()[0];
const oldFloor = chat.messages.pop();
api.zmRecompute();
assert.equal(api.zmRestoreFav(beforeDelete.t).ok, true);
check(0, 5);
assert.equal(api.zmRestoreFav(beforeDelete.t).ok, false);
chat.messages.push(oldFloor);
api.zmRecompute();
check(0, 5);
assert.equal(api.zmState().钱包, baseCash - 500);
assert.equal(api.zmState().角色[fromPhone].醋意, 1);
api.zmLedger([`${fromPhone}：好感+2`]);
check(0, 7);
const code = api.zmExportSave();
const beforeImport = structuredClone(chat.vars);
for (const vars of [{}, { zm_fav_backups_v1: {} }, { zm_fav_backups_v1: [{ t: 1 }] }]) {
  assert.equal(api.zmImportSave(JSON.stringify({ magic: 'ZM_TOKYO_SAVE', vars })).ok, false);
  assert.deepEqual(chat.vars, beforeImport);
}
assert.equal(api.zmImportSave(code).ok, true);
check(0, 7);
console.log('Phone save regression checks passed.');
