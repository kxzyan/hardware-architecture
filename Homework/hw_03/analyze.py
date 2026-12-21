"""Запуск из любой папки: python analyze.py (нужен matplotlib)."""
import csv
from pathlib import Path
from statistics import mean, pstdev
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
def read(folder):
    with (root / folder / 'telemetry.csv').open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def series(rows, key):
    return [float(r[key]) if r[key] else float('nan') for r in rows]

def chart(folder, t, y, state, title, state_name):
    fig, (a, b) = plt.subplots(2, 1, sharex=True, figsize=(10, 5.3),
                               height_ratios=(3, 1), layout='constrained')
    a.set_title(title, loc='left', weight='bold')
    if folder == 'thermostat':
        a.plot(t, raw_t, color='#9eb7ca', label='До фильтра')
        a.axhline(40, color='#157456', ls='--', label='40 °C')
        a.axhline(45, color='#a14d29', ls='--', label='45 °C')
        a.set_ylabel('Температура, °C')
    else:
        a.set_ylabel('Код АЦП')
    a.plot(t, y, color='#244e88', lw=2, label='Среднее' if folder=='thermostat' else 'Канал A')
    b.step(t, state, where='post', color='#ae481d', lw=2)
    b.set(yticks=[0, 1], ylim=(-.2, 1.2), xlabel='Время, с', ylabel=state_name)
    for ax in (a, b):
        ax.grid(alpha=.2)
        ax.spines[['right', 'top']].set_visible(False)
        for i, v in enumerate(y):
            if v != v:
                ax.axvspan(t[i], t[i]+t[1]-t[0], color='#e9a29b', alpha=.35,
                           linewidth=0, label='Отказ' if i==next(j for j,x in enumerate(y) if x!=x) else None)
    a.legend(ncol=4, fontsize=9, loc='upper center', bbox_to_anchor=(0.5, -0.035))
    fig.savefig(root / folder / 'plot.png', dpi=150)
    plt.close(fig)

one = read('thermostat')
raw = series(one, 'raw')
temp = series(one, 'temp_c')
raw_t = [(x*5/1023-1)*100/3 if 0<x<1023 else float('nan') for x in raw]
avg = []
buf = []
for r, x in zip(one, raw):
    if not int(r['sensor_ok']):
        assert int(r['heater']) == 0
        buf.clear()
        avg.append(float('nan'))
    else:
        buf = (buf+[x])[-8:]
        avg.append(mean(buf))
print('СКО до и после на первом плато:', pstdev(raw[7:32]), pstdev(avg[7:32]))
chart('thermostat', [x/1000 for x in series(one,'time_ms')], temp, series(one,'heater'),
      'Термостат  /  окно из восьми отсчётов', 'Нагрев')

two = read('sensors')
alarm = series(two, 'alarm_b')
print('Доля тревоги по равномерным отсчётам, %:', mean(alarm)*100)
for state in (0, 1):
    values = [int(r['raw_a']) for r in two if int(r['alarm_b'])==state and int(r['sensor_a_ok'])]
    if values:
        print('B, число измерений, среднее, СКО, размах:', state, len(values),
              mean(values), pstdev(values), max(values)-min(values))
chart('sensors', [x/1000 for x in series(two,'time_ms')],
      [int(r['raw_a']) if int(r['sensor_a_ok']) else float('nan') for r in two],
      alarm, 'Два датчика  /  показания A и сигнал B', 'Тревога')
