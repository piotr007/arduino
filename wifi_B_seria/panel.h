#pragma once

const char PAGE[] = R"HTML(<!doctype html>
<html lang="pl"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Slider B - seria zdjec</title>
<style>
body{font:18px system-ui;max-width:620px;margin:24px auto;padding:0 16px;background:#17212b;color:#f5f7fa}
button,input{font:inherit;padding:12px;margin:6px 0;max-width:100%;box-sizing:border-box}
button{cursor:pointer}button:disabled{opacity:.5}label{display:block;margin-top:12px}
.stop{display:block;width:100%;background:#c62828;color:white;font-weight:bold}
output{display:block;padding:10px 0}small{display:block;color:#ced8e2}
</style>
<h1>Slider B - seria zdjec</h1><h2 id="mode">Laczenie...</h2>
<form id="parameters">
<label>Liczba zdjec <input id="shots" type="number" min="1" max="500" step="1" value="5" required></label>
<label>Odstep [mm] <input id="spacing" type="number" min="0.001" max="20" step="any" value="0.2" required></label>
<label>Stabilizacja [ms] <input id="settle" type="number" min="0" max="60000" step="1" value="750" required></label>
<label>Ekspozycja + zapas na zapis [ms] <input id="exposure" type="number" min="100" max="120000" step="1" value="1500" required></label>
<label>Ramki IR na wyzwolenie <input id="frames" type="number" min="1" max="5" step="1" value="3" required></label>
<output id="preview"></output>
<button id="start" type="submit" disabled>START serii</button>
</form>
<button id="zero" disabled>Potwierdz recznie ustawione ZERO</button>
<button class="stop" id="stop">STOP / wylacz cewki</button>
<output id="connection" role="status"></output><output id="status"></output>
<output id="result" role="alert"></output>
<small>Seria biegnie w jednym kierunku: N zdjec, N-1 przesuniec.
Utrata Wi-Fi nie zatrzymuje wariantu B. Po zakonczeniu cewki trzymaja pozycje.
STOP zwalnia cewki i uniewaznia zero. Licznik oznacza wyzwolenia, nie potwierdzone zdjecia.</small>
<script src="/client.js"></script>
<script>
const $ = id => document.getElementById(id);
let state = null, online = false, pending = false;
function update() {
  const distance = (Number($('shots').value) - 1) * Number($('spacing').value);
  const end = state ? state.position + distance : NaN;
  const fits = state && Number.isFinite(distance) && distance >= 0 && end <= state.travel &&
    (Number($('shots').value) === 1 || Number($('spacing').value) * state.stepsPerMm >= 1);
  $('preview').textContent = 'Przesuw: ' + distance.toFixed(4) + ' mm; koniec: ' +
    (state ? end.toFixed(4) + ' / ' + state.travel + ' mm' : 'brak statusu') +
    (state && !fits ? ' - POZA ZAKRESEM / za maly krok' : '');
  const blocked = !online || pending || !state || state.busy || state.blocked || !state.configured;
  $('zero').disabled = blocked;
  $('start').disabled = blocked || !state.referenced || !fits;
}
async function send(path, body) {
  if (pending && path !== '/stop') return;
  pending = true; update();
  try {
    await request(path, body);
    $('result').textContent = 'Arduino przyjelo polecenie.';
  } catch (e) {
    $('result').textContent = 'Brak potwierdzenia: ' + e.message +
      '. Sprawdz stan; nie ponawiaj START w ciemno. W razie potrzeby uzyj fizycznego STOP.';
  } finally { pending = false; update(); }
}
$('parameters').oninput = update;
$('parameters').onsubmit = e => {
  e.preventDefault();
  if (!$('start').disabled && $('parameters').reportValidity())
    send('/start', ['shots','spacing','settle','exposure','frames'].map(id => $(id).value).join(' '));
};
$('zero').onclick = () => {
  if (confirm('Wozek jest w ustalonym poczatku bezpiecznego zakresu? To nie przesuwa wozka.'))
    send('/zero', '');
};
$('stop').onclick = () => send('/stop', '');
async function poll() {
  try {
    state = await request('/status'); online = true;
    $('mode').textContent = state.dryRun ? 'SYMULACJA - bez ruchu i IR' : 'TRYB RZECZYWISTY';
    $('connection').textContent = state.blocked ? 'STOP lub krancowka aktywna.' :
      (!state.configured ? 'Brak kalibracji w szkicu.' : 'Polaczono z Arduino.');
    $('status').textContent = state.state + ' | Wyzwolenia: ' + state.sent + '/' + state.total +
      ' | Pozycja zadana: ' + state.position + ' mm | Zero: ' +
      (state.referenced ? 'ustawione' : 'NIE') + ' | ' + state.message;
  } catch (e) {
    online = false;
    $('connection').textContent = 'Brak lacznosci: ' + e.message + '. Seria moze nadal trwac!';
  }
  update(); setTimeout(poll, 500);
}
poll();
</script></html>)HTML";
