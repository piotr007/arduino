#pragma once

const char PAGE[] = R"HTML(<!doctype html>
<html lang="pl"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Slider A - sterowanie reczne</title>
<style>
body{font:18px system-ui;max-width:620px;margin:24px auto;padding:0 16px;background:#17212b;color:#f5f7fa}
button,input,select{font:inherit;padding:12px;margin:6px 0;max-width:100%;box-sizing:border-box}
button{cursor:pointer}button:disabled{opacity:.5}label{display:block;margin-top:18px}
.stop{display:block;width:100%;background:#c62828;color:white;font-weight:bold}
output{display:block;padding:12px 0}small{display:block;color:#ced8e2}
</style>
<h1>Slider A - proba stolowa</h1>
<p>28BYJ-48 + ULN2003 + Sony IR. Najpierw wolny wal, bez aparatu.</p>
<label for="steps">Liczba polkrokow (nie milimetry)</label>
<input id="steps" type="number" min="1" max="4096" step="1" value="128" required>
<div><button class="action" id="minus" disabled>Ruch -</button>
<button class="action" id="plus" disabled>Ruch +</button></div>
<label for="frames">Ramki IR w jednej probie wyzwolenia</label>
<select id="frames"><option>1</option><option>2</option><option selected>3</option><option>4</option><option>5</option></select>
<button class="action" id="shot" disabled>Wyzwol aparat</button>
<button class="stop" id="stop">STOP / wylacz cewki</button>
<output id="connection" role="status">Laczenie...</output>
<output id="status"></output><output id="result" role="alert"></output>
<small>+/- to kierunki elektryczne, nie gwarantowane przod/tyl.
4096 polkrokow to nominalnie obrot walu. Po ruchu cewki sa wylaczone.
Po 3 s bez odczytu statusu ruch jest przerywany. STOP WWW nie zastepuje fizycznego stopu.</small>
<script src="/client.js"></script>
<script>
const $ = id => document.getElementById(id);
let online = false, busy = true, pending = false, physicalStop = false;
function buttons() {
  document.querySelectorAll('.action').forEach(b => b.disabled = !online || busy || pending || physicalStop);
}
async function send(path, body) {
  if (pending && path !== '/stop') return;
  pending = true; buttons();
  try {
    await request(path, body);
    $('result').textContent = 'Arduino przyjelo polecenie.';
  } catch (e) {
    $('result').textContent = 'Brak potwierdzenia: ' + e.message +
      '. Nie ponawiaj ruchu w ciemno. W razie potrzeby uzyj fizycznego STOP.';
  } finally { pending = false; buttons(); }
}
$('plus').onclick = () => { if ($('steps').reportValidity()) send('/move', $('steps').value); };
$('minus').onclick = () => { if ($('steps').reportValidity()) send('/move', '-' + $('steps').value); };
$('shot').onclick = () => send('/shot', $('frames').value);
$('stop').onclick = () => send('/stop', '');
async function poll() {
  try {
    const s = await request('/status');
    online = true; busy = s.busy; physicalStop = s.stop;
    $('connection').textContent = s.stop ? 'Przycisk STOP wcisniety.' : 'Polaczono z Arduino.';
    $('status').textContent = s.message + ' Polkroki ostatniego ruchu: ' + s.steps;
  } catch (e) {
    online = false;
    $('connection').textContent = 'Brak lacznosci: ' + e.message;
  }
  buttons(); setTimeout(poll, 500);
}
poll();
</script></html>)HTML";
