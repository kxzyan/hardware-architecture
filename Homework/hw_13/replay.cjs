// node replay.cjs thermostat firmware.bin > telemetry.csv
// node replay.cjs sensors firmware.bin > sensors.csv
const fs = require('node:fs');
const {CPU, avrInstruction, AVRADC, adcConfig, AVRTimer, timer0Config,
  timer2Config, AVRIOPort, portBConfig, portCConfig, portDConfig,
  AVRUSART, usart0Config} = require('avr8js');
const dual = process.argv[2] === 'sensors';
const flash = new Uint16Array(16384);
new Uint8Array(flash.buffer).set(fs.readFileSync(process.argv[3]));
const cpu = new CPU(flash);
new AVRTimer(cpu, timer0Config);
new AVRTimer(cpu, timer2Config);
const pb = new AVRIOPort(cpu, portBConfig);
new AVRIOPort(cpu, portCConfig);
const pd = new AVRIOPort(cpu, portDConfig);
const adc = new AVRADC(cpu, adcConfig);
const uart = new AVRUSART(cpu, usart0Config, 16000000);
let lines = 0, sample = 0;
uart.onLineTransmit = line => {
  line = line.trim();
  if (line && !line.startsWith('time')) {
    lines++;
    if (!dual && Number(line.split(',')[4]) !== ((cpu.data[0x25] >> 1) & 1))
      throw Error('LED does not match heater');
  }
  if (line) console.log(line);
};
const read = adc.onADCRead;
adc.onADCRead = input => {
  const i = sample++;
  const noise = [-4, 3, 1, -3, 4, -1, 2, -2][i % 8];
  let raw;
  if (dual) {
    raw = (i >= 8 && i < 12) ? 0 : (i >= 64 && i < 68) ? 1023 : 510 + noise;
  } else {
    let level = i < 32 ? 425 : i < 48 ? 465 : i < 72 ? 500 :
                i < 88 ? 465 : i < 112 ? 425 : 460;
    raw = i >= 104 && i < 108 ? 0 : i >= 128 && i < 132 ? 1023 : level + noise;
  }
  adc.channelValues[0] = (raw + 0.25) * 5 / 1024;
  read(input);
};
let next = 0;
while (lines < (dual ? 80 : 160) && cpu.cycles < 41 * 16000000) {
  if (dual && cpu.cycles >= next) {
    const ms = next / 16000;
    pd.setPin(2, (ms >= 8050 && ms < 16050) || ms >= 28050);
    next += 800000;
  }
  avrInstruction(cpu);
  cpu.tick();
}
if (lines !== (dual ? 80 : 160)) throw Error('Incomplete log');
