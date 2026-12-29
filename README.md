# Placeholder

Визуальная новелла для ПК на Ren’Py 8.6.2. Основной язык игры — английский.
Название и сцена с открыткой временные. В меню уже есть музыка, снегопад и туман.

## Художественный стиль

Перед рисованием открой нужную памятку. В каждой есть утверждённые изображения и критерии проверки.

- [Персонажи, мимика и позы](docs/character-style.md)
- [Окружение, свет и предметы](docs/environment-style.md)
- [Все эталоны в исходном разрешении](docs/references/)

Эталоны храним в Git отдельно от игровых ресурсов. В сборку Ren’Py папка docs не входит.

## Запуск в Windows

На первом компьютере дважды нажми Start.cmd. В меню выбери New Game. В Options можно переключаться между Window и Fullscreen.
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
- game/screens.rpy и game/gui.rpy — экраны и адаптация к пропорциям монитора при запуске.
- game/courtyard.rpy — зимний двор, освещение снежинок и туман.
- game/winter_buttons.rpy, game/winter_styles.rpy и game/story_ui.rpy — меню, диалоги и быстрые действия.
- game/options.rpy — название и версия.
- game/gui/ и game/audio/ — оформление, шрифт, музыка и звуковые эффекты.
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
