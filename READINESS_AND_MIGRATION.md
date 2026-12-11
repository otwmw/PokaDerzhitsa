# Подготовка к работе четырёх участников — 11 декабря 2026

Рабочий проект: C:\Users\Admin\Documents\Unreal Projects\PokaDerzhitsa.
Доступ на запись проверен созданием, чтением и удалением временного файла.

## Выполнено

- До изменений создана копия Content, Config и .uproject в Saved/PreparationBackup_20261211_191056. Она локальная, не входит в Git.
- Из D:\дела\учеба на гд\1.3\poka\Content скопированы все 243 файла. SHA-256 каждого назначения совпал с исходником; существующие отличающиеся файлы не перезаписывались. Манифест: MigrationReports/migration_manifest.json.
- Сохранены исходные виртуальные пути /Game, карты, старые redirector и зависимости сцен. Источник и предыдущая подготовленная копия не изменялись. Файлы не сортировались через файловую систему.
- GameDefaultMap и EditorStartupMap назначены /Game/Prototype. Blueprint не изменялись.
- Включены редакторские PythonScriptPlugin и EditorScriptingUtilities; добавлен Scripts/ValidateProject.py для проверки загрузки ассетов и вызова компиляции четырёх Blueprint без сохранения пакетов.
- Подготовлены Docs/TEAM_HANDOFF.md и правила бинарных файлов .gitattributes.

## Статус проверки движком

Два запуска UnrealEditor-Cmd.exe завершились с кодом 0, но не создали ни engine_validation.log, ни engine_validation.json. Это НЕ успешная проверка Unreal. Загрузка пакетов 5.6 в 5.8, диагностика компиляции, отображение материалов, анимации, карты и PIE остаются непроверенными. Сохранённые Blueprint всё ещё имеют ограничения из Docs/PREVIOUS_READINESS.md. Проект подготовлен для разделения разработки, но не является готовой игрой.

Для проверки открыть этот .uproject в Unreal 5.8 и выполнить Tools → Execute Python Script → Scripts/ValidateProject.py. Проверить MigrationReports/engine_validation.json и Output Log: вызов compile_blueprint сам по себе не подтверждает отсутствие ошибок компилятора. Скрипт пропускает карты и исходные redirector, не выполняет PIE и не сохраняет пакеты. Карты проверить отдельно.

## Известные исходные отсутствующие ссылки

Предыдущий статический анализ обнаружил: characters/FINALGIRLMESH → отсутствующий characters/FINALGIRLANIMATIONS; rooms → FINALGIRLANIMATIONS и FINALGIRLANIMATIONS_Anim; first → WrongKirby и WrongKirby_PhysicsAsset. Это проблемы источника, не потеря при копировании. Подмены другими моделями не выполнялись.

## Сортировка

Scripts/legacy_asset_plan.json сохранён как предложение. Он не применён. Для начала командной работы используйте текущие пути и поиск Content Browser; не перемещайте .uasset/.umap в Проводнике. Будущая сортировка — отдельный этап через Unreal AssetTools с резервной копией, проверкой сцен и сохранением redirector. Старый скрипт, привязанный к подготовленной копии, сюда не перенесён, чтобы исключить запуск с неверным назначением.

## Перед первым объединением

Следовать Docs/TEAM_HANDOFF.md. В редакторе проверить Prototype, четыре основных Blueprint, Girl_Idle, Girl_Walking, героиню, NPC, материалы и одну архивную сцену с Level Sequence. Зафиксировать реальные ошибки загрузки и компиляции. Затем проверить PIE по сценариям приёмки. Не удалять redirector и не пересохранять весь Content до проверки.
