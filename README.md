# Placeholder

Визуальная новелла для ПК на Ren’Py 8.6.2. Основной язык игры — английский.
Название, оформление и сцена с открыткой временные.

## Запуск в Windows

На первом компьютере дважды нажми Start.cmd. В меню выбери Start.
Для перехода к следующей реплике нажми пробел или щёлкни мышью.
Esc открывает игровое меню.

На другом компьютере войди в GitHub под аккаунтом с доступом к проекту.
Склонируй репозиторий командой

    git clone https://github.com/LuciaCast1llo/Placeholder.git

Скачай [Ren’Py SDK 8.6.2](https://www.renpy.org/release/8.6.2) и распакуй так,
чтобы Placeholder и renpy-8.6.2-sdk лежали в одной папке.
Если SDK уже есть в другом месте, можно указать его путь в переменной RENPY_SDK.
Для работы через Launcher запусти renpy.exe и укажи в Preferences родительскую папку проекта как Projects Directory.

## Где работать

- game/script.rpy — начало истории и первая развилка. Открывай в редакторе кода с UTF-8.
- game/screens.rpy и game/gui.rpy — меню и оформление.
- game/options.rpy — название и версия.
- game/images/ и game/audio/ — иллюстрации и звук. Создай эти папки при добавлении первых файлов.
- game/testcases.rpy — автоматическое прохождение обоих вариантов. Обновляй тест при замене текста.

Пиши оригинал на английском. Для русского перевода позже выбери Generate Translations в Launcher и язык russian. Перевод будет в game/tl/russian/.

## Проверка и синхронизация

В PowerShell из папки Placeholder выполни

    $sdk = "..\renpy-8.6.2-sdk"
    & "$sdk\lib\py3-windows-x86_64\python.exe" "$sdk\renpy.py" . lint
    & "$sdk\lib\py3-windows-x86_64\python.exe" "$sdk\renpy.py" . test

Перед работой выполни git pull --ff-only. После изменений проверь git status,
добавь нужные файлы через git add, сохрани их через git commit и отправь через git push.
Личные сохранения и SDK остаются на компьютере.
