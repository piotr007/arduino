# Polecenia — wskaźnik statusu Teams

Host: Ubuntu MATE, VirtualBox 7.0.16, maszyna wirtualna `win11pro`. Szczegóły: plan, sekcja 6.2.

## VirtualBox — przekazywanie USB (sprawdzone 2026-12-10)

```sh
# Wersja VirtualBox i lista maszyn.
VBoxManage --version
VBoxManage list vms

# Przekazywanie USB wymaga grupy vboxusers.
id -nG | tr ' ' '\n' | grep -x vboxusers

# Kontrolery USB, emulowana klawiatura i filtry USB maszyny Windows 11.
VBoxManage showvminfo win11pro --machinereadable | grep -iE '^(usb|ehci|xhci|hidkeyboard|USBFilter)'

# Urządzenia USB widoczne dla VirtualBox — po podłączeniu płytki odczytaj VID:PID.
VBoxManage list usbhost
```

## Raspberry Pi Pico — planowane (jeszcze niewykonane)

```sh
# Jednorazowo: pakiet arduino-pico (zawiera Keyboard.h).
arduino-cli config add board_manager.additional_urls https://github.com/earlephilhower/arduino-pico/releases/download/global/package_rp2040_index.json
arduino-cli core update-index
arduino-cli core install rp2040:rp2040
arduino-cli board listall | grep rp2040   # potwierdź FQBN, oczekiwane rp2040:rp2040:rpipico

# Filtr USB: VirtualBox przejmuje płytkę zaraz po podłączeniu (VID:PID trybu szkicu, NIE BOOTSEL).
VBoxManage usbfilter add 1 --target win11pro --name "Wskaznik Teams (Pico)" --vendorid VID --productid PID

# Wgrywanie na hoście: przytrzymaj BOOTSEL przy podłączaniu → dysk RPI-RP2, skopiuj .uf2.
BOARD=rp2040:rp2040:rpipico
arduino-cli compile --fqbn "$BOARD" --output-dir build SZKIC
cp build/*.uf2 /media/$USER/RPI-RP2/
```
