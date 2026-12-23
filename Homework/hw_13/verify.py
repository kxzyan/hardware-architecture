"""Проверка двух контрольных прогонов replay.cjs. Запуск: python verify.py"""
from pathlib import Path
from statistics import mean
import csv

def load(folder, period):
    with (Path(__file__).parent / folder / 'telemetry.csv').open() as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 40000 // period
    for i, row in enumerate(rows, 1):
        assert abs(int(row['time_ms']) - period*i) <= 1
    return rows

heat = 0
window = []
edges = []
for r in load('thermostat', 250):
    code = int(r['raw'])
    ok = 0 < code < 1023
    assert int(r['sensor_ok']) == ok
    before = heat
    if ok:
        window = (window + [code])[-8:]
        volts = mean(window)*5/1023
        t = (volts-1)*100/3
        assert abs(volts - float(r['voltage'])) < 0.00051
        assert abs(t - float(r['temp_c'])) < 0.0051
        if t < 40:
            heat = 1
        elif t > 45:
            heat = 0
    else:
        window.clear()
        heat = 0
        assert not r['temp_c'] and not r['voltage']
    if heat != before:
        edges.append(int(r['time_ms']))
    assert heat == int(r['heater'])
assert edges == [250, 13000, 22750, 26250, 27250, 32250]
states = set()
for r in load('sensors', 500):
    ms = int(r['time_ms'])
    a = int(r['raw_a'])
    b = int(r['alarm_b'])
    ok = int(r['sensor_a_ok'])
    assert ok == (0 < a < 1023)
    assert b == (8050 <= ms < 16050 or ms >= 28050)
    assert abs(float(r['voltage_a']) - a*5/1023) < 0.00051
    states.add((ok, b))
assert len(states) == 4
print('OK: 160 + 80 строк, 6 переключений нагрева, 4 сочетания состояний A и B')
