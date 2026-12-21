# Архитектура аппаратных средств

**Студент** — Лийваку Александр  
**Группа** — РПО 11/1  
**Преподаватель** — Рычихин Ярослав Алексеевич

## О курсе

Здесь собраны мои решения по архитектуре аппаратных средств в IT Top College. В работах разбираю путь данных от датчика до процессора, сравниваю интерфейсы и рассчитываю, как распределить ресурсы между виртуальными машинами.

## Навигация по репозиторию

| Раздел | Содержание |
|---|---|
| [Homework](Homework/) | Четыре задания из [Dz](https://github.com/yaroslavrychikin-crypto/architectura-apparatnix-sredstv/tree/main/Dz), включая две задачи по телеметрии |
| [Practika](Practika/) | Пять задач из [Zadachi](https://github.com/yaroslavrychikin-crypto/architectura-apparatnix-sredstv/tree/main/Zadachi) |
| [Teoria](Teoria/) | Презентации и материалы преподавателя по этим темам |

## Список работ

| Работа | Тема | Условие | Решение |
|---|---|---|---|
| [hw_01](Homework/hw_01/) | Системы ввода-вывода и интерфейсы | [Dz](https://github.com/yaroslavrychikin-crypto/architectura-apparatnix-sredstv/blob/main/Dz/i_o.md) | [Открыть](Homework/hw_01/hw_01.md) |
| [hw_02](Homework/hw_02/) | UART, SPI и I²C | [Dz](https://github.com/yaroslavrychikin-crypto/architectura-apparatnix-sredstv/blob/main/Dz/%D0%9C%D0%B8%D0%BA%D1%80%D0%BE%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80%D1%8B%20%D0%B8%20%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%D1%8B%20%D0%BF%D0%B5%D1%80%D0%B8%D1%84%D0%B5%D1%80%D0%B8%D0%B8.md) | [Открыть](Homework/hw_02/hw_02.md) |
| [hw_03](Homework/hw_03/) | Телеметрия на Arduino Uno | [Dz](https://github.com/yaroslavrychikin-crypto/architectura-apparatnix-sredstv/blob/main/Dz/%D0%B4%D0%B7%20%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D0%BA%D0%B8%20%D0%BC%D0%B8%D0%BA%D1%80%D0%BE.html) | [Открыть](Homework/hw_03/hw_03.md) |
| [hw_04](Homework/hw_04/) | Аппаратная виртуализация | [Dz](https://github.com/yaroslavrychikin-crypto/architectura-apparatnix-sredstv/blob/main/Dz/%D0%90%D0%BF%D0%BF%D0%B0%D1%80%D0%B0%D1%82%D0%BD%D0%B0%D1%8F%20%D0%B2%D0%B8%D1%80%D1%82%D1%83%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F.md) | [Открыть](Homework/hw_04/hw_04.md) |
| [pr_01](Practika/pr_01/) | Практика по системам ввода-вывода | [Zadachi](https://github.com/yaroslavrychikin-crypto/architectura-apparatnix-sredstv/blob/main/Zadachi/i_o.md) | [Открыть](Practika/pr_01/pr_01.md) |

Нумерация внутри репозитория своя. В двух файлах i_o.md разные условия. В домашней работе сравниваются 32 бита при 50 МГц и последовательный канал 4 ГГц, в практике — 16 бит при 100 МГц и канал 2,5 ГГц.

## Проекты на Arduino Uno

[Термостат](Homework/hw_03/thermostat/) управляет нагревом с двумя порогами. [Вторая схема](Homework/hw_03/sensors/) считывает аналоговый и цифровой сигналы с разными периодами. В [отчёте](Homework/hw_03/hw_03.md) собраны схемы, графики, журналы и порядок проверки.
