# Домашнее задание №13
## Телеметрия на Arduino Uno

**Задание**

Реализовать термостат с калибровкой и схему с двумя датчиками. Проверить работу при отказах.

**Что сделал**

Подготовил два проекта для Wokwi. Проверил скомпилированный код в AVR8js, обработал 240 строк телеметрии в Python и построил графики.

[Открыть отчёт](hw_13.md) · [Условие преподавателя](https://github.com/yaroslavrychikin-crypto/architectura-apparatnix-sredstv/blob/main/Dz/%D0%B4%D0%B7%20%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D0%BA%D0%B8%20%D0%BC%D0%B8%D0%BA%D1%80%D0%BE.html)

| Проект | Код | Схема | Данные | Результат |
|---|---|---|---|---|
| Термостат | [Скетч](thermostat/sketch.ino) | [Wokwi](thermostat/diagram.json) | [CSV](thermostat/telemetry.csv) | [График](thermostat/plot.png) |
| Два датчика | [Скетч](sensors/sketch.ino) | [Wokwi](sensors/diagram.json) | [CSV](sensors/telemetry.csv) | [График](sensors/plot.png) |

[Эмуляция](replay.cjs) · [Обработка](analyze.py) · [Проверка](verify.py)

[К списку работ](../README.md) · [На главную](../../README.md)
