const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

const clientSource = fs.readFileSync('libraries/SliderWiFi/src/SliderWiFi.cpp', 'utf8')
  .match(/R"JS\(([\s\S]*?)\)JS"/)[1];

async function panel(path, initialStatus) {
  const source = fs.readFileSync(path, 'utf8');
  const elements = {};
  for (const match of source.matchAll(/id="([^"]+)"[^>]*>/g)) {
    elements[match[1]] = {
      value: (match[0].match(/value="([^"]*)"/) || [null, ''])[1],
      disabled: match[0].includes('disabled'),
      textContent: '',
      reportValidity: () => true
    };
  }
  elements.frames.value = '3';
  const actions = ['minus', 'plus', 'shot'].map(id => elements[id]).filter(Boolean);
  const calls = [];
  let status = initialStatus;
  let error = null;
  const context = vm.createContext({
    document: {
      getElementById: id => elements[id],
      querySelectorAll: () => actions
    },
    AbortController, setTimeout: () => 1, clearTimeout: () => {},
    confirm: () => true,
    fetch: async (url, options) => {
      calls.push({url, options});
      if (error) throw error;
      return {ok: true, status: 200, json: async () => url === '/status' ? status : {ok: true}};
    }
  });
  vm.runInContext(clientSource, context);
  vm.runInContext(source.match(/<script>([\s\S]*?)<\/script>/)[1], context);
  await new Promise(resolve => setImmediate(resolve));
  return {
    elements, calls,
    run: expression => vm.runInContext(expression, context),
    setStatus: value => { status = value; },
    setError: value => { error = value; }
  };
}

async function main() {
  const a = await panel('wifi_A_reczne/panel.h', {busy: false, stop: false, steps: 0, message: 'Gotowy'});
  assert.equal(a.elements.plus.disabled, false);
  assert.deepEqual(a.calls.map(c => c.url), ['/status']); // Loading cannot move the motor.
  await a.run("send('/move', '128')");
  const move = a.calls.at(-1);
  assert.equal(move.options.method, 'POST');
  assert.equal(move.options.headers['X-Slider-Control'], '1');
  assert.equal(move.options.body, '128');
  a.setStatus({busy: true, stop: false, steps: 1, message: 'Ruch'});
  await a.run('poll()');
  assert.equal(a.elements.plus.disabled, true);
  await a.run("send('/stop', '')");
  assert.equal(a.calls.at(-1).url, '/stop');
  a.setError(new Error('offline'));
  await a.run('poll()');
  assert.match(a.elements.connection.textContent, /Brak lacznosci/);
  assert.equal(a.elements.shot.disabled, true);
  await a.run("send('/stop', '')");
  assert.match(a.elements.result.textContent, /Brak potwierdzenia/);

  const status = {
    dryRun: true, configured: true, referenced: false, busy: false, blocked: false,
    position: 0, travel: 10, stepsPerMm: 1000, sent: 0, total: 5, state: 'gotowy', message: ''
  };
  const b = await panel('wifi_B_seria/panel.h', status);
  assert.deepEqual(b.calls.map(c => c.url), ['/status']);
  assert.match(b.elements.mode.textContent, /SYMULACJA/);
  assert.equal(b.elements.start.disabled, true);
  assert.equal(b.elements.zero.disabled, false);
  b.setStatus({...status, referenced: true});
  await b.run('poll()');
  assert.equal(b.elements.start.disabled, false);
  assert.match(b.elements.preview.textContent, /0.8000 mm/);
  b.elements.spacing.value = '3';
  b.run('update()');
  assert.equal(b.elements.start.disabled, true);
  b.elements.spacing.value = '0.2';
  b.setStatus({...status, referenced: true, position: 9.5});
  await b.run('poll()');
  assert.equal(b.elements.start.disabled, true);
  b.setStatus({...status, referenced: true});
  await b.run('poll()');
  await b.run("send('/start', ['shots','spacing','settle','exposure','frames'].map(id => $(id).value).join(' '))");
  assert.equal(b.calls.at(-1).options.body, '5 0.2 750 1500 3');
  b.setStatus({...status, referenced: true, busy: true});
  await b.run('poll()');
  assert.equal(b.elements.start.disabled, true);
  assert.equal(b.elements.zero.disabled, true);
  b.setError(new Error('offline'));
  await b.run('poll()');
  assert.match(b.elements.connection.textContent, /Seria moze nadal trwac/);
  console.log('OK: panels A/B, status-only loading, commands, bounds, busy, offline');
}

main().catch(error => { console.error(error); process.exitCode = 1; });
