# Руководство: Проверки инфраструктурной композиции

Здесь проверяется только верхнеуровневая оркестрация [Compose](../compose.yml): состав, порядок реальных задач подготовки, общий запуск, остановка, сохранение данных и адресная очистка. Проверки компонентов остаются в собственных `test`. Корень не получает каталога прикладных ресурсов.

Если вложенный full-runtime CLI возвращает отказ, `group-startup-diagnostic.json` сохраняет последний объявленный `[full-runtime]` этап, а имя provisioning task — только из публичного `deployment-catalog.json`. Метка печатается перед командой и означает начало шага. Существующие закрытые `runtime/full-runtime-failure-*` читаются до cleanup только для finite exception types, HTTP 4xx/5xx и фиксированных TLS/auth/transport/quorum категорий. Сохраняется различие FAILED/UNKNOWN; пути, raw messages/output и credentials не экспортируются. Symlink, специальные/слишком большие файлы, неизвестные типы и чужие каталоги исключены; чтение ограничено 16 записями по 2 MiB на файл. Сбой диагностики сохраняет исходный отказ без retry. Основания — [Python subprocess](https://docs.python.org/3.13/library/subprocess.html#subprocess.run) и [OWASP Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html#data-to-exclude); конкретная taxonomy является локальной политикой диагностики.

Отказ `site-replication-applier` сохраняется через тот же `execute_provision_task`: фиксированные категории TLS/auth/transport/quorum/replication-state либо `UNCLASSIFIED_MINIO_PROVISION_FAILURE`, без raw stdout/stderr. До cleanup отдельно снимаются только enum status/health, exit code и OOM восьми собственных MinIO узлов. Inspect Error/health output, credentials, endpoint values и чужие роли не записываются. Диагностическая ошибка не меняет исходный отказ, retries или порядок cleanup. Это локальная классификация для следующего разбора, не утверждение о причине или успешной репликации. `subprocess` разделяет captured output и exit status по [официальному API Python](https://docs.python.org/3.13/library/subprocess.html#subprocess.run); исключение credentials и обработка output как недоверенного входа соответствуют [OWASP Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html#data-to-exclude).

Если Grafana завершилась с ненулевым кодом до готовности группы, `group-readiness-diagnostic.json` дополнительно содержит `startup_markers`: фиксированные категории SQLite/permissions/TLS/configuration/resource отказов и только заранее перечисленные канонические пути. Ограниченный native tail анализируется в памяти и не записывается; env, значения сообщений и credentials не сохраняются. Неизвестный текст даёт `UNCLASSIFIED_STARTUP_FAILURE`, а ошибка диагностики сохраняет первоначальный отказ. Это диагностическое свидетельство, не успешная приёмка или разрешение повторного запуска.

[Сохраняющий перезапуск 25 октября 2026](planned-restart-result-20261025.md): реальный stop/cleanup/start прежних контейнеров, сохранность всех томов и истории, SQL HA и свежая доставка; модель и очередь Advance выключены.

## Аудит документации

Результат очистки исторических каталогов 2026-10-12 фиксирует точные удалённые материалы, восстановление, проверку ссылок и неизменность Compose/контейнеров; это не новый жизненный тест.

[Результат последовательной сверки 2026-10-11](documentation-result.md) фиксирует чтение поставок, разрешение Compose, полноту описания env, ссылки/диаграмму и исполняемые примеры руководства. Это не повторный полный lifecycle; рабочие контейнеры не перезапускались. Общая агентская навигация — [INDEX.md](../INDEX.md).

## Файлы и операторское окружение

При общем старте native Docker fencing может временно остановить собственный SQL peer. Тест допускает ожидание его возврата только до прежнего readiness deadline, при совпадающих labels/cluster, Docker-fencing и здоровом исполнителе, без OOM; готовность требует реального `healthy` процесса. Отсутствие исполнителя, чужая роль, другой механизм и прочие terminal exits по-прежнему прекращают проверку. Тест не запускает остановленную роль сам и не обходит защиту Patroni.

`lifecycle.py` — настоящий совместный жизненный цикл; `resources.py` — учёт владения/очистка; `test_orchestration.py` — отдельные регрессии конфигурационной границы и защиты ресурсов; `test_dependency_security.py` — безопасность собственного кэша Black и временного каталога pytest с проверкой сохранения результата форматирования. `pyproject.toml` и `poetry.lock` закрепляют инструменты на прежнем Python 3.13/Poetry 2.2.1; Playwright 1.56.0 используется только операторским тестом, не runtime. [Результат жизненного цикла](lifecycle-result.md) и [снимок](lifecycle-result.png) предназначены человеку; [прежние модульные проверки](pytest-result.md) и [проверка обновления инструментов](dependency-security-result.md) не выдаются за запуск Docker.

Проверьте `python3.13 --version`, `poetry --version`, `docker version`, `docker compose version` и наличие Chromium. Установка Python/Docker описана в README наблюдения, Poetry — в [официальном руководстве](https://python-poetry.org/docs/#installation). Из этого каталога:

```sh
poetry env use python3.13
poetry install --no-root
poetry run pytest -q
poetry run black --check .
poetry run ruff check .
poetry run mypy .
```

Используйте уже установленный Chromium; при его отсутствии установите тестовый браузер командой `poetry run playwright install chromium`. Не требуется общий тестовый контейнер с Docker socket.

## Реальный тест

В свежем GitHub runner `root_routes.py prepare` до build/preflight/BOM явно выбирает `0.0.0.0` для опубликованных TLS входов всех семи владельцев наблюдаемости: Delivery, Grafana, Loki, Tempo, Prometheus, Collector и Blackbox. Их consumers продолжают использовать прежние опубликованные порты через host-gateway; server/client trust, operator-only bind и номера портов сохраняются. Привязанный к loopback порт недостижим из другой bridge-сети на Linux. Первоначальная подготовка только Grafana/Delivery делала эти два входа достижимыми, но оставляла три backend Delivery недостижимыми. Команда требует ephemeral CI и отсутствие прежних контейнеров/томов корневого владельческого scope, сохраняет исходные файлы закрыто и проверяет все семь owner overrides до первой записи. Финальный `restore` проверяет все семь файлов до первой записи и не восстанавливает настройки, пока остаются собственные контейнеры. Рабочие defaults не меняются. Основания — [Docker port publishing](https://docs.docker.com/engine/network/port-publishing/) и [изоляция Compose projects](https://docs.docker.com/compose/how-tos/project-name/).

Полный профиль проверяет initial/repeat up и status состава, объявленного в manifest: сейчас это 53 роли одного root coordinator без workload bootstrap. Последующие stop/up и down/up сохраняют собственные данные и исходные ресурсы; финальная очистка удаляет только созданные этим тестом ресурсы по точному владельческому scope. Владельческие PKI и сопровождение сертификатов проверяются отдельными действующими контрактами. Прежние датированные отчёты полного SPIRE-состава не подтверждают новый Source.

Сначала подготовьте собственные env, удостоверения, runtime и рабочие образы всех поставок по [корневому README](../README.md). Для входа нужна существующая учётная запись с ролью просмотра и файл её пароля; секрет не передаётся в CLI или чат. Тест не создаёт фиктивного IdP, Kafka, API, пользователя или издателя.

Условия: нет контейнеров общей группы и работающих самостоятельных писателей её томов. Чужие проекты фиксируются и сохраняются. При обнаружении существующих данных тест по умолчанию отказывает; их штатное использование разрешается только явным `--reuse-existing-data`. Оно не разрешает удаление или сброс этих данных.

```sh
poetry run python lifecycle.py \
  --ui-url https://<ui-host>:<port> \
  --viewer-user <existing-viewer> \
  --viewer-password-file <existing-password-file> \
  --chromium <installed-chromium>
```

Для подготовленного локального стенда с прежними данными дополнительно явно задайте `--reuse-existing-data`. Ограждение PostgreSQL выбирается только собственным env по [00-INFRA-20261106-0006-technical-storage-boundaries](../docs/adr/00-INFRA-20261106-0006-technical-storage-boundaries.md); локально `docker`, флага `--without-watchdog` и обходного Compose больше нет. Локальная PKI браузера допускается лишь через `--allow-local-certificate` и loopback UI URL; рабочие процессы/издатели всё равно проверяют TLS/mTLS. Это не допуск для удалённого production host.

Тест проверяет канонический модельный состав, отсутствие двойного Kafka/внешних сетевых bootstrap, выбранный сервисный механизм ограждения и обязательные файлы владельцев. Для изменённых поставок Keycloak, оболочки, наблюдения, переводчика и PostgreSQL полностью сравниваются разрешённые роли самостоятельного Compose и общей модели: не только названия, но и параметры, зависимости, mounts, секреты и проверки. Значения и секреты из моделей не выводятся. Сначала отдельно запускается Kafka: брокер должен стать healthy без создания контейнеров переводчика. Далее выполняются реальные observability/OIDC/site replication/status-provision задачи, автоматические миграции/topics, проверяются здоровье постоянных ролей, настоящий OIDC/API/DOM и все собственные строки ONLINE. Затем общий `stop/up` сохраняет контейнеры, `down/up` пересоздаёт их с прежними томами/identities и возрастающими sequence. После глубокого `down` тест повторяет канонический двухфазный bootstrap: Keycloak сначала восстанавливает принадлежащую ему ingress-сеть, затем запускаются потребители, которые подключаются к ней через владельческий external overlay. Общее состояние получается через публичный технический API; БД соседей не читаются. Прежний общий отчёт содержит историческое тестовое исключение, не доказывает новый Docker-механизм; его результат находится в [сервисном отчёте](../postgresql/test/fencing-lifecycle-result.md).

В `finally` снимаются созданные контейнеры/сети, удаляются только новые точно учтённые тома, включая свидетелями подтверждённые анонимные mounts. Исходные тома, образы, env/секреты и состояния чужих контейнеров сверяются. Нет глобального prune, удаления общей БД, сброса topics/offsets или перезапуска Docker daemon. При отказе отчёт сохраняет выполненные этапы, ошибку и исход очистки; невыполненные шаги не получают PASS.

WAN, независимые области отказа MinIO/PostgreSQL, аппаратное ограждение, продукционная PKI/ротация, нагрузка, резервное восстановление и внешняя отправка почты не проверяются этим локальным прогоном.

## Изолированная диагностика clean-room

Общий [clean-room gate](clean_room_gate.py) принимает повторяемый `--diagnostic-stage <stage>` из `--list-stages` и `--diagnostic-repetitions 1|2|3`. После обычных build/preflight/BOM он выполняет только выбранные реальные owner-сценарии. Каждый повтор получает отдельный каталог `attempt-N`, отчёт и лог; перед следующим сценарием сверяются Docker baseline и чистота исходников. Отказ сценария сохраняется в `diagnostic-run.json` и не препятствует проверке следующего только при подтверждённой cleanup; изменение baseline останавливает диагностику. Любой неуспех даёт exit 2. Этот режим создаёт профиль `full-local-diagnostic` и не создаёт `clean-room-evidence.json`; успешные отдельные проверки не заменяют полную функциональную приёмку.

Три PostgreSQL-повтора дополнительно покрывают отключение каждого узла 1/2/3: lifecycle получает `--fault-target N` и при необходимости один раз выполняет штатный Patroni switchover, затем подтверждает единственного заданного primary, все три SQL-роли и реальную sync-реплику. Прямых promote, новых аренды/координатора или ручного изменения PGDATA нет.

Выбор `telemetry-and-translator` повторяет только эти две стадии после исправления их test-driver входов, сохраняя отдельные отчёты и baseline. Telemetry использует Playwright из lock этого каталога и SDK sender из manifest, включая его native Prometheus и стандартную команду; runtime центрального Delivery с другим ENTRYPOINT для этой роли не подходит.

При отказе PostgreSQL рядом с Markdown-отчётом сохраняется `.diagnostic.json`: фаза сценария, номер намеренно отключённого узла, running/restarting/OOM/exit/health и счётчики фиксированных признаков ошибок. Состояние снимается до удаления тестового кластера. Credentials, raw native logs, host paths и содержимое SQL в этот артефакт не входят.

## Проверки структуры и секретов

[Читаемый результат проверки документации](secrets-documentation-result.md): деревья 13 владельцев, секретные файловые интерфейсы, ссылки и локальные команды выдачи удостоверений. Проверка не изменяла настоящую PKI или контейнеры и не заменяет испытания production-ротации.

## Официальные руководства

- [pytest usage](https://docs.pytest.org/en/stable/how-to/usage.html) и [fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html) — воспроизводимые модульные и изолированные сценарии.
- [Poetry documentation](https://python-poetry.org/docs/) — установка закреплённых Python-зависимостей.
- [Docker Compose CLI](https://docs.docker.com/reference/cli/docker/compose/) — команды жизненного теста и чтение состояния.
- [Python unittest](https://docs.python.org/3.13/library/unittest.html) — стандартные проверки инструментов без runtime-зависимостей.


Полный профиль проверяет 53 роли одного root coordinator без workload bootstrap. Автоматическая владельческая PKI проверяется отдельно по [контракту identity](../docs/api/workload-identity.md); новый состав требует нового фактического clean-room evidence. Старые датированные отчёты не подтверждают изменённый Source.
