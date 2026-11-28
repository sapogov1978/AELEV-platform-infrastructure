# Graph Report - infra  (2026-11-28)

## Corpus Check
- 1027 files · ~688,556 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 198 file(s) not represented in the graph (top: .whl 62, (none) 43, .example 22)

## Summary
- 11851 nodes · 24498 edges · 633 communities (583 shown, 50 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 1187 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `73ef364a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- certificate_lifecycle.py
- Store
- time
- public-egress-gateway/renewal.py
- Доставка закреплённого пакета на узел, версия 1
- uuid
- node_execution.py
- require
- os
- test_infrastructure/test_orchestration.py
- with
- test_automatic_recovery.py
- environment
- environment
- postgresql/renewal.py
- test_fencing.py
- renewal_delivery.py
- environment
- test_delivery_http.py
- App.tsx
- multi-site-lifecycle.test.sh
- postgresql/test/test_renewal.py
- sender
- FencingError
- kafka-acl-provisioner
- bootstrap.py
- compose.remote.yml
- postgresql-fencer
- subprocess
- platform-ui/test/test_api.py
- tempo.yml
- loki.yml
- with
- test_recovery_schedulers.py
- minio/compose.yml
- x-ui-status-environment
- with
- blackbox-exporter/USER_MANUAL.md
- environment
- with
- test_renewal_delivery.py
- shutil
- QueueServiceApp.tsx
- test_recovery_upgrade.py
- exports
- test_experiment.py
- keycloak/test/test_status_publisher.py
- GatewayHandler
- remote_write
- platform-ui-injection.md
- json
- test_operator_translation.py
- translator_service/api.py
- with
- 20261006-0080-filter-only-discovery-cascade.md
- full_runtime.py
- test_restart_intent.py
- Проверка руководства подключения: PASS
- login-expiry.cjs
- test_infrastructure/lifecycle.py
- minio-site-a-1
- test_ha_cleanup.py
- test_authorization.py
- with
- local-publisher.py
- kafka/USER_MANUAL.md
- remote_write
- platform-ui/package.json
- validate
- environment
- provision
- environment
- typing
- environment
- test_operator_auth.py
- Руководство translator-service
- translator-service-status-provision
- main
- metrics
- translator-service/test/test_runtime.py
- modules.ts
- serve
- Исходные тексты и полученные переводы
- re
- test_onboarding.py
- TranslatorConfigurationTest
- tempfile
- delivery/renewal.py
- main
- minio-site-a-2
- grafana-configuration-init
- datasources
- remote_write
- etcd-1
- authorization.py
- request
- Проверка исправления счётчиков и управления Prometheus
- blackbox-exporter
- x-ui-status-environment
- node_artifact.py
- test_cancel_suspend.py
- health.c
- steps
- x-status-environment
- x-status-environment
- Changelog
- test_fencing_return.py
- public-egress-gateway/compose.yml
- environment
- x-role
- Keycloak — руководство пользователя
- NodeArtifactTest
- api
- args
- x-status-environment
- x-postgresql-environment
- test_provider_transport.py
- full_local.py
- test_recovery_events.py
- Journal
- keycloak/test/lifecycle.py
- postgresql/test/test_status_publisher.py
- MinIO — руководство пользователя
- Blackbox Exporter — руководство пользователя
- with
- x-ui-status-environment
- minio/USER_MANUAL.md
- public-egress-gateway-telemetry-sender
- environment
- translation-provider
- platform-ui/api.py
- prepared_owner
- http
- .__call__
- x-status-runtime
- x-status-runtime
- tempo-configuration-init
- compilerOptions
- ADR-0057: Только локально исполняемые и дообучаемые модели crawler
- arguments
- x-etcd-environment
- environment
- delivery-status-provision
- ADR-0001: Kafka как единственный межсервисный транспорт
- grafana-oidc-provision
- x-database-environment
- translator-api-provision
- x-background-role
- loki/USER_MANUAL.md
- Changelog
- Техническая инъекция разделов и состояния
- x-database-environment
- translation-provider
- kafka
- environment
- 20261009-0096-consumer-agnostic-scalable-translator.md
- keycloak/compose.yml
- x-ui-status-environment
- ADR-0141: Операторская разметка обучает модели только своего сервиса
- test_presentation_client.py
- test_runtime_diagnostic.py
- aelev-platform-ui-client
- postgresql-1
- environment
- ADR-0094: Файлы оркестрации непосредственно в корне инфраструктуры
- ADR-0003: Разделение ограниченных контекстов
- delivery/test/test_renewal.py
- kafka-status-publisher
- single-node-lifecycle.test.sh
- keycloak-status-provision
- ADR-0097: Явная Kafka-зависимость поставки translator-service
- minio-status-publisher
- platform-ui-status-publisher
- postgresql-fencer
- AELEV_INFRASTRUCTURE_POSTGRESQL_FENCING_TIMEOUT_SECONDS
- Независимое размещение Docker fencer: кандидат
- postgresql-status-publisher
- test_fencing_node.py
- public-egress-gateway/provision.py
- translator-service-status-publisher
- ADR-0178: Тяжеловесная модельная коллегия Deep Screening и Connector Builder
- test_fencing_ssh.py
- blackbox-exporter-operator
- blackbox-exporter-status-publisher
- delivery-status-publisher
- ADR-0077: Бинарные решения TF-IDF с независимыми порогами допуска
- grafana-status-publisher
- loki-status-publisher
- otel-collector-status-publisher
- logs
- prometheus-operator
- prometheus-status-publisher
- tempo
- tempo-status-publisher
- platform-ui-api
- publisher_authority.py
- ADR-0108: Локальный HTTP для операторских интерфейсов с собственной авторизацией
- ADR-0109: Операторский перевод через штатную Kafka-очередь
- ADR-0069: Пересмотр и отзыв положительных и отрицательных решений crawler
- ADR-0175: Оператор направляет модель, а Connector Builder выбирает шаблон
- ADR-0114: Независимая инфраструктурная поставка контролируемого публичного доступа
- translator-worker
- translator-migrator
- x-kafka-environment
- test_lifecycle.py
- translator-service/test/test_status_publisher.py
- environment
- test_gateway.py
- interval
- delivery
- kafka/status_publisher.py
- environment
- x-postgresql
- Руководство: метрики и панели нового владельца
- otel-collector.yml
- otlp/tempo
- platform-ui
- require
- copy
- bind
- translator-worker
- test_ha_observation.py
- keycloak/recovery.py
- provider_identity.py
- cluster-lifecycle.py
- ADR-0137: Имя второй стадии Discovery — advance-screening
- clean_room_gate.py
- minio/test/test_configuration.py
- kafka-status-provision
- environment
- minio-status-provision
- blackbox-exporter-operator-provision
- moduleRuntime.tsx
- delivery-configuration-init
- ADR-0171: Восстановление после паузы хоста и передача Compose-инкарнации
- providers
- loki-configuration-init
- otel-collector
- otel-collector-configuration-init
- prometheus
- prometheus-configuration-init
- public-egress-gateway/test/lifecycle.py
- postgresql/test/test_runtime.py
- prometheus-operator-provision
- test_recovery_exit_evidence.py
- args
- platform-ui-status-provision
- SSHDocker
- interval
- postgresql-status-provision
- grafana/status_publisher.py
- run
- public-egress-gateway
- public-egress-gateway-status-publisher
- request_span
- test/test_orchestration.py
- preflight
- prometheus/test/test_status_publisher.py
- otel-collector/test/test_status_publisher.py
- blackbox-exporter/test/test_status_publisher.py
- loki/test/test_status_publisher.py
- Исправление прерванного fencing и попытка возврата реплик — 19 октября 2026 года
- tempo/test/test_status_publisher.py
- ADR-0154: Самостоятельная поставка SPIRE и обновление удостоверений
- health_heartbeat.py
- delivery/test/test_status_publisher.py
- keycloak
- keycloak-database
- keycloak-status-publisher
- MINIO_BROWSER
- bind
- args
- blackbox-exporter-status-provision
- x-operator-environment
- root_routes.py
- environment
- grafana
- grafana-status-provision
- x-status-environment
- environment
- loki
- loki-status-provision
- run
- test_supervision.py
- Tempo — руководство пользователя
- .resolve
- environment
- otel-collector-status-provision
- Prometheus — руководство пользователя
- prometheus-status-provision
- x-operator-environment
- setting
- environment
- tempo-status-provision
- platform-ui-configuration-init
- environment
- translator-service: результаты проверки
- environment
- public-egress-gateway-status-provision
- public-egress-gateway-telemetry-data-init
- Подключение к Public Egress Gateway
- test_health.py
- onboarding.py
- compose.compute.yml
- image
- bind
- grafana/test/test_status_publisher.py
- prepare-local.py
- minio/status_publisher.py
- Handler
- Sandbox
- test_infrastructure/test_recovery.py
- verify
- translator-topic-provisioner
- test_cluster_lifecycle_diagnostics.py
- ui-image-security
- rules
- keycloak
- x-status-environment
- volumes
- args
- args
- cert_file
- args
- volumes
- rules
- args
- grafana/test/test_configuration.py
- volumes
- x-fencing-environment
- AELEV_INFRASTRUCTURE_POSTGRESQL_FENCING_TIMEOUT_SECONDS
- x-etcd
- test_supervisor_rechecks_failure_after_diagnostics_and_durable_history
- postgresql-2
- Platform UI — эксплуатация поставщика
- postgresql-3
- delivery/test/test_configuration.py
- PostgresqlConfigurationTest
- volumes
- networks
- x-status-environment
- keycloak/test/test_publisher_health.py
- rules
- rules
- Loki — руководство пользователя
- test_prepare_tls.py
- ADR-0017: Нулевое доверие и эксплуатационная безопасность
- pytest
- environment
- blackbox-exporter/status_publisher.py
- 00-INFRA-20261106-0004-self-contained-service-delivery — Самодостаточная поставка и композиция сервисов
- jobs
- test_recovery_history.py
- with
- args
- x-status-environment
- ADR-0116: Отдельный владелец версий и локализаций политики
- args
- volumes
- Grafana — эксплуатация поставщика
- x-status-environment
- x-status-environment
- platform-ui-backend
- environment
- 00-INFRA-20261106-0007-workload-and-operator-identity — Удостоверения workloads и операторов
- etcd-3
- services
- 00-INFRA-20261106-0011-controlled-public-egress — Контролируемый публичный исходящий доступ
- 00-INFRA-20261106-0013-owner-certificate-lifecycle — Владельческий жизненный цикл сертификатов
- translator-priority-consumer
- 00-INFRA-20261106-0015-clean-room-full-local-reproduction — Clean-room воспроизведение полного локального профиля
- audit.yml
- blackbox-exporter/test/test_configuration.py
- Создание и подключение UI нового сервиса
- x-ui-status-environment
- build
- volumes
- multi-site-lifecycle.test.sh script
- ADR-0010: Жизненный цикл сенсорного коннектора
- volumes
- platform-ui/test/test_status_publisher.py
- volumes
- volumes
- run
- volumes
- main
- 00-INFRA-20261124-0019-owner-managed-workload-pki-without-spire — Владельческая mTLS без SPIRE
- keycloak/test/test_configuration.py
- ha_observation.py
- documentation_boundary_errors
- Publisher
- prometheus/test/test_configuration.py
- build
- volumes
- healthcheck
- ADR-0073: Инфраструктурная оболочка и подключаемые интерфейсы сервисов
- healthcheck
- KafkaConfigurationTest
- x-status-runtime
- tomllib
- x-status-runtime
- x-status-runtime
- x-status-runtime
- periodic
- healthcheck
- x-status-runtime
- healthcheck
- inventory
- ADR-0037: Открытое исследование публичного Web и ограниченный исходящий доступ
- postgresql-fencer
- tls
- test_jwt.py
- healthcheck
- otel-collector/test/test_configuration.py
- fencing-return-worker.py
- MonkeyPatch
- PlacementTest
- BootstrapTest
- test_recovery_diagnostics.py
- ADR-0113: Неизменяемость плана инфраструктуры и согласование изменений
- GrafanaAdminSecretPermissionError
- ADR-0115: SQLite для собственного встроенного технического хранилища
- response
- healthcheck
- test_presence.py
- public-egress-gateway/test/test_renewal.py
- tls_server_config
- minio/test/test_status_publisher.py
- healthcheck
- healthcheck
- tls_server_config
- ADR-0172: Пользовательская область исследования и операторский пакет Deep Screening
- healthcheck
- healthcheck
- protocols
- tls_server_config
- healthcheck
- volumes
- OpenTelemetry Collector — руководство пользователя
- ADR-0040: Независимые снимки доменных зон и реестр порций
- ADR-0070: Временные бинарные решения crawler под контролем оператора
- test_renewal_description.py
- networks
- test_lifecycle_model.py
- include
- volumes
- install_git_hooks.sh
- aelev-infrastructure-tests
- aelev-observability
- aelev-translator-model-download-experiment
- ADR-0120: CRUD политики с сохранением неизменяемой истории
- lifecycle
- 00-INFRA-20261105-0001-independent-infrastructure-product — Самостоятельный инфраструктурный продукт
- ADR-0119: Единая операторская учётная запись и SSO между интерфейсами
- groups
- ADR-0045: Только авторитетные данные IANA и ICANN для каталога и содержимого зон
- Outbox
- healthcheck
- Connection
- build
- ADR-0096: Независимая от потребителей и горизонтально масштабируемая поставка translator-service
- x-telemetry-client
- ADR-0110: Общая диагностика translator-service в группе default
- 20261017-0143-advance-qwen3-binary-site-lora.md
- ADR-0111: Отдельный операторский вход и явные режимы запуска
- ADR-0044: Точные разрешения для закрытых служебных входов исследования
- test_fencing_launcher.py
- ADR-0038: Независимое глобальное заполнение фронтира
- ADR-0036: Допуск внешних источников и операторская проверка
- ADR-0155: Автоматическое восстановление после временной паузы
- ADR-0039: Служебные входы исследования и доказательная очередь оператора
- python-tests
- Clean-room воспроизведение полного локального профиля
- ADR-0061: Естественный поток операторских решений и адаптивная готовность корпуса crawler
- translator-service/USER_MANUAL.md
- ADR-0176: Физическая группа управления исследованием
- operator_translation.py
- workflow_admission.py
- Техническая телеметрия и подтверждение устойчивой доставки
- include
- 20261009-0101-provider-injected-platform-ui.md
- Kafka — руководство пользователя
- pathlib
- volumes
- FaultHandler
- prepare_identity_volume.py
- tls_config
- volumes
- Владельческая workload identity
- backend_ack
- test_preplacement_scope_conflict_never_launches_a_writer
- HTTP endpoints Public Egress Gateway
- plistlib
- include
- Platform UI — проверки поставки
- 20261026-0158-deep-screening-sensor-surface.md
- stat
- steps
- 20261007-0082-self-contained-service-delivery.md
- ADR-0090: Границы конфигурации инфраструктурных компонентов
- Delivery — руководство пользователя
- ADR-0062: Асимметричный classifier безопасного отсева отрицательных Web-источников
- install
- Спецификация Public Egress Gateway
- ui-tests
- Platform Infrastructure: карта каталога
- postgresql/compose.yml
- Проверки инфраструктурной композиции
- ADR-0177: Точная цель исследования и кандидат логического источника
- include
- ADR-0121: Единственная политика без семейства и ключа
- keycloak/USER_MANUAL.md
- ReloadingTLS
- ADR-0006: Владение данными и производные проекции
- stop
- test_database_outage_never_commits_or_polls_next_message
- ADR-0092: Техническая идентичность инфраструктурного MinIO
- ADR-0104: Все режимы Compose принадлежат сервисным поставкам
- up
- check_state.py
- test_existing_topics_are_verified_without_empty_creation
- canonical
- Руководство: Проверки инфраструктурной композиции
- 00-INFRA-20261106-0002-infrastructure-repository-layout — Имя и корень инфраструктурного репозитория
- swagger-live-result.md
- test_client_health.py
- check_routes.py
- ADR-0042: Выбор хранилища по нагрузке и ограниченному контексту
- ADR-0078: Асинхронный каскад отбора и исследования источников
- ADR-0093: Многоплощадочная топология инфраструктурного MinIO
- keycloak-entrypoint.sh
- 00-INFRA-20261106-0003-owner-boundaries-and-consumer-resources — Границы владельцев и ресурсы потребителей
- GatewayMetrics
- delivered
- Изменения translator-service
- presentation.ts
- compose.local.yml
- 00-INFRA-20261106-0006-technical-storage-boundaries — Границы технических хранилищ
- Observability — руководство по оркестрации
- 00-INFRA-20261106-0010-bounded-recovery-and-process-control — Ограниченное восстановление и управление процессами
- 00-INFRA-20261106-0008-platform-ui-owner-injection — Владельческая инъекция Platform UI
- single-node-lifecycle-result.md
- configure-site-replication.sh
- generate-local-configuration.sh
- healthcheck.sh
- provision-bucket.sh
- 00-INFRA-20261106-0009-independent-observability-and-telemetry — Самостоятельная наблюдаемость и устойчивая телеметрия
- ADR-0079: Имя быстрой стадии Discovery — base-screening
- ADR-0129: Base Screening является буквальным фильтром политики
- client.sh
- cleanup_resources
- 00-INFRA-20261106-0014-product-readiness-and-site-admission — Готовность продукта и допуск площадки
- ADR-0130: Приём очереди Base Screening отделён от чтения Web
- 00-INFRA-20261109-0016-opaque-provider-runtime-egress — Сеть внешнего непрозрачного провайдера
- inventory
- ADR-0131: Ручные маршрутные решения Base Screening
- entrypoint.sh
- ADR-0132: Встроенное управление обработкой очереди Base Screening
- ADR-0133: Технический отсев и последовательные повторные проверки Base Screening
- aggregate
- ADR-0135: Публикация Base Screening не зависит от Web-обработки
- ADR-0138: Технические идентификаторы операторских команд Base Screening создаёт backend
- bootstrap.sh script
- ADR-0166: Полный владельческий жизненный цикл конечных сертификатов
- sql-operator-result.md
- ADR-0122: Симметричная декларация темы без логики сопоставления
- translator-service/test/status-labels-result.md
- Стоимость проб и приоритет CPU — 19 октября 2026 года
- Ограниченное восстановление инфраструктуры — 18 октября 2026
- production-readiness.md
- Повторный запуск инфраструктуры — 26 октября 2026
- USER_MANUAL.md
- ADR-0123: Стабильный операторский HTTP API по редакции политики
- test_recovery_during_guard_does_not_restart
- compose.compute-worker.mtls.yml
- ADR-0139: Готовность продукта Base Screening отделена от допуска конкретной production-платформы
- publisher_health_probe.py
- observability/test/standalone-validation-result.md
- Автоматическое восстановление после паузы — 23 октября 2026
- Сохраняющая остановка, очистка и запуск — 25 октября 2026
- Устойчивые события восстановления — 23 октября 2026
- ADR-0127: Независимые целевые действия политики для Connector Builder
- Развёртывание Platform Infrastructure
- Ключевые архитектурные решения Platform Infrastructure
- inherited-adrs/INDEX.md
- local
- Официальные источники архитектурных и эксплуатационных решений
- x-database-identity
- translator-service/test/status-validation-result.md
- Диагностика listener и восстановление приёмника — 21 октября 2026
- volumes
- Platform Infrastructure — композиция владельцев
- x-provider-secret
- AELEV Platform Infrastructure
- Контейнерный CLI ограниченного восстановления — 21 октября 2026
- Пользовательские планировщики ограничителя — 22 октября 2026
- Сохраняющий общий запуск — 23 октября 2026
- Подтверждение аварийного выхода — 25 октября 2026
- Структура поставок и инструкции по секретам
- Handler
- healthcheck
- Первоначальная регистрация в существующем восстановлении
- FullLocalContractTests
- grpc.md
- connect
- Восстановление потерянного ответа рестарта — 21 октября 2026
- local-http-validation-result.md
- CONVENTIONS.md
- ADR-0151: Физическая группа и совместная композиция Discovery Engine
- gateway.py
- Аудит документации инфраструктуры
- AGENTS.md
- pre_promote
- services
- services
- ADR-0148: Ограниченное локальное восстановление инфраструктуры
- healthcheck
- otel-collector/status_publisher.py
- 00-INFRA-20261106-0007-workload-and-operator-identity.md
- Жизненный цикл вычислителя и давление памяти — 26 октября 2026
- prometheus/USER_MANUAL.md
- platform-ui/test/lifecycle.py
- Сохранение истории остановленных предшественников — 22 октября 2026

## God Nodes (most connected - your core abstractions)
1. `error()` - 83 edges
2. `commit()` - 67 edges
3. `environment` - 53 edges
4. `up()` - 52 edges
5. `Settings` - 50 edges
6. `create_app()` - 43 edges
7. `FencingError` - 42 edges
8. `once()` - 42 edges
9. `Claim` - 40 edges
10. `Journal` - 39 edges

## Surprising Connections (you probably didn't know these)
- `Каталог ролей` --references--> `operation()`  [INFERRED]
  docs/api/placement.md → bootstrap.py
- `Доставка и отказ` --references--> `certificates()`  [INFERRED]
  CERTIFICATE_DELIVERY.md → observability/grafana/test/onboarding.py
- `Endpoints, показанные в Swagger` --references--> `headers()`  [INFERRED]
  public-egress-gateway/ENDPOINTS.md → platform-ui/test/test_api.py
- `Тело `POST /v1/fetch`` --references--> `headers()`  [INFERRED]
  public-egress-gateway/ENDPOINTS.md → platform-ui/test/test_api.py
- `Критерии проверки` --references--> `local()`  [INFERRED]
  docs/audit/inherited-adrs/20261008-0090-infrastructure-configuration-boundaries.md → postgresql/test/test_health.py

## Import Cycles
- None detected.

## Communities (633 total, 50 thin omitted)

### Community 0 - "certificate_lifecycle.py"
Cohesion: 0.13
Nodes (16): audit(), digest(), discover_egress_states(), discover_states(), egress_lifecycle(), fresh(), generic_lifecycles(), Lifecycle (+8 more)

### Community 1 - "Store"
Cohesion: 0.17
Nodes (22): Description, Status, Store, test_component_description_change_and_reactivation_need_new_reports(), test_component_freshness_does_not_inherit_parent(), test_connection_timeout_is_not_an_unsubscribe_or_observation(), test_graceful_withdrawal_and_return_preserve_identity(), test_legacy_database_migration_preserves_description_and_status() (+14 more)

### Community 2 - "time"
Cohesion: 0.04
Nodes (90): Решение, История инфраструктурной оркестрации, account_native(), adopt_stopped(), proof(), atomic(), automatic_block(), automatic_dispatch() (+82 more)

### Community 3 - "public-egress-gateway/renewal.py"
Cohesion: 0.16
Nodes (17): atomic(), audit_guard(), describe(), load(), enroll(), enroll_server(), expiry(), grant_digest() (+9 more)

### Community 4 - "Доставка закреплённого пакета на узел, версия 1"
Cohesion: 0.40
Nodes (5): Request и автоматический workflow, Два вида пакетов, Доказательства, Доставка закреплённого пакета на узел, версия 1, Проверки и устойчивость

### Community 5 - "uuid"
Cohesion: 0.09
Nodes (38): digest(), event_name(), parse(), result_bytes(), validators(), request_bytes(), Repository, verify() (+30 more)

### Community 6 - "node_execution.py"
Cohesion: 0.12
Nodes (17): absolute(), checksum(), encode(), ExecutionError, invoke(), retain(), main(), private() (+9 more)

### Community 7 - "require"
Cohesion: 0.13
Nodes (18): atomic(), bind_delivery(), check(), delivery_operator(), install(), lock(), main(), native() (+10 more)

### Community 8 - "os"
Cohesion: 0.07
Nodes (33): clear(), healthy(), process_start(), publish(), fixture(), signal(), test_central_archive_uses_the_same_local_incarnation_signal(), test_invalid_signals_fail_closed() (+25 more)

### Community 9 - "test_infrastructure/test_orchestration.py"
Cohesion: 0.07
Nodes (26): status(), test_administrative_names_are_owned_without_root_overrides(), test_bounded_on_failure_role_is_ready_after_successful_exit(), test_grafana_failure_keeps_only_fixed_markers_and_no_message_values(), test_group_start_failure_is_reduced_to_fixed_code(), test_group_startup_diagnostic_has_only_bounded_state(), test_group_startup_diagnostic_keeps_bounded_health_state(), test_healthchecked_restart_no_role_fails_immediately_after_exit() (+18 more)

### Community 10 - "with"
Cohesion: 0.05
Nodes (43): concurrency, cancel-in-progress, group, DIGEST, jobs, publish, name, permissions (+35 more)

### Community 11 - "test_automatic_recovery.py"
Cohesion: 0.13
Nodes (27): automatic(), docker(), step(), test_compose_dependency_wait_does_not_spend_attempt(), test_compose_handoff_preserves_an_unrelated_protective_block(), test_existing_automatic_hold_is_not_cancelled_by_enable(), test_external_start_rearms_observation_not_the_stopped_process(), test_healthy_compose_replacement_is_handed_off_automatically() (+19 more)

### Community 12 - "environment"
Cohesion: 0.06
Nodes (35): create_host_path, AELEV_INFRASTRUCTURE_KAFKA_UI_BROKER_ENDPOINT, AELEV_INFRASTRUCTURE_KAFKA_UI_BROKER_PROTOCOL, CLUSTER_ID, KAFKA_ADVERTISED_LISTENERS, KAFKA_ALLOW_EVERYONE_IF_NO_ACL_FOUND, KAFKA_AUTHORIZER_CLASS_NAME, KAFKA_CONTROLLER_QUORUM_VOTERS (+27 more)

### Community 13 - "environment"
Cohesion: 0.04
Nodes (53): GF_ANALYTICS_CHECK_FOR_UPDATES, GF_ANALYTICS_REPORTING_ENABLED, GF_AUTH_ANONYMOUS_ENABLED, GF_AUTH_BASIC_ENABLED, GF_AUTH_DISABLE_LOGIN_FORM, GF_AUTH_GENERIC_OAUTH_ALLOW_ASSIGN_GRAFANA_ADMIN, GF_AUTH_GENERIC_OAUTH_ALLOW_SIGN_UP, GF_AUTH_GENERIC_OAUTH_API_URL (+45 more)

### Community 14 - "postgresql/renewal.py"
Cohesion: 0.14
Nodes (17): atomic(), bind_delivery(), bindings(), certificate_info(), delivery_operator(), digest(), enroll(), expires_at() (+9 more)

### Community 15 - "test_fencing.py"
Cohesion: 0.11
Nodes (35): Claim, configured(), docker_calls(), pod(), return_once(), test_bad_durable_state_never_authorizes_docker_action(), test_changed_lease_after_termination_preserves_intent_but_never_starts(), test_changed_lease_prevents_action() (+27 more)

### Community 16 - "renewal_delivery.py"
Cohesion: 0.16
Nodes (15): artifact(), bind(), command(), DeliveryError, encoded(), need(), preserved_python(), public_certificate() (+7 more)

### Community 17 - "environment"
Cohesion: 0.10
Nodes (50): AELEV_ENVIRONMENT, AELEV_INFRASTRUCTURE_TRANSLATOR_API_CONTAINER_PORT, AELEV_INFRASTRUCTURE_TRANSLATOR_API_PUBLIC_URL, AELEV_INFRASTRUCTURE_TRANSLATOR_ENVIRONMENT, AELEV_INFRASTRUCTURE_TRANSLATOR_UI_AUDIENCE, AELEV_INFRASTRUCTURE_TRANSLATOR_UI_CLIENT_ID, AELEV_INFRASTRUCTURE_TRANSLATOR_UI_DESCRIPTION_REVISION, AELEV_INFRASTRUCTURE_TRANSLATOR_UI_IDENTITY_URL (+42 more)

### Community 18 - "test_delivery_http.py"
Cohesion: 0.10
Nodes (30): critical_failure(), Delivery, DeliveryServer, failure_context(), main(), record_failure(), run(), Settings (+22 more)

### Community 19 - "App.tsx"
Cohesion: 0.09
Nodes (41): vitest@4.1.12, App(), ownerRefreshMessage(), refreshExpired(), RefreshState, reportSummary, UNKNOWN_REFRESH, DataRefreshIndicator() (+33 more)

### Community 20 - "multi-site-lifecycle.test.sh"
Cohesion: 0.04
Nodes (48): AELEV_INFRASTRUCTURE_MINIO_BIND, AELEV_INFRASTRUCTURE_MINIO_COMPOSE_PROJECT, AELEV_INFRASTRUCTURE_MINIO_INGRESS_NETWORK, AELEV_INFRASTRUCTURE_MINIO_NETWORK, AELEV_INFRASTRUCTURE_MINIO_PARITY, AELEV_INFRASTRUCTURE_MINIO_PROVISION_ACCESS_KEY, AELEV_INFRASTRUCTURE_MINIO_PROVISION_BUCKET, AELEV_INFRASTRUCTURE_MINIO_PROVISION_POLICY (+40 more)

### Community 21 - "postgresql/test/test_renewal.py"
Cohesion: 0.07
Nodes (24): bundle(), test_bound_material_drift_blocks_renewal(), test_current_sql_authorization_required_before_issuance(), test_delivery_is_public_only_and_revocation_sends_no_leaf(), test_duplicate_input_fields_rejected(), test_failed_candidate_not_published_and_retry_reuses_it(), test_failed_volume_delivery_marks_existing_host_report_negative(), test_lost_publication_ack_reconciles_without_new_issuance() (+16 more)

### Community 22 - "sender"
Cohesion: 0.05
Nodes (47): create_host_path, PYTHONDONTWRITEBYTECODE, PYTHONUNBUFFERED, cap_drop, entrypoint, environment, group_add, image (+39 more)

### Community 23 - "FencingError"
Cohesion: 0.09
Nodes (15): Docker, FencingError, IntentStore, main(), binding(), check_daemon(), exclusive(), execute() (+7 more)

### Community 24 - "kafka-acl-provisioner"
Cohesion: 0.07
Nodes (29): create_host_path, KAFKA_HEAP_OPTS, cap_drop, cpus, entrypoint, environment, extra_hosts, image (+21 more)

### Community 25 - "bootstrap.py"
Cohesion: 0.13
Nodes (34): compose(), docker_bridge_gateway(), execute(), info(), initialize(), initialize_additive_local_paths(), initialize_env(), initialize_keycloak() (+26 more)

### Community 26 - "compose.remote.yml"
Cohesion: 0.05
Nodes (44): create_host_path, name, x-background-health, interval, retries, test, timeout, x-database-identity (+36 more)

### Community 27 - "postgresql-fencer"
Cohesion: 0.04
Nodes (48): create_host_path, context, dockerfile, target, AELEV_INFRASTRUCTURE_POSTGRESQL_ADMIN_USER, AELEV_INFRASTRUCTURE_POSTGRESQL_CLUSTER, AELEV_INFRASTRUCTURE_POSTGRESQL_FENCING_DOCKER_SSH_BINDINGS, AELEV_INFRASTRUCTURE_POSTGRESQL_FENCING_DOCKER_TRANSPORT (+40 more)

### Community 28 - "subprocess"
Cohesion: 0.03
Nodes (44): main(), main(), check(), module(), wait_component(), main(), operator_identity(), main() (+36 more)

### Community 29 - "platform-ui/test/test_api.py"
Cohesion: 0.17
Nodes (33): create_app(), modules(), publisher(), require(), Settings, cfg(), components(), description() (+25 more)

### Community 30 - "tempo.yml"
Cohesion: 0.05
Nodes (41): block_retention, compactor, compaction, distributor, receivers, endpoint, tls, endpoint (+33 more)

### Community 31 - "loki.yml"
Cohesion: 0.05
Nodes (39): analytics, reporting_enabled, auth_enabled, common, instance_addr, path_prefix, replication_factor, ring (+31 more)

### Community 32 - "with"
Cohesion: 0.05
Nodes (42): concurrency, cancel-in-progress, group, DIGEST, jobs, publish, name, permissions (+34 more)

### Community 33 - "test_recovery_schedulers.py"
Cohesion: 0.08
Nodes (34): install(), install_scheduler(), powershell(), private(), ps_literal(), scheduler(), scheduler_label(), scheduler_loaded() (+26 more)

### Community 34 - "minio/compose.yml"
Cohesion: 0.06
Nodes (36): create_host_path, name, x-minio-client, image, x-minio-image, image, x-root-password-mount, bind (+28 more)

### Community 35 - "x-ui-status-environment"
Cohesion: 0.06
Nodes (36): x-ui-status-environment, AELEV_ENVIRONMENT, AELEV_INFRASTRUCTURE_TRANSLATOR_API_CONTAINER_PORT, AELEV_INFRASTRUCTURE_TRANSLATOR_API_PUBLIC_URL, AELEV_INFRASTRUCTURE_TRANSLATOR_ENVIRONMENT, AELEV_INFRASTRUCTURE_TRANSLATOR_UI_AUDIENCE, AELEV_INFRASTRUCTURE_TRANSLATOR_UI_CLIENT_ID, AELEV_INFRASTRUCTURE_TRANSLATOR_UI_DESCRIPTION_REVISION (+28 more)

### Community 36 - "with"
Cohesion: 0.05
Nodes (41): concurrency, cancel-in-progress, group, DIGEST, jobs, publish, name, permissions (+33 more)

### Community 37 - "blackbox-exporter/USER_MANUAL.md"
Cohesion: 0.06
Nodes (24): Keycloak — собственная ссылка «Открыть», История изменений, Blackbox Exporter: карта каталога, Blackbox Exporter, Запуск, Навигация, Основные возможности, blackbox-exporter: спецификация самостоятельной поставки (+16 more)

### Community 38 - "environment"
Cohesion: 0.18
Nodes (35): AELEV_INFRASTRUCTURE_POSTGRESQL_ADMIN_USER, AELEV_INFRASTRUCTURE_POSTGRESQL_CLUSTER, AELEV_INFRASTRUCTURE_POSTGRESQL_FENCING_MODE, AELEV_INFRASTRUCTURE_POSTGRESQL_MAX_CONNECTIONS, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_1_ETCD_CLIENT_PORT, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_1_ETCD_HOST, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_1_HOST, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_1_PORT (+27 more)

### Community 39 - "with"
Cohesion: 0.05
Nodes (41): concurrency, cancel-in-progress, group, DIGEST, GH_TOKEN, jobs, publish, name (+33 more)

### Community 40 - "test_renewal_delivery.py"
Cohesion: 0.16
Nodes (16): bind(), bound(), command(), test_artifact_repeat_with_previous_private_bytecode(), atomic(), test_changed_binding_never_dispatches(), changed(), test_existing_timer_upgrade_and_exact_recovery() (+8 more)

### Community 41 - "shutil"
Cohesion: 0.05
Nodes (42): atomic(), expires_at(), fingerprint(), main(), openssl(), prepare(), regular(), stage() (+34 more)

### Community 42 - "QueueServiceApp.tsx"
Cohesion: 0.09
Nodes (40): Интерфейсы: Platform UI SDK, DeliveryStatusPanel(), DeliverySummary, operatorReceiptItems(), parseDeliverySummary(), ReceiptItem, EvidenceDialog(), useModuleLanguage() (+32 more)

### Community 43 - "test_recovery_upgrade.py"
Cohesion: 0.16
Nodes (8): fixture(), test_completed_upgrade_does_not_enable_later_manually_stopped_timer(), test_upgrade_does_not_accept_changed_completed_plist(), test_upgrade_does_not_enable_manually_stopped_timer(), test_upgrade_keeps_state_interpreter_timer_and_old_artifacts(), test_upgrade_reconciles_lost_bootstrap_ack(), test_upgrade_refuses_changed_script_and_container_window(), test_upgrade_waits_for_watch_to_finish_after_bootout()

### Community 44 - "exports"
Cohesion: 0.07
Nodes (32): exports, ./dataRefresh, ./DataRefreshIndicator, ./DeliveryStatusPanel, ./deliverySummary, ./EvidenceDialog, ./moduleAuth, ./moduleRuntime (+24 more)

### Community 45 - "test_experiment.py"
Cohesion: 0.06
Nodes (55): benchmark(), cache_directory(), clean(), compute_state(), digest(), docker(), download(), historical_madlad_lock() (+47 more)

### Community 46 - "keycloak/test/test_status_publisher.py"
Cohesion: 0.07
Nodes (38): cfg(), test_administrative_password_requires_a_regular_nonempty_file(), test_components_have_independent_evidence(), test_cycle_repeats_exact_pending_after_lost_confirmation(), test_description_only_identifies_its_owner(), test_duplicate_database_check_is_not_false_success(), test_failed_token_does_not_clear_pending(), test_foreign_uuid_cannot_reset_volume() (+30 more)

### Community 47 - "GatewayHandler"
Cohesion: 0.09
Nodes (7): AttributeSpan, DocumentationHandler, FetchRequest, GatewayHandler, GatewayRejected, PinnedHTTPConnection, PinnedHTTPSConnection

### Community 48 - "remote_write"
Cohesion: 0.07
Nodes (29): owner_id, service, global, external_labels, scrape_interval, scrape_timeout, batch_send_deadline, capacity (+21 more)

### Community 49 - "platform-ui-injection.md"
Cohesion: 0.04
Nodes (44): Официальные основания, Проверки исходников, артефактов и образов, Запуск и проверки, Клиент Platform UI, Навигация, Основные возможности, Официальные руководства, Руководство: Клиент Platform UI (+36 more)

### Community 50 - "json"
Cohesion: 0.03
Nodes (53): check(), command(), check(), command(), check(), command(), check(), command() (+45 more)

### Community 51 - "test_operator_translation.py"
Cohesion: 0.11
Nodes (12): TranslationInput, configuration(), no_sleep(), test_busy_rejects_before_producer_or_storage(), test_enable_flag_is_required_and_explicit(), test_input_is_bounded_and_not_a_foreign_job_lookup(), test_invalid_enable_flag_never_falls_back(), test_operator_limits_are_validated() (+4 more)

### Community 52 - "translator_service/api.py"
Cohesion: 0.09
Nodes (15): _ClusterMetadata, components(), read_status(), ready(), status(), _TopicMetadata, verify_kafka(), observe_provider() (+7 more)

### Community 53 - "with"
Cohesion: 0.05
Nodes (43): concurrency, cancel-in-progress, group, default, description, options, type, default (+35 more)

### Community 54 - "20261006-0080-filter-only-discovery-cascade.md"
Cohesion: 0.04
Nodes (50): ADR-0080: Каскад Discovery выполняет только тематическую фильтрацию, Проверки, Решение, Совместимость и переключение, ADR-0140: Очередь неопределённости Advance Screening принадлежит оператору, Контекст, Критерии выбора, Миграция и откат (+42 more)

### Community 55 - "full_runtime.py"
Cohesion: 0.12
Nodes (15): command(), completed_dependencies(), containers(), contract(), execute_full(), guard_existing(), pending_services(), plan() (+7 more)

### Community 56 - "test_restart_intent.py"
Cohesion: 0.15
Nodes (11): fixture(), stored(), test_last_lost_ack_does_not_replenish_exhausted_budget(), lost(), test_late_new_process_is_observed_not_restarted(), test_legacy_policy_ambiguity_is_not_reinterpreted(), test_lost_ack_reconciles_exact_phase_without_spending_again(), test_native_retry_during_pending_policy_uses_same_budget() (+3 more)

### Community 57 - "Проверка руководства подключения: PASS"
Cohesion: 0.33
Nodes (6): Очистка и ограничения, Повтор перед отправкой в main, Повтор проверки, Подтверждения, Проверка руководства подключения: PASS, Устранённые ошибки самой проверки

### Community 58 - "login-expiry.cjs"
Cohesion: 0.07
Nodes (22): assert, { chromium }, { createHash, randomBytes }, { createServer }, directory, docker(), { execFileSync, spawnSync }, { join } (+14 more)

### Community 59 - "test_infrastructure/lifecycle.py"
Cohesion: 0.16
Nodes (26): assert_sequence_advanced(), bounded_container_logs(), capture_grafana_startup_markers(), capture_group_startup_diagnostic(), capture_kafka_startup_diagnostic(), capture_minio_node_diagnostic(), capture_startup_diagnostic(), classify_group_start_failure() (+18 more)

### Community 60 - "minio-site-a-1"
Cohesion: 0.09
Nodes (27): aliases, command, image, networks, ports, restart, networks, networks (+19 more)

### Community 61 - "test_ha_cleanup.py"
Cohesion: 0.19
Nodes (13): owned_resources(), remove_never_started_helpers(), verify_cleanup(), helper(), test_concurrent_start_rejection_never_uses_force_or_repeats(), docker(), test_invalid_scope_never_queries_docker(), test_inventory_failure_is_never_an_empty_success() (+5 more)

### Community 62 - "test_authorization.py"
Cohesion: 0.16
Nodes (15): GrantStore, identity_filename(), IdentityApplications, grant(), install(), test_duplicate_json_and_external_symlinks_fail_closed(), test_failed_local_audit_prevents_admission_change(), test_foreign_trust_domain_cannot_use_an_approved_file() (+7 more)

### Community 63 - "with"
Cohesion: 0.06
Nodes (35): SUBJECT_IMAGE, SUBJECT_SOURCE, description, required, type, image, source, jobs (+27 more)

### Community 64 - "local-publisher.py"
Cohesion: 0.14
Nodes (12): issue(), mutate(), journal(), LoginForm, main(), Operator, origin(), private() (+4 more)

### Community 65 - "kafka/USER_MANUAL.md"
Cohesion: 0.07
Nodes (23): 00-INFRA-20261106-0005-kafka-cloudevents-contracts — Kafka и управление событийными контрактами, Ключевые решения, Контекст, Официальные основания, Последствия, Проверка и откат, Envelope и устойчивость, Владение Kafka-событиями инфраструктуры (+15 more)

### Community 66 - "remote_write"
Cohesion: 0.07
Nodes (26): owner_id, service, global, external_labels, scrape_interval, scrape_timeout, batch_send_deadline, capacity (+18 more)

### Community 67 - "platform-ui/package.json"
Cohesion: 0.09
Nodes (27): dependencies, keycloak-js@26.2.0, react@19.1.1, react-dom@19.1.1, devDependencies, @types/react@19.1.10, @types/react-dom@19.1.7, typescript@5.9.2 (+19 more)

### Community 68 - "validate"
Cohesion: 0.14
Nodes (13): validate(), test_all_settings_are_owned_and_no_compose_defaults(), test_all_settings_are_owned_and_no_compose_defaults(), model(), test_all_settings_are_owned_and_no_compose_defaults(), test_complete_owner_model(), test_init_is_explicit_and_has_no_network_or_secrets(), test_missing_setting_is_not_replaced() (+5 more)

### Community 69 - "environment"
Cohesion: 0.26
Nodes (26): environment, environment, environment, environment, AELEV_INFRASTRUCTURE_BLACKBOX_EXPORTER_OPERATOR_BACKCHANNEL, AELEV_INFRASTRUCTURE_BLACKBOX_EXPORTER_OPERATOR_BIND, AELEV_INFRASTRUCTURE_BLACKBOX_EXPORTER_OPERATOR_CLIENT_ID, AELEV_INFRASTRUCTURE_BLACKBOX_EXPORTER_OPERATOR_IDENTITY_URL (+18 more)

### Community 70 - "provision"
Cohesion: 0.08
Nodes (14): _call(), client_description(), exact_operator(), https_origin(), provision(), _read_admin(), required(), _write_secret() (+6 more)

### Community 71 - "environment"
Cohesion: 0.26
Nodes (26): AELEV_INFRASTRUCTURE_PROMETHEUS_OPERATOR_BACKCHANNEL, AELEV_INFRASTRUCTURE_PROMETHEUS_OPERATOR_BIND, AELEV_INFRASTRUCTURE_PROMETHEUS_OPERATOR_CLIENT_ID, AELEV_INFRASTRUCTURE_PROMETHEUS_OPERATOR_IDENTITY_URL, AELEV_INFRASTRUCTURE_PROMETHEUS_OPERATOR_MODE, AELEV_INFRASTRUCTURE_PROMETHEUS_OPERATOR_PORT, AELEV_INFRASTRUCTURE_PROMETHEUS_OPERATOR_PUBLIC_URL, AELEV_INFRASTRUCTURE_PROMETHEUS_OPERATOR_REALM (+18 more)

### Community 72 - "typing"
Cohesion: 0.03
Nodes (23): main(), check(), main(), run(), read_dcs(), confirmed_claim(), probe(), configure() (+15 more)

### Community 73 - "environment"
Cohesion: 0.21
Nodes (26): ETCD_ADVERTISE_CLIENT_URLS, ETCD_AUTO_COMPACTION_RETENTION, ETCD_CERT_FILE, ETCD_CLIENT_CERT_AUTH, ETCD_DATA_DIR, ETCD_ELECTION_TIMEOUT, ETCD_HEARTBEAT_INTERVAL, ETCD_INITIAL_ADVERTISE_PEER_URLS (+18 more)

### Community 74 - "test_operator_auth.py"
Cohesion: 0.05
Nodes (46): ApiError, Client, identifier(), main(), read_secret(), worker(), Verifier, client_for() (+38 more)

### Community 75 - "Руководство translator-service"
Cohesion: 0.13
Nodes (15): Группы и операции Swagger, Диагностика и восстановление, Ограниченное восстановление, Операторский перевод, Отдельный образ издателя, Официальные руководства, Порядок очереди и повторы, Руководство translator-service (+7 more)

### Community 76 - "translator-service-status-provision"
Cohesion: 0.07
Nodes (28): POSTGRES_DB, POSTGRES_INITDB_ARGS, POSTGRES_PASSWORD_FILE, POSTGRES_USER, translator-data, services, translator-database, translator-service-status-provision (+20 more)

### Community 77 - "main"
Cohesion: 0.38
Nodes (5): main(), capture(), health_response(), module_response(), URLMessage

### Community 78 - "metrics"
Cohesion: 0.17
Nodes (10): 5. Запуск сборщика и доставка в центр, Swagger и группы endpoints, translator-service: нормативная спецификация, Вход и вычисления, Поставка и безопасность, Управление и восстановление, Устойчивый результат, metrics() (+2 more)

### Community 79 - "translator-service/test/test_runtime.py"
Cohesion: 0.17
Nodes (6): test_compute_sends_only_text_and_languages_to_opaque_provider(), test_execution_duration_measures_only_compute_and_preserves_v1(), test_long_translation_resumes_durable_segments(), test_production_repository_requires_verify_full(), test_repository_accepts_only_supported_environment_transport(), test_topic_retention_is_declared_by_translator_not_broker()

### Community 80 - "modules.ts"
Cohesion: 0.12
Nodes (18): DataRefreshEvent, DataRefreshPhase, DataRefreshReporter, DataRefreshStatus, boundedString(), Language, ModuleMessage, onlyKeys() (+10 more)

### Community 81 - "serve"
Cohesion: 0.10
Nodes (12): Kubernetes, NoKubernetesRedirect, request_json(), serve(), authorized(), do_GET(), do_POST(), record() (+4 more)

### Community 82 - "Исходные тексты и полученные переводы"
Cohesion: 0.08
Nodes (25): climate-observatory-sentence (en → de), climate-observatory-term (en → de), de-en-negation (de → en), en-de-technical (en → de), en-ru-context (en → ru), en-ru-identifier (en → ru), en-ru-negation (en → ru), en-ru-newlines (en → ru) (+17 more)

### Community 83 - "re"
Cohesion: 0.04
Nodes (62): apply(), document(), main(), preflight(), request(), require(), result(), run() (+54 more)

### Community 84 - "test_onboarding.py"
Cohesion: 0.21
Nodes (16): cfg(), example(), publisher(), test_component_examples_match_contract_and_persist(), test_descriptions_match_canonical_model(), test_journal_rollback_example_preserves_legacy_sequence(), test_journal_rollback_rejects_receiver_storage(), test_manual_external_link_examples() (+8 more)

### Community 85 - "TranslatorConfigurationTest"
Cohesion: 0.13
Nodes (4): _clean_environment(), _resolved_compose(), _resolved_compute(), TranslatorConfigurationTest

### Community 86 - "tempfile"
Cohesion: 0.06
Nodes (19): atomic(), certificate(), encoded(), main(), public_bundle(), read(), require(), run() (+11 more)

### Community 87 - "delivery/renewal.py"
Cohesion: 0.16
Nodes (14): bound(), candidate_same_scope(), enroll(), expiry(), export_issuers(), extension_blocks(), material(), openssl() (+6 more)

### Community 88 - "main"
Cohesion: 0.18
Nodes (11): configure_login_theme(), event(), https_url(), main(), provision(), realm_admin(), admin(), RealmAdmin (+3 more)

### Community 89 - "minio-site-a-2"
Cohesion: 0.08
Nodes (24): command, image, ports, restart, command, image, ports, restart (+16 more)

### Community 90 - "grafana-configuration-init"
Cohesion: 0.08
Nodes (23): cap_add, cap_drop, command, entrypoint, image, network_mode, profiles, read_only (+15 more)

### Community 91 - "datasources"
Cohesion: 0.08
Nodes (23): apiVersion, datasources, access, isDefault, jsonData, name, secureJsonData, type (+15 more)

### Community 92 - "remote_write"
Cohesion: 0.09
Nodes (23): global, scrape_interval, scrape_timeout, batch_send_deadline, capacity, max_samples_per_send, max_shards, min_shards (+15 more)

### Community 93 - "etcd-1"
Cohesion: 0.08
Nodes (24): image, profiles, cpu_shares, entrypoint, image, mem_limit, networks, ports (+16 more)

### Community 94 - "authorization.py"
Cohesion: 0.28
Nodes (9): finite_number(), Grant, GrantRejected, hostname(), positive_int(), strict_json(), constant(), pairs() (+1 more)

### Community 95 - "request"
Cohesion: 0.17
Nodes (4): NoRedirect, Publisher, request(), timestamp()

### Community 96 - "Проверка исправления счётчиков и управления Prometheus"
Cohesion: 0.15
Nodes (12): Адресная выкладка и живое состояние, Границы доказательства, Причина и регрессии, Проверка исправления счётчиков и управления Prometheus, Сохранность и восстановление, Обновление журнала и диагностика, PKI и границы сохранности, Подключение телеметрии gateway — 22 октября 2026 (+4 more)

### Community 97 - "blackbox-exporter"
Cohesion: 0.09
Nodes (22): cap_drop, command, extra_hosts, group_add, image, mem_limit, networks, ports (+14 more)

### Community 98 - "x-ui-status-environment"
Cohesion: 0.09
Nodes (23): x-ui-status-environment, AELEV_INFRASTRUCTURE_POSTGRESQL_FENCING_MODE, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_1_ETCD_CLIENT_PORT, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_1_ETCD_HOST, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_1_HOST, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_1_REST_PORT, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_2_ETCD_CLIENT_PORT, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_2_ETCD_HOST (+15 more)

### Community 99 - "node_artifact.py"
Cohesion: 0.29
Nodes (21): absolute(), archive_modes(), canonical(), deliver(), DeliveryError, digest(), encode(), file_hash() (+13 more)

### Community 100 - "test_cancel_suspend.py"
Cohesion: 0.22
Nodes (13): cancel(), held(), target(), test_budget_and_identity_preserved(), test_lost_docker_ack_never_repeats_update(), lost(), test_manual_stop_after_completion_is_not_undone(), test_native_exit_spends_remaining_budget() (+5 more)

### Community 101 - "health.c"
Cohesion: 0.18
Nodes (11): exchange(), failed(), main(), metadata_valid(), now_ms(), put(), string_field(), take() (+3 more)

### Community 102 - "steps"
Cohesion: 0.07
Nodes (27): GH_TOKEN, jobs, native-amd64, trial, name, runs-on, steps, strategy (+19 more)

### Community 103 - "x-status-environment"
Cohesion: 0.09
Nodes (22): x-status-environment, AELEV_INFRASTRUCTURE_BLACKBOX_EXPORTER_OPERATOR_BACKCHANNEL, AELEV_INFRASTRUCTURE_BLACKBOX_EXPORTER_OPERATOR_BIND, AELEV_INFRASTRUCTURE_BLACKBOX_EXPORTER_OPERATOR_CLIENT_ID, AELEV_INFRASTRUCTURE_BLACKBOX_EXPORTER_OPERATOR_IDENTITY_URL, AELEV_INFRASTRUCTURE_BLACKBOX_EXPORTER_OPERATOR_MODE, AELEV_INFRASTRUCTURE_BLACKBOX_EXPORTER_OPERATOR_PORT, AELEV_INFRASTRUCTURE_BLACKBOX_EXPORTER_OPERATOR_PUBLIC_URL (+14 more)

### Community 104 - "x-status-environment"
Cohesion: 0.09
Nodes (22): x-status-environment, AELEV_INFRASTRUCTURE_PROMETHEUS_OPERATOR_BACKCHANNEL, AELEV_INFRASTRUCTURE_PROMETHEUS_OPERATOR_BIND, AELEV_INFRASTRUCTURE_PROMETHEUS_OPERATOR_CLIENT_ID, AELEV_INFRASTRUCTURE_PROMETHEUS_OPERATOR_IDENTITY_URL, AELEV_INFRASTRUCTURE_PROMETHEUS_OPERATOR_MODE, AELEV_INFRASTRUCTURE_PROMETHEUS_OPERATOR_PORT, AELEV_INFRASTRUCTURE_PROMETHEUS_OPERATOR_PUBLIC_URL (+14 more)

### Community 105 - "Changelog"
Cohesion: 0.09
Nodes (22): 2026-08-12, 2026-08-18, 2026-08-24, 2026-08-25, 2026-08-28, 2026-08-29, 2026-08-30, 2026-08-31 (+14 more)

### Community 106 - "test_fencing_return.py"
Cohesion: 0.13
Nodes (18): rig(), call(), test_absence_needs_two_valid_native_member_responses(), test_absent_or_changed_lease_defers_without_spending_attempt(), test_cancel_and_rpc_share_nonblocking_file_and_node_locks(), test_confirmed_absence_returns_only_owned_intent(), test_failed_start_budget_survives_worker_restarts_and_cooldown(), test_interrupted_phase_resumes_exact_stopped_process() (+10 more)

### Community 107 - "public-egress-gateway/compose.yml"
Cohesion: 0.09
Nodes (21): name, name, name, services, volumes, public-egress-gateway-status-data, public-egress-gateway-telemetry-data, x-build (+13 more)

### Community 108 - "environment"
Cohesion: 0.09
Nodes (22): AELEV_INFRASTRUCTURE_PUBLIC_EGRESS_GATEWAY_CLIENT_CA_PATH, AELEV_INFRASTRUCTURE_PUBLIC_EGRESS_GATEWAY_DENY_CIDRS, AELEV_INFRASTRUCTURE_PUBLIC_EGRESS_GATEWAY_DOCS_LISTEN_PORT, AELEV_INFRASTRUCTURE_PUBLIC_EGRESS_GATEWAY_ENVIRONMENT, AELEV_INFRASTRUCTURE_PUBLIC_EGRESS_GATEWAY_GRANTS_DIRECTORY, AELEV_INFRASTRUCTURE_PUBLIC_EGRESS_GATEWAY_LISTEN_HOST, AELEV_INFRASTRUCTURE_PUBLIC_EGRESS_GATEWAY_LISTEN_PORT, AELEV_INFRASTRUCTURE_PUBLIC_EGRESS_GATEWAY_LOG_LEVEL (+14 more)

### Community 109 - "x-role"
Cohesion: 0.13
Nodes (22): context, target, build, build, build, build, build, build (+14 more)

### Community 110 - "Keycloak — руководство пользователя"
Cohesion: 0.10
Nodes (21): Keycloak — руководство пользователя, Восстановление давно открытой формы входа, Генерация TLS-ключа и сертификата, Лёгкая проба издателя, Назначение, Обновление журнала издателя, Остановка, обновление и резервная копия, Официальные руководства (+13 more)

### Community 112 - "api"
Cohesion: 0.08
Nodes (27): Адресация, Готовность, Единый контракт живости и готовности HTTP, Живость, ADR-0128: Самостоятельная оболочка и неактивный запуск Base Screening, Контекст, Миграция и откат, Последствия (+19 more)

### Community 113 - "args"
Cohesion: 0.25
Nodes (21): MC_COMMIT, MC_RELEASE, MINIO_COMMIT, MINIO_RELEASE, PYTHON_IMAGE, args, context, dockerfile (+13 more)

### Community 114 - "x-status-environment"
Cohesion: 0.10
Nodes (20): name, name, networks, otel-collector-ui, name, name, services, volumes (+12 more)

### Community 115 - "x-postgresql-environment"
Cohesion: 0.10
Nodes (21): x-postgresql-environment, AELEV_INFRASTRUCTURE_POSTGRESQL_ADMIN_USER, AELEV_INFRASTRUCTURE_POSTGRESQL_CLUSTER, AELEV_INFRASTRUCTURE_POSTGRESQL_FENCING_MODE, AELEV_INFRASTRUCTURE_POSTGRESQL_MAX_CONNECTIONS, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_1_ETCD_CLIENT_PORT, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_1_ETCD_HOST, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_1_HOST (+13 more)

### Community 116 - "test_provider_transport.py"
Cohesion: 0.20
Nodes (20): native(), Authority, delivered(), openssl(), server(), handle(), test_identity_renewal_during_handshake_requires_fresh_connection_before_text(), renewing() (+12 more)

### Community 117 - "full_local.py"
Cohesion: 0.15
Nodes (31): adapt_created_env_identities(), build_bom(), build_profile(), build_service_sets(), command(), compose_prefix(), display_path(), FullLocalError (+23 more)

### Community 118 - "test_recovery_events.py"
Cohesion: 0.32
Nodes (11): crash(), frame(), prepare(), docker(), test_delayed_death_in_overlapping_journal_and_tail_is_unique(), test_evicted_crash_recovers_without_reset(), test_invalid_frames_are_closed(), test_persisted_manual_action_prevents_start() (+3 more)

### Community 119 - "Journal"
Cohesion: 0.12
Nodes (24): CapacityError, digest_of(), Journal, Record, safe_reason(), test_committed_batch_survives_abrupt_process_exit(), test_central_archive_retains_projected_payload_and_can_rebuild(), test_corruption_fails_closed() (+16 more)

### Community 120 - "keycloak/test/lifecycle.py"
Cohesion: 0.25
Nodes (12): cleanup(), compose(), execute(), identity(), interrupt(), inventory(), preflight(), RejectRedirect (+4 more)

### Community 121 - "postgresql/test/test_status_publisher.py"
Cohesion: 0.24
Nodes (9): cfg(), test_etcd_probe_uses_the_node_specific_identity(), test_native_health(), test_owned_composition(), test_primary_probe_is_not_process_health(), test_watchdog_has_no_executor_component(), test_writer_requires_a_new_description_revision(), test_writer_requires_exactly_one_confirmed_primary() (+1 more)

### Community 122 - "MinIO — руководство пользователя"
Cohesion: 0.10
Nodes (20): MinIO — руководство пользователя, Изолированный тест жизненного цикла и отказов, Каждая строка `.env`, Локальная подготовка и запуск, Лёгкая проба издателя, Назначение, Обновление журнала издателя, Остановка и обновление (+12 more)

### Community 123 - "Blackbox Exporter — руководство пользователя"
Cohesion: 0.17
Nodes (12): Blackbox Exporter — руководство пользователя, Локальная проба живости, Лёгкая проба издателя, Обновление журнала издателя, Обслуживание, обновление и восстановление, Операторский вход: local-test и prod, Официальные руководства, Проверка самостоятельной поставки (+4 more)

### Community 124 - "with"
Cohesion: 0.06
Nodes (35): SUBJECT_IMAGE, SUBJECT_SOURCE, description, required, type, image, source, jobs (+27 more)

### Community 125 - "x-ui-status-environment"
Cohesion: 0.10
Nodes (19): name, name, name, services, volumes, platform-ui-data, platform-ui-status-data, x-build (+11 more)

### Community 126 - "minio/USER_MANUAL.md"
Cohesion: 0.10
Nodes (16): История minio, MinIO: карта каталога, MinIO, Запуск, Навигация, Основные возможности, minio: спецификация, Лёгкая проба издателя (+8 more)

### Community 127 - "public-egress-gateway-telemetry-sender"
Cohesion: 0.10
Nodes (20): public-egress-gateway, public-egress-gateway-telemetry-data-init, condition, condition, cap_drop, command, depends_on, extra_hosts (+12 more)

### Community 128 - "environment"
Cohesion: 0.10
Nodes (21): AELEV_ENVIRONMENT, AELEV_TRANSLATOR_DATABASE_CA_FILE, AELEV_TRANSLATOR_DATABASE_CLIENT_CERT_FILE, AELEV_TRANSLATOR_DATABASE_CLIENT_KEY_FILE, AELEV_TRANSLATOR_DATABASE_HOST, AELEV_TRANSLATOR_DATABASE_NAME, AELEV_TRANSLATOR_DATABASE_PASSWORD_FILE, AELEV_TRANSLATOR_DATABASE_PORT (+13 more)

### Community 129 - "translation-provider"
Cohesion: 0.07
Nodes (26): create_host_path, networks, provider-routed, host_ip, protocol, published, target, services (+18 more)

### Community 130 - "platform-ui/api.py"
Cohesion: 0.13
Nodes (10): Component, ComponentStatus, publish(), ExternalLinks, Health, main(), origin(), Section (+2 more)

### Community 131 - "prepared_owner"
Cohesion: 0.24
Nodes (7): prepared_owner(), PreparedOwner, test_bad_prepared_kafka_or_nonlocal_profile_refuses_before_local_secret_creation(), test_default_plaintext_remains_local_and_needs_no_kafka_pem(), test_prepared_ssl_kafka_survives_full_local_preparation_and_repeat(), test_private_input_accepts_owner_or_exact_read_group_only(), write_environment()

### Community 132 - "http"
Cohesion: 0.11
Nodes (18): fail_if_not_ssl, follow_redirects, method, preferred_ip_protocol, http, prober, timeout, tls_config (+10 more)

### Community 134 - "x-status-runtime"
Cohesion: 0.11
Nodes (18): name, name, name, name, networks, loki-ui, services, volumes (+10 more)

### Community 135 - "x-status-runtime"
Cohesion: 0.11
Nodes (18): name, networks, prometheus-ui, name, name, name, services, volumes (+10 more)

### Community 136 - "tempo-configuration-init"
Cohesion: 0.11
Nodes (18): name, networks, tempo-ui, services, tempo-configuration-init, cap_add, cap_drop, command (+10 more)

### Community 137 - "compilerOptions"
Cohesion: 0.11
Nodes (18): compilerOptions, allowJs, allowSyntheticDefaultImports, esModuleInterop, forceConsistentCasingInFileNames, isolatedModules, jsx, lib (+10 more)

### Community 138 - "ADR-0057: Только локально исполняемые и дообучаемые модели crawler"
Cohesion: 0.04
Nodes (51): ADR-0057: Только локально исполняемые и дообучаемые модели crawler, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+43 more)

### Community 139 - "arguments"
Cohesion: 0.14
Nodes (14): Binding контроллера, Request целевого узла, Выполнение владельческой процедуры на узле, версия 1, Область интерфейса, Проверка, Устойчивость и результат, docker(), docker() (+6 more)

### Community 140 - "x-etcd-environment"
Cohesion: 0.11
Nodes (19): x-etcd-environment, ETCD_AUTO_COMPACTION_RETENTION, ETCD_CERT_FILE, ETCD_CLIENT_CERT_AUTH, ETCD_DATA_DIR, ETCD_ELECTION_TIMEOUT, ETCD_HEARTBEAT_INTERVAL, ETCD_INITIAL_CLUSTER (+11 more)

### Community 141 - "environment"
Cohesion: 0.21
Nodes (18): AELEV_INFRASTRUCTURE_MINIO_SITE_A_NODE_1_ENDPOINT, AELEV_INFRASTRUCTURE_MINIO_SITE_A_NODE_2_ENDPOINT, AELEV_INFRASTRUCTURE_MINIO_SITE_A_NODE_3_ENDPOINT, AELEV_INFRASTRUCTURE_MINIO_SITE_A_NODE_4_ENDPOINT, AELEV_INFRASTRUCTURE_MINIO_SITE_B_NODE_1_ENDPOINT, AELEV_INFRASTRUCTURE_MINIO_SITE_B_NODE_2_ENDPOINT, AELEV_INFRASTRUCTURE_MINIO_SITE_B_NODE_3_ENDPOINT, AELEV_INFRASTRUCTURE_MINIO_SITE_B_NODE_4_ENDPOINT (+10 more)

### Community 142 - "delivery-status-provision"
Cohesion: 0.11
Nodes (17): cap_drop, command, extra_hosts, image, networks, profiles, read_only, restart (+9 more)

### Community 143 - "ADR-0001: Kafka как единственный межсервисный транспорт"
Cohesion: 0.05
Nodes (35): ADR-0001: Kafka как единственный межсервисный транспорт, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+27 more)

### Community 144 - "grafana-oidc-provision"
Cohesion: 0.11
Nodes (18): AELEV_INFRASTRUCTURE_GRAFANA_OIDC_CLIENT_ID, AELEV_INFRASTRUCTURE_GRAFANA_OIDC_INTERNAL_URL, AELEV_INFRASTRUCTURE_GRAFANA_OIDC_OPERATOR_USER, AELEV_INFRASTRUCTURE_GRAFANA_OIDC_PUBLIC_URL, AELEV_INFRASTRUCTURE_GRAFANA_OIDC_REALM, cap_drop, entrypoint, environment (+10 more)

### Community 145 - "x-database-environment"
Cohesion: 0.11
Nodes (18): x-database-environment, AELEV_ENVIRONMENT, AELEV_TRANSLATOR_DATABASE_CA_FILE, AELEV_TRANSLATOR_DATABASE_CLIENT_CERT_FILE, AELEV_TRANSLATOR_DATABASE_CLIENT_KEY_FILE, AELEV_TRANSLATOR_DATABASE_HOST, AELEV_TRANSLATOR_DATABASE_NAME, AELEV_TRANSLATOR_DATABASE_PASSWORD_FILE (+10 more)

### Community 146 - "translator-api-provision"
Cohesion: 0.11
Nodes (18): AELEV_INFRASTRUCTURE_TRANSLATOR_API_OIDC_BACKCHANNEL_URL, AELEV_INFRASTRUCTURE_TRANSLATOR_API_OIDC_CA_FILE, AELEV_INFRASTRUCTURE_TRANSLATOR_API_OIDC_CLIENT_ID, AELEV_INFRASTRUCTURE_TRANSLATOR_API_OIDC_ISSUER, AELEV_INFRASTRUCTURE_TRANSLATOR_API_OPERATOR_USER, translator-api-provision, cap_drop, entrypoint (+10 more)

### Community 147 - "x-background-role"
Cohesion: 0.18
Nodes (18): interval, retries, start_period, test, timeout, healthcheck, healthcheck, healthcheck (+10 more)

### Community 148 - "loki/USER_MANUAL.md"
Cohesion: 0.10
Nodes (16): История изменений, Loki: карта каталога, Loki, Запуск, Навигация, Основные возможности, loki: спецификация самостоятельной поставки, Локальная живость и восстановление (+8 more)

### Community 149 - "Changelog"
Cohesion: 0.09
Nodes (22): 1.0.0 — 2026-11-08, 1.1.0 — 2026-11-09, 1.1.1 — 2026-11-09, 1.1.2 — 2026-11-11, 1.1.3 — 2026-11-11, 1.1.4 — 2026-11-11 — проверенный черновик, 1.1.5 — 2026-11-11, 1.1.6 — 2026-11-11 (+14 more)

### Community 150 - "Техническая инъекция разделов и состояния"
Cohesion: 0.08
Nodes (23): Браузерная граница и оформление, Инъекция, Общий индикатор получения данных, Ошибки и независимость, Присутствие и штатная отписка, Составные компоненты, Состояние, Ссылки на собственные интерфейсы (+15 more)

### Community 151 - "x-database-environment"
Cohesion: 0.11
Nodes (18): x-database-environment, AELEV_ENVIRONMENT, AELEV_TRANSLATOR_DATABASE_CA_FILE, AELEV_TRANSLATOR_DATABASE_CLIENT_CERT_FILE, AELEV_TRANSLATOR_DATABASE_CLIENT_KEY_FILE, AELEV_TRANSLATOR_DATABASE_HOST, AELEV_TRANSLATOR_DATABASE_NAME, AELEV_TRANSLATOR_DATABASE_PASSWORD_FILE (+10 more)

### Community 152 - "translation-provider"
Cohesion: 0.14
Nodes (17): translation-provider, cap_drop, cpus, group_add, image, mem_limit, networks, read_only (+9 more)

### Community 153 - "kafka"
Cohesion: 0.12
Nodes (16): aliases, image, init, internal, name, networks, ports, restart (+8 more)

### Community 154 - "environment"
Cohesion: 0.12
Nodes (17): KAFKA_ADVERTISED_LISTENERS, KAFKA_AUTO_CREATE_TOPICS_ENABLE, KAFKA_CONTROLLER_LISTENER_NAMES, KAFKA_CONTROLLER_QUORUM_VOTERS, KAFKA_GROUP_INITIAL_REBALANCE_DELAY_MS, KAFKA_HEAP_OPTS, KAFKA_INTER_BROKER_LISTENER_NAME, KAFKA_LISTENER_SECURITY_PROTOCOL_MAP (+9 more)

### Community 155 - "20261009-0096-consumer-agnostic-scalable-translator.md"
Cohesion: 0.07
Nodes (27): ADR-0087: Инфраструктурный translator-service, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+19 more)

### Community 156 - "keycloak/compose.yml"
Cohesion: 0.12
Nodes (16): file, name, file, name, name, secrets, keycloak-admin-password, keycloak-database-password (+8 more)

### Community 157 - "x-ui-status-environment"
Cohesion: 0.12
Nodes (17): x-ui-status-environment, AELEV_INFRASTRUCTURE_MINIO_SITE_A_NODE_1_ENDPOINT, AELEV_INFRASTRUCTURE_MINIO_SITE_A_NODE_2_ENDPOINT, AELEV_INFRASTRUCTURE_MINIO_SITE_A_NODE_3_ENDPOINT, AELEV_INFRASTRUCTURE_MINIO_SITE_A_NODE_4_ENDPOINT, AELEV_INFRASTRUCTURE_MINIO_SITE_B_NODE_1_ENDPOINT, AELEV_INFRASTRUCTURE_MINIO_SITE_B_NODE_2_ENDPOINT, AELEV_INFRASTRUCTURE_MINIO_SITE_B_NODE_3_ENDPOINT (+9 more)

### Community 158 - "ADR-0141: Операторская разметка обучает модели только своего сервиса"
Cohesion: 0.07
Nodes (25): ADR-0084: Эксперимент обеих моделей на всей операторской разметке, Контекст, Критерии проверки, Миграция и откат, Решение, Связанные документы, ADR-0085: Явное операторское включение экспериментального выпуска, Контекст (+17 more)

### Community 159 - "test_presentation_client.py"
Cohesion: 0.12
Nodes (19): Outbox, provision(), cfg(), provision_files(), test_aggregate_requires_positive_evidence(), test_durable_exact_retry_and_monotonic_sequence(), test_exact_withdrawal_retry_is_not_replaced_by_new_presence(), test_failed_publication_keeps_exact_bytes() (+11 more)

### Community 160 - "test_runtime_diagnostic.py"
Cohesion: 0.17
Nodes (12): execute_group_start(), bounded_read(), command_failure_summaries(), failure_summary(), runtime_progress(), test_group_failure_preserves_context_before_cleanup(), test_known_minio_guards_survive_only_as_categories(), test_progress_uses_public_catalog_and_means_started() (+4 more)

### Community 161 - "aelev-platform-ui-client"
Cohesion: 0.13
Nodes (15): aelev-blackbox-exporter-presentation, aelev-delivery-presentation, aelev-grafana-presentation, aelev-kafka-operations, aelev-keycloak-status, aelev-loki-presentation, aelev-minio-operations, aelev-otel-collector-presentation (+7 more)

### Community 162 - "postgresql-1"
Cohesion: 0.13
Nodes (17): io.aelev.postgresql.cluster, io.aelev.postgresql.node, cpu_shares, image, labels, mem_limit, networks, ports (+9 more)

### Community 163 - "environment"
Cohesion: 0.08
Nodes (24): AELEV_ENVIRONMENT, AELEV_TRANSLATOR_DATABASE_CA_FILE, AELEV_TRANSLATOR_DATABASE_CLIENT_CERT_FILE, AELEV_TRANSLATOR_DATABASE_CLIENT_KEY_FILE, AELEV_TRANSLATOR_DATABASE_HOST, AELEV_TRANSLATOR_DATABASE_NAME, AELEV_TRANSLATOR_DATABASE_PASSWORD_FILE, AELEV_TRANSLATOR_DATABASE_PORT (+16 more)

### Community 164 - "ADR-0094: Файлы оркестрации непосредственно в корне инфраструктуры"
Cohesion: 0.22
Nodes (9): ADR-0094: Файлы оркестрации непосредственно в корне инфраструктуры, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+1 more)

### Community 165 - "ADR-0003: Разделение ограниченных контекстов"
Cohesion: 0.10
Nodes (18): ADR-0003: Разделение ограниченных контекстов, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+10 more)

### Community 166 - "delivery/test/test_renewal.py"
Cohesion: 0.07
Nodes (45): binary(), metadata(), packet(), probe(), receive(), server(), serve(), test_absent_controller_or_malformed_metadata_does_not_look_healthy() (+37 more)

### Community 167 - "kafka-status-publisher"
Cohesion: 0.12
Nodes (16): cap_drop, command, entrypoint, extra_hosts, group_add, image, mem_limit, networks (+8 more)

### Community 168 - "single-node-lifecycle.test.sh"
Cohesion: 0.16
Nodes (15): AELEV_INFRASTRUCTURE_KAFKA_ADVERTISED_LISTENERS, AELEV_INFRASTRUCTURE_KAFKA_BIND, AELEV_INFRASTRUCTURE_KAFKA_COMPOSE_PROJECT, AELEV_INFRASTRUCTURE_KAFKA_DATA_VOLUME, AELEV_INFRASTRUCTURE_KAFKA_HEAP_OPTS, AELEV_INFRASTRUCTURE_KAFKA_MESSAGE_MAX_BYTES, AELEV_INFRASTRUCTURE_KAFKA_NETWORK, AELEV_INFRASTRUCTURE_KAFKA_PORT (+7 more)

### Community 169 - "keycloak-status-provision"
Cohesion: 0.12
Nodes (16): keycloak, condition, cap_drop, command, depends_on, image, networks, profiles (+8 more)

### Community 170 - "ADR-0097: Явная Kafka-зависимость поставки translator-service"
Cohesion: 0.22
Nodes (9): ADR-0097: Явная Kafka-зависимость поставки translator-service, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+1 more)

### Community 171 - "minio-status-publisher"
Cohesion: 0.12
Nodes (16): cap_drop, command, entrypoint, extra_hosts, group_add, image, mem_limit, networks (+8 more)

### Community 172 - "platform-ui-status-publisher"
Cohesion: 0.12
Nodes (16): cap_drop, command, entrypoint, extra_hosts, group_add, image, mem_limit, networks (+8 more)

### Community 173 - "postgresql-fencer"
Cohesion: 0.12
Nodes (17): context, dockerfile, build, cap_drop, command, cpu_shares, entrypoint, group_add (+9 more)

### Community 174 - "AELEV_INFRASTRUCTURE_POSTGRESQL_FENCING_TIMEOUT_SECONDS"
Cohesion: 0.26
Nodes (15): AELEV_INFRASTRUCTURE_POSTGRESQL_FENCING_TIMEOUT_SECONDS, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_1_FENCING_URL, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_2_FENCING_URL, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_3_FENCING_URL, environment, environment, environment, environment (+7 more)

### Community 175 - "Независимое размещение Docker fencer: кандидат"
Cohesion: 0.33
Nodes (6): Контракт и владение, Контроллер, Независимое размещение Docker fencer: кандидат, Образы, Проверки и ограничения, Узловая операция

### Community 176 - "postgresql-status-publisher"
Cohesion: 0.12
Nodes (16): cap_drop, command, entrypoint, extra_hosts, group_add, image, mem_limit, networks (+8 more)

### Community 177 - "test_fencing_node.py"
Cohesion: 0.17
Nodes (16): node(), call(), run(), test_changed_native_lease_blocks_stop(), test_concurrent_operation_does_not_compete(), contender(), test_daemon_change_blocks_before_stop(), test_dcs_uncertainty_preserves_budget() (+8 more)

### Community 178 - "public-egress-gateway/provision.py"
Cohesion: 0.27
Nodes (10): apply(), apply_locked(), audit(), main(), mutation_lock(), _record_digest(), revoke(), revoke_locked() (+2 more)

### Community 179 - "translator-service-status-publisher"
Cohesion: 0.12
Nodes (16): translator-service-status-publisher, cap_drop, command, entrypoint, extra_hosts, group_add, image, mem_limit (+8 more)

### Community 180 - "ADR-0178: Тяжеловесная модельная коллегия Deep Screening и Connector Builder"
Cohesion: 0.10
Nodes (18): ADR-0178: Тяжеловесная модельная коллегия Deep Screening и Connector Builder, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+10 more)

### Community 181 - "test_fencing_ssh.py"
Cohesion: 0.18
Nodes (12): remote(), test_exchange_deadline_kills_stalled_child(), test_exchange_roundtrip(), test_fixed_ssh_command_and_strict_trust(), test_native_claim_verified_before_and_after_remote_operation(), test_private_key_required(), test_rejects_destination_injection(), test_rejects_failed_foreign_or_stale_receipt() (+4 more)

### Community 182 - "blackbox-exporter-operator"
Cohesion: 0.13
Nodes (15): cap_drop, command, entrypoint, extra_hosts, group_add, image, mem_limit, networks (+7 more)

### Community 183 - "blackbox-exporter-status-publisher"
Cohesion: 0.13
Nodes (15): cap_drop, command, extra_hosts, group_add, image, mem_limit, networks, profiles (+7 more)

### Community 184 - "delivery-status-publisher"
Cohesion: 0.13
Nodes (15): cap_drop, command, extra_hosts, group_add, image, mem_limit, networks, profiles (+7 more)

### Community 185 - "ADR-0077: Бинарные решения TF-IDF с независимыми порогами допуска"
Cohesion: 0.11
Nodes (16): ADR-0068: Ограниченный TF-IDF-предфильтр перед MiniLM, Контекст, Проверки и откат, Решение, ADR-0075: Сравнение дообученной MiniLM с действующим выпуском и многоязычный TF-IDF, Проверки и миграция, Решение, ADR-0077: Бинарные решения TF-IDF с независимыми порогами допуска (+8 more)

### Community 186 - "grafana-status-publisher"
Cohesion: 0.13
Nodes (15): cap_drop, command, extra_hosts, group_add, image, mem_limit, networks, profiles (+7 more)

### Community 187 - "loki-status-publisher"
Cohesion: 0.13
Nodes (15): cap_drop, command, extra_hosts, group_add, image, mem_limit, networks, profiles (+7 more)

### Community 188 - "otel-collector-status-publisher"
Cohesion: 0.13
Nodes (15): cap_drop, command, extra_hosts, group_add, image, mem_limit, networks, profiles (+7 more)

### Community 189 - "logs"
Cohesion: 0.13
Nodes (15): exporters, processors, receivers, exporters, processors, receivers, logs, metrics (+7 more)

### Community 190 - "prometheus-operator"
Cohesion: 0.13
Nodes (15): cap_drop, command, entrypoint, extra_hosts, group_add, image, mem_limit, networks (+7 more)

### Community 191 - "prometheus-status-publisher"
Cohesion: 0.13
Nodes (15): cap_drop, command, extra_hosts, group_add, image, mem_limit, networks, profiles (+7 more)

### Community 192 - "tempo"
Cohesion: 0.13
Nodes (15): GOMEMLIMIT, tempo, cap_drop, command, environment, group_add, image, mem_limit (+7 more)

### Community 193 - "tempo-status-publisher"
Cohesion: 0.13
Nodes (15): tempo-status-publisher, cap_drop, command, extra_hosts, group_add, image, mem_limit, networks (+7 more)

### Community 194 - "platform-ui-api"
Cohesion: 0.13
Nodes (15): io.aelev.recovery.registration, cap_drop, extra_hosts, group_add, image, labels, mem_limit, networks (+7 more)

### Community 195 - "publisher_authority.py"
Cohesion: 0.25
Nodes (9): atomic(), fingerprint(), load(), main(), prepare(), stage(), fixture_authority(), test_rotation_is_explicit_and_keeps_overlap() (+1 more)

### Community 196 - "ADR-0108: Локальный HTTP для операторских интерфейсов с собственной авторизацией"
Cohesion: 0.22
Nodes (9): ADR-0108: Локальный HTTP для операторских интерфейсов с собственной авторизацией, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+1 more)

### Community 197 - "ADR-0109: Операторский перевод через штатную Kafka-очередь"
Cohesion: 0.22
Nodes (9): ADR-0109: Операторский перевод через штатную Kafka-очередь, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+1 more)

### Community 198 - "ADR-0069: Пересмотр и отзыв положительных и отрицательных решений crawler"
Cohesion: 0.04
Nodes (45): ADR-0048: Авторитетное происхождение доменных адресов Discovery, Контекст, Критерии проверки, Последствия, Решение, Связанные документы, ADR-0069: Пересмотр и отзыв положительных и отрицательных решений crawler, Контекст (+37 more)

### Community 199 - "ADR-0175: Оператор направляет модель, а Connector Builder выбирает шаблон"
Cohesion: 0.10
Nodes (18): ADR-0175: Оператор направляет модель, а Connector Builder выбирает шаблон, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+10 more)

### Community 200 - "ADR-0114: Независимая инфраструктурная поставка контролируемого публичного доступа"
Cohesion: 0.07
Nodes (25): ADR-0089: Владение локальными сетями в Compose, Контекст, Критерии проверки, Миграция и откат, Последствия, Решение, Связанные документы, ADR-0114: Независимая инфраструктурная поставка контролируемого публичного доступа (+17 more)

### Community 201 - "translator-worker"
Cohesion: 0.12
Nodes (16): translation-provider, translator-worker, condition, cap_drop, command, cpus, depends_on, group_add (+8 more)

### Community 202 - "translator-migrator"
Cohesion: 0.13
Nodes (15): translator-database, translator-migrator, condition, required, command, cpus, depends_on, group_add (+7 more)

### Community 203 - "x-kafka-environment"
Cohesion: 0.12
Nodes (15): x-kafka-environment, AELEV_ENVIRONMENT, AELEV_KAFKA_BOOTSTRAP_SERVERS, AELEV_KAFKA_CA_FILE, AELEV_KAFKA_CLIENT_CERT_FILE, AELEV_KAFKA_CLIENT_KEY_FILE, AELEV_KAFKA_SECURITY_PROTOCOL, AELEV_TRANSLATOR_KAFKA_SECRET_ROOT (+7 more)

### Community 204 - "test_lifecycle.py"
Cohesion: 0.22
Nodes (3): baseline(), LifecycleSafetyTest, model()

### Community 205 - "translator-service/test/test_status_publisher.py"
Cohesion: 0.29
Nodes (5): cfg(), test_address_and_revision_can_change_without_source_edits(), test_description_is_own_technical_composition(), test_failures_never_become_false_online(), test_invalid_description_revision_fails_closed()

### Community 206 - "environment"
Cohesion: 0.24
Nodes (14): AELEV_INFRASTRUCTURE_KEYCLOAK_ADMIN_ENDPOINT, AELEV_INFRASTRUCTURE_KEYCLOAK_ADMIN_PASSWORD_FILE, AELEV_INFRASTRUCTURE_KEYCLOAK_ADMIN_USER, AELEV_INFRASTRUCTURE_KEYCLOAK_PUBLIC_URL, AELEV_INFRASTRUCTURE_KEYCLOAK_UI_AUDIENCE, AELEV_INFRASTRUCTURE_KEYCLOAK_UI_CLIENT_ID, AELEV_INFRASTRUCTURE_KEYCLOAK_UI_HEALTH_URL, AELEV_INFRASTRUCTURE_KEYCLOAK_UI_INTERVAL_SECONDS (+6 more)

### Community 207 - "test_gateway.py"
Cohesion: 0.15
Nodes (17): AddressPolicy, GatewayApplication, GatewayConfig, IdentityState, PerHostRateLimiter, test_request_cannot_inject_identity_or_boolean_limits(), _config(), _fetch_document() (+9 more)

### Community 208 - "interval"
Cohesion: 0.49
Nodes (14): interval, retries, start_period, test, timeout, healthcheck, healthcheck, healthcheck (+6 more)

### Community 209 - "delivery"
Cohesion: 0.14
Nodes (14): cap_drop, command, extra_hosts, group_add, image, mem_limit, networks, ports (+6 more)

### Community 210 - "kafka/status_publisher.py"
Cohesion: 0.36
Nodes (4): api_versions(), description(), probe(), receive()

### Community 211 - "environment"
Cohesion: 0.36
Nodes (14): AELEV_INFRASTRUCTURE_GRAFANA_PORT, AELEV_INFRASTRUCTURE_GRAFANA_PUBLIC_HOST, AELEV_INFRASTRUCTURE_GRAFANA_UI_AUDIENCE, AELEV_INFRASTRUCTURE_GRAFANA_UI_CLIENT_ID, AELEV_INFRASTRUCTURE_GRAFANA_UI_HEALTH_URL, AELEV_INFRASTRUCTURE_GRAFANA_UI_IDENTITY_URL, AELEV_INFRASTRUCTURE_GRAFANA_UI_INTERVAL_SECONDS, AELEV_INFRASTRUCTURE_GRAFANA_UI_MODULE_ID (+6 more)

### Community 212 - "x-postgresql"
Cohesion: 0.14
Nodes (19): context, dockerfile, target, build, build, build, build, build (+11 more)

### Community 213 - "Руководство: метрики и панели нового владельца"
Cohesion: 0.12
Nodes (16): 10. Изолированная сквозная проверка, 11. Диагностика, 1. Что куда передаётся, 2. Что нужно получить до подключения, 3. Файлы и метрика владельца, 4. Сертификаты и секреты, 6. Отдельная учётная запись для публикации, 7. Создание и публикация панели (+8 more)

### Community 214 - "otel-collector.yml"
Cohesion: 0.14
Nodes (13): timeout, extensions, file_storage, health_check, create_directory, directory, endpoint, check_interval (+5 more)

### Community 215 - "otlp/tempo"
Cohesion: 0.18
Nodes (14): exporters, otlp/tempo, otlphttp/loki, prometheus, endpoint, retry_on_failure, sending_queue, endpoint (+6 more)

### Community 216 - "platform-ui"
Cohesion: 0.14
Nodes (14): platform-ui-api, condition, cap_drop, depends_on, group_add, image, mem_limit, networks (+6 more)

### Community 217 - "require"
Cohesion: 0.17
Nodes (10): document(), invalid(), pairs(), execute(), install(), locked(), main(), RenewalError (+2 more)

### Community 218 - "copy"
Cohesion: 0.31
Nodes (3): pair(), test_exact_additive_migration(), test_migration_rejects_unexpected_changes()

### Community 219 - "bind"
Cohesion: 0.45
Nodes (14): create_host_path, volumes, volumes, volumes, volumes, volumes, volumes, volumes (+6 more)

### Community 220 - "translator-worker"
Cohesion: 0.15
Nodes (13): translator-worker, cap_drop, command, cpus, group_add, image, mem_limit, networks (+5 more)

### Community 221 - "test_ha_observation.py"
Cohesion: 0.45
Nodes (7): proc(), test_ambiguous_missing_or_init_listener_is_never_signalled(), test_held_fault_is_bounded_and_never_resumes_the_target(), test_held_fault_reports_resumed_target_instead_of_claiming_ha_failure(), test_listener_owner_wins_over_a_decoy_process_name(), test_suspend_requires_the_selected_listener_to_be_kernel_stopped(), test_unconfirmed_stop_does_not_count_as_injected_fault()

### Community 222 - "keycloak/recovery.py"
Cohesion: 0.15
Nodes (24): migrate(), plan(), sync_directory(), values(), backup(), compose(), configuration(), digest() (+16 more)

### Community 223 - "provider_identity.py"
Cohesion: 0.06
Nodes (18): apply(), main(), Identity, choose(), IdentityError, leaf_certificate(), Material, object_value() (+10 more)

### Community 224 - "cluster-lifecycle.py"
Cohesion: 0.10
Nodes (17): classify_command_failure(), command(), compose(), execute(), failure_signals(), fencing_audit(), inventory(), main() (+9 more)

### Community 225 - "ADR-0137: Имя второй стадии Discovery — advance-screening"
Cohesion: 0.22
Nodes (9): ADR-0137: Имя второй стадии Discovery — advance-screening, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+1 more)

### Community 226 - "clean_room_gate.py"
Cohesion: 0.12
Nodes (18): test_current_presentation_is_the_sdk_projection(), test_operator_identity_is_platform_wide(), test_previous_stylesheet_is_immutable(), test_required_settings(), command(), docker_inventory(), ensure_external_output(), exact_image() (+10 more)

### Community 227 - "minio/test/test_configuration.py"
Cohesion: 0.21
Nodes (4): _clean_environment(), _declared_variables(), MinioConfigurationTest, _resolved_compose()

### Community 228 - "kafka-status-provision"
Cohesion: 0.15
Nodes (13): cap_drop, command, entrypoint, extra_hosts, image, networks, profiles, read_only (+5 more)

### Community 229 - "environment"
Cohesion: 0.15
Nodes (13): AELEV_KEYCLOAK_ADMIN_PASSWORD_FILE, AELEV_KEYCLOAK_DATABASE_PASSWORD_FILE, KC_BOOTSTRAP_ADMIN_USERNAME, KC_DB, KC_DB_URL, KC_DB_USERNAME, KC_HEALTH_ENABLED, KC_HOSTNAME (+5 more)

### Community 230 - "minio-status-provision"
Cohesion: 0.15
Nodes (13): cap_drop, command, entrypoint, extra_hosts, image, networks, profiles, read_only (+5 more)

### Community 231 - "blackbox-exporter-operator-provision"
Cohesion: 0.15
Nodes (13): cap_drop, command, entrypoint, extra_hosts, image, networks, profiles, read_only (+5 more)

### Community 232 - "moduleRuntime.tsx"
Cohesion: 0.24
Nodes (11): authorizationCallback(), SILENT_SSO_TIMEOUT_MS, trySilentSso(), allowedHosts, bootstrapModule(), connectLayout(), embedded, parameters (+3 more)

### Community 233 - "delivery-configuration-init"
Cohesion: 0.15
Nodes (13): cap_add, cap_drop, command, entrypoint, image, network_mode, profiles, read_only (+5 more)

### Community 234 - "ADR-0171: Восстановление после паузы хоста и передача Compose-инкарнации"
Cohesion: 0.22
Nodes (9): ADR-0171: Восстановление после паузы хоста и передача Compose-инкарнации, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+1 more)

### Community 235 - "providers"
Cohesion: 0.15
Nodes (12): apiVersion, foldersFromFilesStructure, path, providers, allowUiUpdates, disableDeletion, folder, name (+4 more)

### Community 236 - "loki-configuration-init"
Cohesion: 0.15
Nodes (13): cap_add, cap_drop, command, entrypoint, image, network_mode, profiles, read_only (+5 more)

### Community 237 - "otel-collector"
Cohesion: 0.15
Nodes (13): cap_drop, command, extra_hosts, group_add, image, mem_limit, networks, ports (+5 more)

### Community 238 - "otel-collector-configuration-init"
Cohesion: 0.15
Nodes (13): cap_add, cap_drop, command, entrypoint, image, network_mode, profiles, read_only (+5 more)

### Community 239 - "prometheus"
Cohesion: 0.15
Nodes (13): cap_drop, command, extra_hosts, group_add, image, mem_limit, networks, ports (+5 more)

### Community 240 - "prometheus-configuration-init"
Cohesion: 0.15
Nodes (13): cap_add, cap_drop, command, entrypoint, image, network_mode, profiles, read_only (+5 more)

### Community 241 - "public-egress-gateway/test/lifecycle.py"
Cohesion: 0.11
Nodes (23): command(), main(), module(), port(), readiness_diagnostic(), run(), compose(), healthy() (+15 more)

### Community 242 - "postgresql/test/test_runtime.py"
Cohesion: 0.27
Nodes (7): test_capacity_cannot_starve_cluster_operations(), test_capacity_has_one_canonical_source(), test_native_patroni_hook_matches_the_selected_mechanism(), test_required_value_has_no_default(), test_secret_errors_do_not_expose_values(), test_unowned_data_is_never_adopted(), test_wrong_cluster_volume_is_never_adopted()

### Community 243 - "prometheus-operator-provision"
Cohesion: 0.15
Nodes (13): cap_drop, command, entrypoint, extra_hosts, image, networks, profiles, read_only (+5 more)

### Community 244 - "test_recovery_exit_evidence.py"
Cohesion: 0.25
Nodes (11): event(), delayed_crash(), proof(), test_control_after_proof_still_prevents_dispatch(), test_delayed_event_cannot_hide_operator_control(), test_delayed_event_proves_same_crash_without_time_tolerance(), test_event_arrival_wait_retains_complete_unproven_window(), test_identical_persisted_and_tail_event_counts_once() (+3 more)

### Community 245 - "args"
Cohesion: 0.33
Nodes (13): NGINX_IMAGE, NODE_IMAGE, PYTHON_IMAGE, args, context, dockerfile, target, build (+5 more)

### Community 246 - "platform-ui-status-provision"
Cohesion: 0.15
Nodes (13): cap_drop, command, entrypoint, extra_hosts, image, networks, profiles, read_only (+5 more)

### Community 247 - "SSHDocker"
Cohesion: 0.17
Nodes (4): exchange(), private_file(), SSHDocker, SSHReturns

### Community 248 - "interval"
Cohesion: 0.47
Nodes (13): healthcheck, healthcheck, healthcheck, interval, retries, start_period, test, timeout (+5 more)

### Community 249 - "postgresql-status-provision"
Cohesion: 0.15
Nodes (13): cap_drop, command, entrypoint, extra_hosts, image, networks, profiles, read_only (+5 more)

### Community 250 - "grafana/status_publisher.py"
Cohesion: 0.53
Nodes (3): description(), probe(), server_state()

### Community 251 - "run"
Cohesion: 0.31
Nodes (10): steps, steps, steps, id, if, name, run, uses (+2 more)

### Community 252 - "public-egress-gateway"
Cohesion: 0.15
Nodes (13): cap_drop, group_add, image, mem_limit, networks, pids_limit, ports, read_only (+5 more)

### Community 253 - "public-egress-gateway-status-publisher"
Cohesion: 0.15
Nodes (13): cap_drop, extra_hosts, group_add, image, mem_limit, networks, profiles, read_only (+5 more)

### Community 256 - "preflight"
Cohesion: 0.28
Nodes (13): preflight(), baseline(), execute_empty(), model(), test_preflight_accepts_cached_digest_not_listed_as_tag(), inspect(), test_preflight_accepts_prepared_clean_stand(), test_preflight_does_not_require_inactive_profile_image() (+5 more)

### Community 257 - "prometheus/test/test_status_publisher.py"
Cohesion: 0.24
Nodes (4): cfg(), test_only_owned_components(), test_own_https_readiness(), test_transport_failure_is_not_offline()

### Community 258 - "otel-collector/test/test_status_publisher.py"
Cohesion: 0.24
Nodes (4): cfg(), test_only_owned_components(), test_own_https_readiness(), test_transport_failure_is_not_offline()

### Community 259 - "blackbox-exporter/test/test_status_publisher.py"
Cohesion: 0.24
Nodes (4): cfg(), test_only_owned_components(), test_own_https_readiness(), test_transport_failure_is_not_offline()

### Community 260 - "loki/test/test_status_publisher.py"
Cohesion: 0.24
Nodes (4): cfg(), test_only_owned_components(), test_own_https_readiness(), test_transport_failure_is_not_offline()

### Community 261 - "Исправление прерванного fencing и попытка возврата реплик — 19 октября 2026 года"
Cohesion: 0.25
Nodes (8): Граница результата, Заключительная проверка, Исправление прерванного fencing и попытка возврата реплик — 19 октября 2026 года, Отдельно согласованное восстановление копии, Отказ первой попытки, Подтверждённая причина, Проверки и установка, Сохранённые копии

### Community 262 - "tempo/test/test_status_publisher.py"
Cohesion: 0.24
Nodes (4): cfg(), test_only_owned_components(), test_own_https_readiness(), test_transport_failure_is_not_offline()

### Community 263 - "ADR-0154: Самостоятельная поставка SPIRE и обновление удостоверений"
Cohesion: 0.22
Nodes (9): ADR-0154: Самостоятельная поставка SPIRE и обновление удостоверений, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+1 more)

### Community 264 - "health_heartbeat.py"
Cohesion: 0.17
Nodes (8): serve(), Server, enabled(), progress(), publish(), run(), withdraw(), _write()

### Community 265 - "delivery/test/test_status_publisher.py"
Cohesion: 0.24
Nodes (4): cfg(), test_only_owned_components(), test_own_https_readiness(), test_transport_failure_is_not_offline()

### Community 266 - "keycloak"
Cohesion: 0.20
Nodes (12): subnet, config, aliases, ipam, name, internal, ipam, name (+4 more)

### Community 267 - "keycloak-database"
Cohesion: 0.17
Nodes (12): POSTGRES_DB, POSTGRES_INITDB_ARGS, POSTGRES_PASSWORD_FILE, POSTGRES_USER, environment, image, mem_limit, networks (+4 more)

### Community 268 - "keycloak-status-publisher"
Cohesion: 0.17
Nodes (12): cap_drop, extra_hosts, group_add, image, mem_limit, networks, read_only, restart (+4 more)

### Community 269 - "MINIO_BROWSER"
Cohesion: 0.48
Nodes (12): MINIO_BROWSER, MINIO_ROOT_PASSWORD_FILE, MINIO_ROOT_USER_FILE, MINIO_STORAGE_CLASS_STANDARD, environment, environment, environment, environment (+4 more)

### Community 270 - "bind"
Cohesion: 0.53
Nodes (12): volumes, volumes, volumes, volumes, volumes, volumes, volumes, bind (+4 more)

### Community 271 - "args"
Cohesion: 0.39
Nodes (12): BASE_IMAGE, PYTHON_IMAGE, build, build, build, build, build, args (+4 more)

### Community 272 - "blackbox-exporter-status-provision"
Cohesion: 0.17
Nodes (12): cap_drop, command, extra_hosts, image, networks, profiles, read_only, restart (+4 more)

### Community 273 - "x-operator-environment"
Cohesion: 0.17
Nodes (12): x-operator-environment, AELEV_INFRASTRUCTURE_BLACKBOX_EXPORTER_OPERATOR_BACKCHANNEL, AELEV_INFRASTRUCTURE_BLACKBOX_EXPORTER_OPERATOR_BIND, AELEV_INFRASTRUCTURE_BLACKBOX_EXPORTER_OPERATOR_CLIENT_ID, AELEV_INFRASTRUCTURE_BLACKBOX_EXPORTER_OPERATOR_IDENTITY_URL, AELEV_INFRASTRUCTURE_BLACKBOX_EXPORTER_OPERATOR_MODE, AELEV_INFRASTRUCTURE_BLACKBOX_EXPORTER_OPERATOR_PORT, AELEV_INFRASTRUCTURE_BLACKBOX_EXPORTER_OPERATOR_PUBLIC_URL (+4 more)

### Community 274 - "root_routes.py"
Cohesion: 0.46
Nodes (5): ensure_stopped(), main(), prepare(), replace(), restore()

### Community 275 - "environment"
Cohesion: 0.41
Nodes (12): environment, environment, AELEV_INFRASTRUCTURE_DELIVERY_UI_AUDIENCE, AELEV_INFRASTRUCTURE_DELIVERY_UI_CLIENT_ID, AELEV_INFRASTRUCTURE_DELIVERY_UI_HEALTH_URL, AELEV_INFRASTRUCTURE_DELIVERY_UI_IDENTITY_URL, AELEV_INFRASTRUCTURE_DELIVERY_UI_INTERVAL_SECONDS, AELEV_INFRASTRUCTURE_DELIVERY_UI_MODULE_ID (+4 more)

### Community 276 - "grafana"
Cohesion: 0.17
Nodes (12): cap_drop, extra_hosts, group_add, image, mem_limit, networks, ports, read_only (+4 more)

### Community 277 - "grafana-status-provision"
Cohesion: 0.17
Nodes (12): cap_drop, command, extra_hosts, image, networks, profiles, read_only, restart (+4 more)

### Community 278 - "x-status-environment"
Cohesion: 0.17
Nodes (12): x-status-environment, AELEV_INFRASTRUCTURE_GRAFANA_PORT, AELEV_INFRASTRUCTURE_GRAFANA_PUBLIC_HOST, AELEV_INFRASTRUCTURE_GRAFANA_UI_AUDIENCE, AELEV_INFRASTRUCTURE_GRAFANA_UI_CLIENT_ID, AELEV_INFRASTRUCTURE_GRAFANA_UI_HEALTH_URL, AELEV_INFRASTRUCTURE_GRAFANA_UI_IDENTITY_URL, AELEV_INFRASTRUCTURE_GRAFANA_UI_INTERVAL_SECONDS (+4 more)

### Community 279 - "environment"
Cohesion: 0.41
Nodes (12): AELEV_INFRASTRUCTURE_LOKI_UI_AUDIENCE, AELEV_INFRASTRUCTURE_LOKI_UI_CLIENT_ID, AELEV_INFRASTRUCTURE_LOKI_UI_HEALTH_URL, AELEV_INFRASTRUCTURE_LOKI_UI_IDENTITY_URL, AELEV_INFRASTRUCTURE_LOKI_UI_INTERVAL_SECONDS, AELEV_INFRASTRUCTURE_LOKI_UI_MODULE_ID, AELEV_INFRASTRUCTURE_LOKI_UI_REALM, AELEV_INFRASTRUCTURE_LOKI_UI_TIMEOUT_SECONDS (+4 more)

### Community 280 - "loki"
Cohesion: 0.17
Nodes (12): cap_drop, command, group_add, image, mem_limit, networks, ports, read_only (+4 more)

### Community 281 - "loki-status-provision"
Cohesion: 0.17
Nodes (12): cap_drop, command, extra_hosts, image, networks, profiles, read_only, restart (+4 more)

### Community 282 - "run"
Cohesion: 0.28
Nodes (10): command(), inventory(), run(), audit(), checksum(), compose(), execute(), healthy_writer() (+2 more)

### Community 283 - "test_supervision.py"
Cohesion: 0.22
Nodes (7): failure_reason(), stop_prometheus(), test_already_exited_child_is_not_signalled(), test_even_forced_shutdown_has_a_deadline(), test_failure_category_never_contains_exception_text(), test_graceful_shutdown_never_kills(), test_pressure_shutdown_escalates_when_sigterm_times_out()

### Community 284 - "Tempo — руководство пользователя"
Cohesion: 0.15
Nodes (13): Tempo — руководство пользователя, Локальная проба живости, Лёгкая проба издателя, Назначение, Обновление журнала издателя, Обслуживание, обновление и восстановление, Официальные руководства, Память и аварийное восстановление (+5 more)

### Community 285 - ".resolve"
Cohesion: 0.13
Nodes (6): _dns_failure_code(), GatewayStreamAborted, GatewayUpstreamError, _is_public_unicast(), upstream_failure_code(), test_upstream_failure_metric_code_never_uses_platform_error_text()

### Community 286 - "environment"
Cohesion: 0.41
Nodes (12): AELEV_INFRASTRUCTURE_OTEL_COLLECTOR_UI_AUDIENCE, AELEV_INFRASTRUCTURE_OTEL_COLLECTOR_UI_CLIENT_ID, AELEV_INFRASTRUCTURE_OTEL_COLLECTOR_UI_HEALTH_URL, AELEV_INFRASTRUCTURE_OTEL_COLLECTOR_UI_IDENTITY_URL, AELEV_INFRASTRUCTURE_OTEL_COLLECTOR_UI_INTERVAL_SECONDS, AELEV_INFRASTRUCTURE_OTEL_COLLECTOR_UI_MODULE_ID, AELEV_INFRASTRUCTURE_OTEL_COLLECTOR_UI_REALM, AELEV_INFRASTRUCTURE_OTEL_COLLECTOR_UI_TIMEOUT_SECONDS (+4 more)

### Community 287 - "otel-collector-status-provision"
Cohesion: 0.17
Nodes (12): cap_drop, command, extra_hosts, image, networks, profiles, read_only, restart (+4 more)

### Community 288 - "Prometheus — руководство пользователя"
Cohesion: 0.17
Nodes (12): Prometheus — руководство пользователя, Локальная проба живости, Лёгкая проба издателя, Обновление журнала издателя, Обслуживание, обновление и восстановление, Операторский вход: local-test и prod, Официальные руководства, Проверка самостоятельной поставки (+4 more)

### Community 289 - "prometheus-status-provision"
Cohesion: 0.17
Nodes (12): cap_drop, command, extra_hosts, image, networks, profiles, read_only, restart (+4 more)

### Community 290 - "x-operator-environment"
Cohesion: 0.17
Nodes (12): x-operator-environment, AELEV_INFRASTRUCTURE_PROMETHEUS_OPERATOR_BACKCHANNEL, AELEV_INFRASTRUCTURE_PROMETHEUS_OPERATOR_BIND, AELEV_INFRASTRUCTURE_PROMETHEUS_OPERATOR_CLIENT_ID, AELEV_INFRASTRUCTURE_PROMETHEUS_OPERATOR_IDENTITY_URL, AELEV_INFRASTRUCTURE_PROMETHEUS_OPERATOR_MODE, AELEV_INFRASTRUCTURE_PROMETHEUS_OPERATOR_PORT, AELEV_INFRASTRUCTURE_PROMETHEUS_OPERATOR_PUBLIC_URL (+4 more)

### Community 291 - "setting"
Cohesion: 0.06
Nodes (26): Устойчивость и управление, desired_cluster_config(), includes(), safety_config(), setting(), tls_context(), health(), mode() (+18 more)

### Community 292 - "environment"
Cohesion: 0.41
Nodes (12): AELEV_INFRASTRUCTURE_TEMPO_UI_AUDIENCE, AELEV_INFRASTRUCTURE_TEMPO_UI_CLIENT_ID, AELEV_INFRASTRUCTURE_TEMPO_UI_HEALTH_URL, AELEV_INFRASTRUCTURE_TEMPO_UI_IDENTITY_URL, AELEV_INFRASTRUCTURE_TEMPO_UI_INTERVAL_SECONDS, AELEV_INFRASTRUCTURE_TEMPO_UI_MODULE_ID, AELEV_INFRASTRUCTURE_TEMPO_UI_REALM, AELEV_INFRASTRUCTURE_TEMPO_UI_TIMEOUT_SECONDS (+4 more)

### Community 293 - "tempo-status-provision"
Cohesion: 0.17
Nodes (12): tempo-status-provision, cap_drop, command, extra_hosts, image, networks, profiles, read_only (+4 more)

### Community 294 - "platform-ui-configuration-init"
Cohesion: 0.17
Nodes (12): cap_drop, command, extra_hosts, group_add, image, networks, profiles, read_only (+4 more)

### Community 295 - "environment"
Cohesion: 0.17
Nodes (12): AELEV_INFRASTRUCTURE_POSTGRESQL_ADMIN_USER, AELEV_INFRASTRUCTURE_POSTGRESQL_CLUSTER, AELEV_INFRASTRUCTURE_POSTGRESQL_FENCING_DOCKER_LOCAL_NODES, AELEV_INFRASTRUCTURE_POSTGRESQL_FENCING_MODE, AELEV_INFRASTRUCTURE_POSTGRESQL_FENCING_PORT, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_1_ETCD_CLIENT_PORT, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_1_ETCD_HOST, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_2_ETCD_CLIENT_PORT (+4 more)

### Community 296 - "translator-service: результаты проверки"
Cohesion: 0.25
Nodes (8): translator-service: результаты проверки, Дополнительные проверки, Не проверено этим прогоном, Ограничение качества модели, Повторный запуск и сохранность, Предыдущие неуспешные попытки, Реальные компоненты, Что проверено

### Community 297 - "environment"
Cohesion: 0.30
Nodes (12): AELEV_INFRASTRUCTURE_PUBLIC_EGRESS_GATEWAY_DOCS_PUBLIC_URL, AELEV_INFRASTRUCTURE_PUBLIC_EGRESS_GATEWAY_SERVER_NAME, AELEV_INFRASTRUCTURE_PUBLIC_EGRESS_GATEWAY_UI_AUDIENCE, AELEV_INFRASTRUCTURE_PUBLIC_EGRESS_GATEWAY_UI_CLIENT_ID, AELEV_INFRASTRUCTURE_PUBLIC_EGRESS_GATEWAY_UI_IDENTITY_URL, AELEV_INFRASTRUCTURE_PUBLIC_EGRESS_GATEWAY_UI_INTERVAL_SECONDS, AELEV_INFRASTRUCTURE_PUBLIC_EGRESS_GATEWAY_UI_MODULE_ID, AELEV_INFRASTRUCTURE_PUBLIC_EGRESS_GATEWAY_UI_REALM (+4 more)

### Community 298 - "public-egress-gateway-status-provision"
Cohesion: 0.17
Nodes (12): cap_drop, command, extra_hosts, image, networks, profiles, read_only, restart (+4 more)

### Community 299 - "public-egress-gateway-telemetry-data-init"
Cohesion: 0.17
Nodes (12): cap_add, cap_drop, command, entrypoint, image, network_mode, profiles, restart (+4 more)

### Community 300 - "Подключение к Public Egress Gateway"
Cohesion: 0.17
Nodes (12): 1. Что предоставить провайдеру, 2. Декларация прав у владельца, 3. Одобрение, применение и отзыв, 4. Проверить защищённый вызов, 5. Подключение контейнера и удалённого узла, 6. Ошибки и наблюдение, Автоматическое локальное продление, Локальная проба издателя (+4 more)

### Community 301 - "test_health.py"
Cohesion: 0.14
Nodes (8): executor(), test_absolute_budget_covers_tls_setup(), test_executor_probe_budget_covers_initialization(), test_executor_probe_rejects_invalid_response(), test_executor_probe_rejects_redirect_and_failure(), test_false_and_zero_do_not_satisfy_true_safety_fields(), test_malformed_or_incomplete_safety_configuration_fails(), test_non_success_never_follows_redirect_or_peers()

### Community 302 - "onboarding.py"
Cohesion: 0.22
Nodes (13): center_files(), command(), eventually(), inventory(), main(), cli(), compose(), container() (+5 more)

### Community 303 - "compose.compute.yml"
Cohesion: 0.15
Nodes (12): services, volumes, translation-provider-socket, x-provider-image, image, x-telemetry-identity, read_only, source (+4 more)

### Community 304 - "image"
Cohesion: 0.33
Nodes (7): Доставка и отказ, Доставка конечных удостоверений операторскими задачами, Обычный получатель владельческого PEM, Привязка, Существующий таймер, image(), execute()

### Community 305 - "bind"
Cohesion: 0.53
Nodes (12): volumes, volumes, volumes, volumes, volumes, volumes, volumes, bind (+4 more)

### Community 306 - "grafana/test/test_status_publisher.py"
Cohesion: 0.24
Nodes (4): cfg(), test_only_owned_components(), test_own_https_readiness(), test_transport_failure_is_not_offline()

### Community 307 - "prepare-local.py"
Cohesion: 0.33
Nodes (8): main(), owned_path(), PreparationError, prepared_kafka_identity(), reject_password(), private_file(), private_mode_allowed(), read_env()

### Community 308 - "minio/status_publisher.py"
Cohesion: 0.48
Nodes (4): description(), endpoint(), node_state(), probe()

### Community 309 - "Handler"
Cohesion: 0.17
Nodes (4): Handler, renewal_material(), renewal_ready(), validate_renewal()

### Community 311 - "test_infrastructure/test_recovery.py"
Cohesion: 0.22
Nodes (22): restarts(), test_clock_gap_reconfirms_failure_without_resetting_attempts(), test_enrollment_keeps_preexisting_native_history(), test_external_policy_change_cuts_unbounded_native_loop(), test_guard_change_blocks_actions(), test_held_replacement_preserves_cause_budget_and_native_no(), test_held_replacement_rejects_missing_hold_before_writing(), test_native_and_health_restarts_do_not_have_independent_limits() (+14 more)

### Community 312 - "verify"
Cohesion: 0.25
Nodes (10): fingerprint(), verify(), snapshot(), test_checker_detects_packet_corruption(), test_checker_preserves_central_archive_and_pending_packets(), test_checker_preserves_records_retry_state_and_source(), test_checker_rejects_symlink_database(), test_checker_restores_only_derived_legacy_projection_on_copy() (+2 more)

### Community 313 - "translator-topic-provisioner"
Cohesion: 0.18
Nodes (11): translator-topic-provisioner, command, cpus, group_add, image, mem_limit, networks, read_only (+3 more)

### Community 314 - "test_cluster_lifecycle_diagnostics.py"
Cohesion: 0.21
Nodes (8): test_bootstrap_creates_both_fencing_peers_before_starting_initial_member(), test_command_failure_never_exposes_raw_output(), test_failure_output_is_reduced_to_fixed_code(), test_fault_target_requires_one_primary_and_all_three_members(), test_fencing_diagnostic_retains_timeline_without_private_fields(), test_new_writer_is_not_accepted_while_excluded_old_writer_is_still_primary(), test_quorum_never_waits_away_disabled_sync_commit(), test_quorum_waits_for_actual_streaming_peer()

### Community 315 - "ui-image-security"
Cohesion: 0.24
Nodes (10): ui-image-security, suite, strategy, fail-fast, matrix, needs, runs-on, strategy (+2 more)

### Community 316 - "rules"
Cohesion: 0.20
Nodes (9): pattern, pattern-either, rules, id, languages, message, pattern, patterns (+1 more)

### Community 317 - "keycloak"
Cohesion: 0.18
Nodes (11): keycloak-database, command, condition, depends_on, group_add, image, mem_limit, ports (+3 more)

### Community 318 - "x-status-environment"
Cohesion: 0.18
Nodes (11): x-status-environment, AELEV_INFRASTRUCTURE_KEYCLOAK_ADMIN_ENDPOINT, AELEV_INFRASTRUCTURE_KEYCLOAK_PUBLIC_URL, AELEV_INFRASTRUCTURE_KEYCLOAK_UI_AUDIENCE, AELEV_INFRASTRUCTURE_KEYCLOAK_UI_CLIENT_ID, AELEV_INFRASTRUCTURE_KEYCLOAK_UI_HEALTH_URL, AELEV_INFRASTRUCTURE_KEYCLOAK_UI_INTERVAL_SECONDS, AELEV_INFRASTRUCTURE_KEYCLOAK_UI_MODULE_ID (+3 more)

### Community 319 - "volumes"
Cohesion: 0.47
Nodes (11): create_host_path, volumes, volumes, volumes, volumes, volumes, bind, read_only (+3 more)

### Community 320 - "args"
Cohesion: 0.40
Nodes (11): BASE_IMAGE, PYTHON_IMAGE, args, context, dockerfile, target, build, build (+3 more)

### Community 321 - "args"
Cohesion: 0.40
Nodes (11): BASE_IMAGE, PYTHON_IMAGE, args, context, dockerfile, target, build, build (+3 more)

### Community 322 - "cert_file"
Cohesion: 0.44
Nodes (11): tls, tls, tls, tls, tls, tls, ca_file, cert_file (+3 more)

### Community 323 - "args"
Cohesion: 0.45
Nodes (11): PYTHON_IMAGE, args, context, dockerfile, target, build, build, build (+3 more)

### Community 324 - "volumes"
Cohesion: 0.47
Nodes (11): create_host_path, volumes, volumes, volumes, volumes, volumes, bind, read_only (+3 more)

### Community 325 - "rules"
Cohesion: 0.18
Nodes (10): summary, groups, name, rules, severity, alert, annotations, expr (+2 more)

### Community 326 - "args"
Cohesion: 0.40
Nodes (11): BASE_IMAGE, PYTHON_IMAGE, args, context, dockerfile, target, build, build (+3 more)

### Community 327 - "grafana/test/test_configuration.py"
Cohesion: 0.23
Nodes (8): model(), test_complete_owner_model(), test_grafana_human_login_is_strict_owner_oidc(), test_init_is_explicit_and_has_no_network_or_secrets(), test_missing_setting_is_not_replaced(), test_own_build_context_and_immutable_artifact(), test_remote_peer_targets_are_explicit_when_configured(), test_templates_and_mounts_stay_in_owner()

### Community 328 - "volumes"
Cohesion: 0.47
Nodes (11): create_host_path, volumes, volumes, volumes, volumes, volumes, bind, read_only (+3 more)

### Community 329 - "x-fencing-environment"
Cohesion: 0.22
Nodes (8): name, volumes, postgresql-fencing-data, x-fencing-environment, AELEV_INFRASTRUCTURE_POSTGRESQL_FENCING_TIMEOUT_SECONDS, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_1_FENCING_URL, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_2_FENCING_URL, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_3_FENCING_URL

### Community 330 - "AELEV_INFRASTRUCTURE_POSTGRESQL_FENCING_TIMEOUT_SECONDS"
Cohesion: 0.25
Nodes (16): AELEV_INFRASTRUCTURE_POSTGRESQL_FENCING_TIMEOUT_SECONDS, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_1_FENCING_URL, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_2_FENCING_URL, AELEV_INFRASTRUCTURE_POSTGRESQL_NODE_3_FENCING_URL, environment, environment, environment, environment (+8 more)

### Community 331 - "x-etcd"
Cohesion: 0.18
Nodes (10): name, x-etcd, cpu_shares, entrypoint, image, mem_limit, networks, read_only (+2 more)

### Community 332 - "test_supervisor_rechecks_failure_after_diagnostics_and_durable_history"
Cohesion: 0.29
Nodes (3): test_supervisor_rechecks_failure_after_diagnostics_and_durable_history(), failure(), history()

### Community 333 - "postgresql-2"
Cohesion: 0.18
Nodes (11): cpu_shares, image, mem_limit, networks, ports, read_only, restart, security_opt (+3 more)

### Community 334 - "Platform UI — эксплуатация поставщика"
Cohesion: 0.15
Nodes (13): Platform UI — эксплуатация поставщика, Все настройки, Обновление и восстановление, Опции Compose и Dockerfile, Подготовка и запуск, Проверки, Самостоятельная поставка, Секреты издателя состояния (+5 more)

### Community 335 - "postgresql-3"
Cohesion: 0.18
Nodes (11): cpu_shares, image, mem_limit, networks, ports, read_only, restart, security_opt (+3 more)

### Community 336 - "delivery/test/test_configuration.py"
Cohesion: 0.23
Nodes (8): model(), test_complete_owner_model(), test_init_is_explicit_and_has_no_network_or_secrets(), test_missing_setting_is_not_replaced(), test_own_build_context_and_immutable_artifact(), test_receiver_uses_minimal_probe_and_explicit_restart_budget(), test_remote_peer_targets_are_explicit_when_configured(), test_templates_and_mounts_stay_in_owner()

### Community 338 - "volumes"
Cohesion: 0.40
Nodes (11): create_host_path, volumes, volumes, volumes, volumes, bind, read_only, source (+3 more)

### Community 339 - "networks"
Cohesion: 0.18
Nodes (11): networks, public-egress-gateway-access, public-egress-gateway-public, public-egress-gateway-status-egress, public-egress-gateway-telemetry, internal, name, name (+3 more)

### Community 340 - "x-status-environment"
Cohesion: 0.18
Nodes (11): x-status-environment, AELEV_INFRASTRUCTURE_PUBLIC_EGRESS_GATEWAY_DOCS_PUBLIC_URL, AELEV_INFRASTRUCTURE_PUBLIC_EGRESS_GATEWAY_SERVER_NAME, AELEV_INFRASTRUCTURE_PUBLIC_EGRESS_GATEWAY_UI_AUDIENCE, AELEV_INFRASTRUCTURE_PUBLIC_EGRESS_GATEWAY_UI_CLIENT_ID, AELEV_INFRASTRUCTURE_PUBLIC_EGRESS_GATEWAY_UI_IDENTITY_URL, AELEV_INFRASTRUCTURE_PUBLIC_EGRESS_GATEWAY_UI_INTERVAL_SECONDS, AELEV_INFRASTRUCTURE_PUBLIC_EGRESS_GATEWAY_UI_MODULE_ID (+3 more)

### Community 341 - "keycloak/test/test_publisher_health.py"
Cohesion: 0.22
Nodes (4): load_probe(), test_keycloak_keeps_original_journal_and_threshold(), test_keycloak_local_failure_has_only_safe_output(), test_keycloak_rejects_missing_or_foreign_prefix()

### Community 342 - "rules"
Cohesion: 0.18
Nodes (10): summary, groups, name, rules, severity, alert, annotations, expr (+2 more)

### Community 343 - "rules"
Cohesion: 0.18
Nodes (10): summary, groups, name, rules, severity, alert, annotations, expr (+2 more)

### Community 344 - "Loki — руководство пользователя"
Cohesion: 0.17
Nodes (12): Loki — руководство пользователя, Локальная проба живости, Лёгкая проба издателя, Назначение, Обновление журнала издателя, Обслуживание, обновление и восстановление, Официальные руководства, Проверка самостоятельной поставки (+4 more)

### Community 345 - "test_prepare_tls.py"
Cohesion: 0.31
Nodes (3): test_invalid_peer_address_does_not_create_partial_pki(), test_invalid_peer_source_addresses_are_rejected(), test_new_local_identities_have_strictly_verifiable_chains()

### Community 346 - "ADR-0017: Нулевое доверие и эксплуатационная безопасность"
Cohesion: 0.12
Nodes (16): ADR-0017: Нулевое доверие и эксплуатационная безопасность, Артефакты и вычислительные модули, Аудит и телеметрия, Идентичность workload и Kafka, Инцидент и восстановление, Контекст, Критерии выбора, Критерии проверки (+8 more)

### Community 347 - "pytest"
Cohesion: 0.05
Nodes (46): test_custom_theme_is_not_overwritten(), test_rejected_configuration_does_not_report_success(), test_theme_activation_updates_only_its_own_setting(), test_bundle_rejects_path_traversal(), test_bundle_validation_checks_every_digest(), test_private_restore_never_overwrites_existing_file(), test_source_map_uses_only_declared_owner_files(), MemoryClient (+38 more)

### Community 348 - "environment"
Cohesion: 0.36
Nodes (10): AELEV_INFRASTRUCTURE_KAFKA_UI_AUDIENCE, AELEV_INFRASTRUCTURE_KAFKA_UI_CLIENT_ID, AELEV_INFRASTRUCTURE_KAFKA_UI_IDENTITY_URL, AELEV_INFRASTRUCTURE_KAFKA_UI_INTERVAL_SECONDS, AELEV_INFRASTRUCTURE_KAFKA_UI_MODULE_ID, AELEV_INFRASTRUCTURE_KAFKA_UI_REALM, AELEV_INFRASTRUCTURE_KAFKA_UI_TIMEOUT_SECONDS, AELEV_INFRASTRUCTURE_KAFKA_UI_URL (+2 more)

### Community 349 - "blackbox-exporter/status_publisher.py"
Cohesion: 0.23
Nodes (8): description(), operator_state(), probe(), server_state(), description(), operator_state(), probe(), server_state()

### Community 350 - "00-INFRA-20261106-0004-self-contained-service-delivery — Самодостаточная поставка и композиция сервисов"
Cohesion: 0.33
Nodes (6): 00-INFRA-20261106-0004-self-contained-service-delivery — Самодостаточная поставка и композиция сервисов, Ключевые решения, Контекст, Официальные основания, Последствия, Проверка и откат

### Community 351 - "jobs"
Cohesion: 0.25
Nodes (8): runs-on, jobs, boundary, recovery-coverage, sast, runs-on, runs-on, steps

### Community 352 - "test_recovery_history.py"
Cohesion: 0.35
Nodes (6): blocked(), receipt(), test_import_preserves_history_without_start(), test_invalid_import_never_changes_state(), test_release_refuses_any_other_scope(), test_release_then_enable_preserves_194_and_later_hold()

### Community 353 - "with"
Cohesion: 0.18
Nodes (11): with, cache, cache-dependency-path, if-no-files-found, name, node-version, password, path (+3 more)

### Community 354 - "args"
Cohesion: 0.47
Nodes (10): PYTHON_IMAGE, args, context, dockerfile, target, build, build, build (+2 more)

### Community 355 - "x-status-environment"
Cohesion: 0.20
Nodes (10): x-status-environment, AELEV_INFRASTRUCTURE_DELIVERY_UI_AUDIENCE, AELEV_INFRASTRUCTURE_DELIVERY_UI_CLIENT_ID, AELEV_INFRASTRUCTURE_DELIVERY_UI_HEALTH_URL, AELEV_INFRASTRUCTURE_DELIVERY_UI_IDENTITY_URL, AELEV_INFRASTRUCTURE_DELIVERY_UI_INTERVAL_SECONDS, AELEV_INFRASTRUCTURE_DELIVERY_UI_MODULE_ID, AELEV_INFRASTRUCTURE_DELIVERY_UI_REALM (+2 more)

### Community 356 - "ADR-0116: Отдельный владелец версий и локализаций политики"
Cohesion: 0.12
Nodes (15): ADR-0118: Английская каноническая политика и повторяемые локализации, Контекст, Критерии проверки, Последствия, Решение, Связанные документы, ADR-0116: Отдельный владелец версий и локализаций политики, Контекст (+7 more)

### Community 357 - "args"
Cohesion: 0.47
Nodes (10): PYTHON_IMAGE, args, context, dockerfile, target, build, build, build (+2 more)

### Community 358 - "volumes"
Cohesion: 0.47
Nodes (10): create_host_path, volumes, volumes, volumes, volumes, bind, read_only, source (+2 more)

### Community 359 - "Grafana — эксплуатация поставщика"
Cohesion: 0.20
Nodes (10): Grafana — эксплуатация поставщика, Назначение, Нативный процесс: отдельный запуск, Обслуживание, обновление и восстановление, Проверки, Секреты издателя состояния, Секреты: получение и подготовка, Структура поставки (+2 more)

### Community 360 - "x-status-environment"
Cohesion: 0.20
Nodes (10): x-status-environment, AELEV_INFRASTRUCTURE_LOKI_UI_AUDIENCE, AELEV_INFRASTRUCTURE_LOKI_UI_CLIENT_ID, AELEV_INFRASTRUCTURE_LOKI_UI_HEALTH_URL, AELEV_INFRASTRUCTURE_LOKI_UI_IDENTITY_URL, AELEV_INFRASTRUCTURE_LOKI_UI_INTERVAL_SECONDS, AELEV_INFRASTRUCTURE_LOKI_UI_MODULE_ID, AELEV_INFRASTRUCTURE_LOKI_UI_REALM (+2 more)

### Community 361 - "x-status-environment"
Cohesion: 0.20
Nodes (10): x-status-environment, AELEV_INFRASTRUCTURE_TEMPO_UI_AUDIENCE, AELEV_INFRASTRUCTURE_TEMPO_UI_CLIENT_ID, AELEV_INFRASTRUCTURE_TEMPO_UI_HEALTH_URL, AELEV_INFRASTRUCTURE_TEMPO_UI_IDENTITY_URL, AELEV_INFRASTRUCTURE_TEMPO_UI_INTERVAL_SECONDS, AELEV_INFRASTRUCTURE_TEMPO_UI_MODULE_ID, AELEV_INFRASTRUCTURE_TEMPO_UI_REALM (+2 more)

### Community 362 - "platform-ui-backend"
Cohesion: 0.22
Nodes (10): subnet, config, networks, platform-ui-backend, platform-ui-egress, internal, ipam, name (+2 more)

### Community 363 - "environment"
Cohesion: 0.36
Nodes (10): AELEV_INFRASTRUCTURE_PLATFORM_UI_UI_AUDIENCE, AELEV_INFRASTRUCTURE_PLATFORM_UI_UI_CLIENT_ID, AELEV_INFRASTRUCTURE_PLATFORM_UI_UI_IDENTITY_URL, AELEV_INFRASTRUCTURE_PLATFORM_UI_UI_INTERVAL_SECONDS, AELEV_INFRASTRUCTURE_PLATFORM_UI_UI_MODULE_ID, AELEV_INFRASTRUCTURE_PLATFORM_UI_UI_REALM, AELEV_INFRASTRUCTURE_PLATFORM_UI_UI_TIMEOUT_SECONDS, AELEV_INFRASTRUCTURE_PLATFORM_UI_UI_URL (+2 more)

### Community 364 - "00-INFRA-20261106-0007-workload-and-operator-identity — Удостоверения workloads и операторов"
Cohesion: 0.33
Nodes (6): 00-INFRA-20261106-0007-workload-and-operator-identity — Удостоверения workloads и операторов, Ключевые решения, Контекст, Официальные основания, Последствия, Проверка и откат

### Community 365 - "etcd-3"
Cohesion: 0.20
Nodes (10): cpu_shares, entrypoint, image, mem_limit, networks, ports, read_only, restart (+2 more)

### Community 366 - "services"
Cohesion: 0.20
Nodes (9): devices, devices, devices, services, postgresql-1, postgresql-2, postgresql-3, x-watchdog (+1 more)

### Community 367 - "00-INFRA-20261106-0011-controlled-public-egress — Контролируемый публичный исходящий доступ"
Cohesion: 0.33
Nodes (6): 00-INFRA-20261106-0011-controlled-public-egress — Контролируемый публичный исходящий доступ, Ключевые решения, Контекст, Официальные основания, Последствия, Проверка и откат

### Community 368 - "00-INFRA-20261106-0013-owner-certificate-lifecycle — Владельческий жизненный цикл сертификатов"
Cohesion: 0.33
Nodes (6): 00-INFRA-20261106-0013-owner-certificate-lifecycle — Владельческий жизненный цикл сертификатов, Ключевые решения, Контекст, Официальные основания, Последствия, Проверка и откат

### Community 369 - "translator-priority-consumer"
Cohesion: 0.20
Nodes (10): translator-priority-consumer, command, cpus, group_add, image, mem_limit, read_only, restart (+2 more)

### Community 370 - "00-INFRA-20261106-0015-clean-room-full-local-reproduction — Clean-room воспроизведение полного локального профиля"
Cohesion: 0.33
Nodes (6): 00-INFRA-20261106-0015-clean-room-full-local-reproduction — Clean-room воспроизведение полного локального профиля, Ключевые решения, Контекст, Официальные основания, Последствия, Проверка и откат

### Community 371 - "audit.yml"
Cohesion: 0.29
Nodes (6): name, permissions, contents, True, pull_request, push

### Community 372 - "blackbox-exporter/test/test_configuration.py"
Cohesion: 0.22
Nodes (8): model(), test_all_settings_are_owned_and_no_compose_defaults(), test_complete_owner_model(), test_init_is_explicit_and_has_no_network_or_secrets(), test_missing_setting_is_not_replaced(), test_own_build_context_and_immutable_artifact(), test_remote_peer_targets_are_explicit_when_configured(), test_templates_and_mounts_stay_in_owner()

### Community 373 - "Создание и подключение UI нового сервиса"
Cohesion: 0.13
Nodes (15): Выдать издателю права и подготовить HTTPS, Лёгкая проба издателя, Обновление журнала издателя, Опубликовать название и разделы, Опубликовать ссылку «Открыть», Отправить метаданные из Python, Официальные руководства, Передавать состояние с устойчивой последовательностью (+7 more)

### Community 374 - "x-ui-status-environment"
Cohesion: 0.22
Nodes (9): x-ui-status-environment, AELEV_INFRASTRUCTURE_KAFKA_UI_AUDIENCE, AELEV_INFRASTRUCTURE_KAFKA_UI_CLIENT_ID, AELEV_INFRASTRUCTURE_KAFKA_UI_IDENTITY_URL, AELEV_INFRASTRUCTURE_KAFKA_UI_INTERVAL_SECONDS, AELEV_INFRASTRUCTURE_KAFKA_UI_MODULE_ID, AELEV_INFRASTRUCTURE_KAFKA_UI_REALM, AELEV_INFRASTRUCTURE_KAFKA_UI_TIMEOUT_SECONDS (+1 more)

### Community 375 - "build"
Cohesion: 0.33
Nodes (9): PYTHON_IMAGE, args, context, dockerfile, target, build, build, build (+1 more)

### Community 376 - "volumes"
Cohesion: 0.42
Nodes (9): create_host_path, volumes, volumes, volumes, bind, read_only, source, target (+1 more)

### Community 377 - "multi-site-lifecycle.test.sh script"
Cohesion: 0.42
Nodes (9): assert_stopped(), fail(), fail_ended_upload(), run_client(), multi-site-lifecycle.test.sh script, wait_for_all_health(), wait_for_bucket_access(), wait_for_health() (+1 more)

### Community 378 - "ADR-0010: Жизненный цикл сенсорного коннектора"
Cohesion: 0.13
Nodes (15): ADR-0010: Жизненный цикл сенсорного коннектора, Артефакт и сертификация, Владение и состояния, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Откат, разрывы и исправления (+7 more)

### Community 379 - "volumes"
Cohesion: 0.44
Nodes (9): create_host_path, volumes, volumes, volumes, bind, read_only, source, target (+1 more)

### Community 380 - "platform-ui/test/test_status_publisher.py"
Cohesion: 0.26
Nodes (5): cfg(), test_api_probe_uses_readiness_endpoint(), test_only_own_composition(), test_own_api_health(), test_shell_health_uses_canonical_response()

### Community 381 - "volumes"
Cohesion: 0.44
Nodes (9): create_host_path, volumes, volumes, volumes, bind, read_only, source, target (+1 more)

### Community 382 - "volumes"
Cohesion: 0.44
Nodes (9): create_host_path, volumes, volumes, volumes, bind, read_only, source, target (+1 more)

### Community 383 - "run"
Cohesion: 0.13
Nodes (23): История PostgreSQL, Один выбор для самостоятельного и общего запуска, run(), cert(), compose(), docker(), export(), healthy() (+15 more)

### Community 384 - "volumes"
Cohesion: 0.44
Nodes (9): create_host_path, volumes, volumes, volumes, bind, read_only, source, target (+1 more)

### Community 385 - "main"
Cohesion: 0.33
Nodes (7): main(), await_owner(), command(), compose(), inventory(), modules(), own()

### Community 386 - "00-INFRA-20261124-0019-owner-managed-workload-pki-without-spire — Владельческая mTLS без SPIRE"
Cohesion: 0.33
Nodes (6): 00-INFRA-20261124-0019-owner-managed-workload-pki-without-spire — Владельческая mTLS без SPIRE, Ключевые решения, Контекст, Официальные основания, Последствия, Проверка и откат

### Community 387 - "keycloak/test/test_configuration.py"
Cohesion: 0.22
Nodes (4): _clean_environment(), _declared_variables(), KeycloakConfigurationTest, _resolved_compose()

### Community 388 - "ha_observation.py"
Cohesion: 0.26
Nodes (5): hold_listener(), listener_owner(), main(), observe_roles(), suspend_listener()

### Community 389 - "documentation_boundary_errors"
Cohesion: 0.23
Nodes (3): documentation_boundary_errors(), main(), DocumentationBoundaryTest

### Community 390 - "Publisher"
Cohesion: 0.20
Nodes (3): NoRedirect, Publisher, request()

### Community 391 - "prometheus/test/test_configuration.py"
Cohesion: 0.24
Nodes (7): model(), test_complete_owner_model(), test_init_is_explicit_and_has_no_network_or_secrets(), test_missing_setting_is_not_replaced(), test_own_build_context_and_immutable_artifact(), test_remote_peer_targets_are_explicit_when_configured(), test_templates_and_mounts_stay_in_owner()

### Community 392 - "build"
Cohesion: 0.43
Nodes (8): PYTHON_IMAGE, args, context, dockerfile, target, build, build, build

### Community 393 - "volumes"
Cohesion: 0.39
Nodes (8): create_host_path, volumes, volumes, bind, read_only, source, target, type

### Community 394 - "healthcheck"
Cohesion: 0.54
Nodes (8): interval, retries, start_period, test, timeout, healthcheck, healthcheck, healthcheck

### Community 395 - "ADR-0073: Инфраструктурная оболочка и подключаемые интерфейсы сервисов"
Cohesion: 0.14
Nodes (14): ADR-0073: Инфраструктурная оболочка и подключаемые интерфейсы сервисов, Авторизация и общий протокол, Владение и поставка, Жизненный цикл раздела, Контекст, Критерии выбора, Критерии проверки, Миграция и откат (+6 more)

### Community 396 - "healthcheck"
Cohesion: 0.54
Nodes (8): healthcheck, healthcheck, healthcheck, interval, retries, start_period, test, timeout

### Community 397 - "KafkaConfigurationTest"
Cohesion: 0.19
Nodes (3): _clean_environment(), _declared_variables(), KafkaConfigurationTest

### Community 398 - "x-status-runtime"
Cohesion: 0.25
Nodes (8): x-status-runtime, cap_drop, extra_hosts, image, networks, read_only, security_opt, tmpfs

### Community 399 - "tomllib"
Cohesion: 0.10
Nodes (9): model(), test_all_settings_are_owned_and_no_compose_defaults(), test_complete_owner_model(), test_init_is_explicit_and_has_no_network_or_secrets(), test_memory_headroom_and_single_recovery_controller(), test_missing_setting_is_not_replaced(), test_own_build_context_and_immutable_artifact(), test_remote_peer_targets_are_explicit_when_configured() (+1 more)

### Community 400 - "x-status-runtime"
Cohesion: 0.25
Nodes (8): x-status-runtime, cap_drop, extra_hosts, image, networks, read_only, security_opt, tmpfs

### Community 401 - "x-status-runtime"
Cohesion: 0.25
Nodes (8): x-status-runtime, cap_drop, extra_hosts, image, networks, read_only, security_opt, tmpfs

### Community 402 - "x-status-runtime"
Cohesion: 0.25
Nodes (8): x-status-runtime, cap_drop, extra_hosts, image, networks, read_only, security_opt, tmpfs

### Community 403 - "periodic"
Cohesion: 0.25
Nodes (8): encoding, readers, exporter, interval, periodic, telemetry, logs, metrics

### Community 404 - "healthcheck"
Cohesion: 0.50
Nodes (8): interval, retries, start_period, test, timeout, healthcheck, healthcheck, healthcheck

### Community 405 - "x-status-runtime"
Cohesion: 0.25
Nodes (8): x-status-runtime, cap_drop, extra_hosts, image, networks, read_only, security_opt, tmpfs

### Community 406 - "healthcheck"
Cohesion: 0.46
Nodes (8): interval, retries, start_period, test, timeout, healthcheck, healthcheck, healthcheck

### Community 407 - "inventory"
Cohesion: 0.40
Nodes (5): outputs, runs-on, inventory, python, ui

### Community 408 - "ADR-0037: Открытое исследование публичного Web и ограниченный исходящий доступ"
Cohesion: 0.14
Nodes (14): ADR-0037: Открытое исследование публичного Web и ограниченный исходящий доступ, Kubernetes и исходящий доступ, Внимание оператора, Глобальный фронтир, Два разных права, Контекст, Критерии выбора, Критерии проверки (+6 more)

### Community 409 - "postgresql-fencer"
Cohesion: 0.40
Nodes (5): postgresql-fencer, depends_on, depends_on, depends_on, condition

### Community 410 - "tls"
Cohesion: 0.17
Nodes (11): observe_many(), tls(), component_state(), description(), probe(), description(), fencer_state(), node_state() (+3 more)

### Community 411 - "test_jwt.py"
Cohesion: 0.31
Nodes (8): OIDC, claims(), identity(), test_expired_trust_fails_closed(), test_signed_access_token(), test_wrong_claims(), test_wrong_signature(), token()

### Community 412 - "healthcheck"
Cohesion: 0.50
Nodes (8): interval, retries, start_period, test, timeout, healthcheck, healthcheck, healthcheck

### Community 413 - "otel-collector/test/test_configuration.py"
Cohesion: 0.24
Nodes (7): model(), test_complete_owner_model(), test_init_is_explicit_and_has_no_network_or_secrets(), test_missing_setting_is_not_replaced(), test_own_build_context_and_immutable_artifact(), test_remote_peer_targets_are_explicit_when_configured(), test_templates_and_mounts_stay_in_owner()

### Community 414 - "fencing-return-worker.py"
Cohesion: 0.25
Nodes (4): child(), docker(), main(), record()

### Community 415 - "MonkeyPatch"
Cohesion: 0.18
Nodes (7): test_intent_survives_unknown_runtime_outcome(), test_replacement_recovers_lost_native_policy_ack(), execute(), test_status_does_not_wait_for_a_runtime_operation(), test_stopped_adoption_cli_uses_the_same_held_registration(), test_stopped_adoption_rechecks_exact_id_before_commit(), test_stopped_adoption_rejects_unconfirmed_predecessor_without_writes()

### Community 416 - "PlacementTest"
Cohesion: 0.07
Nodes (29): ADR-0049: Сервисные границы Discovery Registry Engine, `connector-builder`, `connector-review-certification`, `web-discovery-crawler`, `zone-ingestion`, Контекст, Контракты и изоляция данных, Критерии проверки решения (+21 more)

### Community 418 - "test_recovery_diagnostics.py"
Cohesion: 0.18
Nodes (9): fixture(), probes(), test_circuit_preserves_original_evidence(), test_guard_timeout_retains_phase_and_budget(), test_inspection_exception_has_phase_without_text(), test_invalid_probe_does_not_mask_the_original_error(), test_malformed_diagnostic_source_is_harmless(), test_pre_action_evidence_is_durable_before_dispatch() (+1 more)

### Community 419 - "ADR-0113: Неизменяемость плана инфраструктуры и согласование изменений"
Cohesion: 0.15
Nodes (13): ADR-0113: Неизменяемость плана инфраструктуры и согласование изменений, Граница неизменяемого плана, Контекст, Критерии выбора, Критерии проверки, Критическая необходимость, Миграция и откат, Порядок пересмотра (+5 more)

### Community 420 - "GrafanaAdminSecretPermissionError"
Cohesion: 0.22
Nodes (5): 2026-11-07, GrafanaAdminSecretPermissionError, GrafanaOidcCaLoadPermissionError, GrafanaOidcCaReadPermissionError, GrafanaOidcOutputPermissionError

### Community 421 - "ADR-0115: SQLite для собственного встроенного технического хранилища"
Cohesion: 0.15
Nodes (13): ADR-0115: SQLite для собственного встроенного технического хранилища, Изоляция и размещение, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Разрешённая область (+5 more)

### Community 423 - "response"
Cohesion: 0.27
Nodes (8): request(), configured(), response(), test_return_requires_second_fresh_member_after_first_read(), request(), test_stalled_first_endpoint_does_not_delay_or_poison_fresh_claims(), check(), request()

### Community 424 - "healthcheck"
Cohesion: 0.48
Nodes (7): interval, retries, start_period, test, timeout, healthcheck, healthcheck

### Community 425 - "test_presence.py"
Cohesion: 0.06
Nodes (16): upgrade(), upgrade(), health(), database_sslmode(), database_url(), _secret_path(), verify_schema(), main() (+8 more)

### Community 426 - "public-egress-gateway/test/test_renewal.py"
Cohesion: 0.15
Nodes (9): installed(), test_ca_replacement_is_not_automatic(), test_fail_closed_with_diagnostic(), test_hot_reload_real_tls_preserves_listener_and_bad_candidate(), probe(), test_private_approval_and_no_runtime_operator_code(), test_renewal_extends_only_expiry_and_preserves_key(), test_revocation_is_final_even_after_reapply() (+1 more)

### Community 427 - "tls_server_config"
Cohesion: 0.29
Nodes (6): tls_server_config, cert_file, client_auth_type, client_ca_file, key_file, min_version

### Community 428 - "minio/test/test_status_publisher.py"
Cohesion: 0.24
Nodes (4): cfg(), test_eight_owned_nodes_and_publisher(), test_native_write_quorum(), test_partial_outage_not_green()

### Community 429 - "healthcheck"
Cohesion: 0.43
Nodes (7): healthcheck, healthcheck, interval, retries, start_period, test, timeout

### Community 430 - "healthcheck"
Cohesion: 0.43
Nodes (7): healthcheck, healthcheck, interval, retries, start_period, test, timeout

### Community 431 - "tls_server_config"
Cohesion: 0.29
Nodes (6): tls_server_config, cert_file, client_auth_type, client_ca_file, key_file, min_version

### Community 432 - "ADR-0172: Пользовательская область исследования и операторский пакет Deep Screening"
Cohesion: 0.22
Nodes (9): ADR-0172: Пользовательская область исследования и операторский пакет Deep Screening, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+1 more)

### Community 434 - "healthcheck"
Cohesion: 0.48
Nodes (7): interval, retries, start_period, test, timeout, healthcheck, healthcheck

### Community 435 - "healthcheck"
Cohesion: 0.48
Nodes (7): interval, retries, start_period, test, timeout, healthcheck, healthcheck

### Community 436 - "protocols"
Cohesion: 0.29
Nodes (7): endpoint, endpoint, protocols, grpc, http, receivers, otlp

### Community 437 - "tls_server_config"
Cohesion: 0.29
Nodes (6): tls_server_config, cert_file, client_auth_type, client_ca_file, key_file, min_version

### Community 438 - "healthcheck"
Cohesion: 0.48
Nodes (7): interval, retries, start_period, test, timeout, healthcheck, healthcheck

### Community 439 - "volumes"
Cohesion: 0.29
Nodes (7): create_host_path, volumes, bind, read_only, source, target, type

### Community 440 - "OpenTelemetry Collector — руководство пользователя"
Cohesion: 0.17
Nodes (12): OpenTelemetry Collector — руководство пользователя, Локальная проба живости, Лёгкая проба издателя, Назначение, Обновление журнала издателя, Обслуживание, обновление и восстановление, Официальные руководства, Проверка самостоятельной поставки (+4 more)

### Community 441 - "ADR-0040: Независимые снимки доменных зон и реестр порций"
Cohesion: 0.15
Nodes (12): ADR-0040: Независимые снимки доменных зон и реестр порций, Контекст, Критерии проверки, Последствия, Решение, Связанные документы, ADR-0041: Управляемый каталог зон и техническое состояние в PostgreSQL, Контекст (+4 more)

### Community 442 - "ADR-0070: Временные бинарные решения crawler под контролем оператора"
Cohesion: 0.22
Nodes (9): ADR-0070: Временные бинарные решения crawler под контролем оператора, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+1 more)

### Community 443 - "test_renewal_description.py"
Cohesion: 0.26
Nodes (7): snapshot(), test_actual_cli_has_machine_readable_stdout_and_no_writes(), test_description_does_not_wait_for_or_interrupt_a_mutation(), test_description_fails_closed_without_repairing_anything(), test_description_has_no_dependency_on_private_keys_or_status(), test_description_is_closed_public_projection_and_never_mutates(), test_scope_binding_survives_an_approved_same_scope_renewal()

### Community 444 - "networks"
Cohesion: 0.17
Nodes (12): subnet, config, networks, translation-provider-egress, translator-data, translator-telemetry, ipam, name (+4 more)

### Community 445 - "test_lifecycle_model.py"
Cohesion: 0.29
Nodes (5): model(), test_isolated_model_accepts_only_existing_temporary_resources(), test_isolated_model_rejects_missing_bind_source(), test_isolated_model_rejects_shared_resource_name(), test_start_failure_keeps_only_fixed_reason()

### Community 446 - "include"
Cohesion: 0.33
Nodes (5): include, env_file, path, project_directory, name

### Community 447 - "volumes"
Cohesion: 0.33
Nodes (6): external, name, name, volumes, kafka-data, kafka-status-data

### Community 452 - "ADR-0120: CRUD политики с сохранением неизменяемой истории"
Cohesion: 0.22
Nodes (9): ADR-0120: CRUD политики с сохранением неизменяемой истории, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+1 more)

### Community 453 - "lifecycle"
Cohesion: 0.27
Nodes (7): lifecycle(), await_state(), checked(), login(), module(), modules(), visible()

### Community 454 - "00-INFRA-20261105-0001-independent-infrastructure-product — Самостоятельный инфраструктурный продукт"
Cohesion: 0.33
Nodes (6): 00-INFRA-20261105-0001-independent-infrastructure-product — Самостоятельный инфраструктурный продукт, Ключевые решения, Контекст, Официальные основания, Последствия, Проверка и откат

### Community 455 - "ADR-0119: Единая операторская учётная запись и SSO между интерфейсами"
Cohesion: 0.20
Nodes (9): ADR-0119: Единая операторская учётная запись и SSO между интерфейсами, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+1 more)

### Community 456 - "groups"
Cohesion: 0.33
Nodes (5): groups, name, rules, expr, record

### Community 457 - "ADR-0045: Только авторитетные данные IANA и ICANN для каталога и содержимого зон"
Cohesion: 0.33
Nodes (6): ADR-0045: Только авторитетные данные IANA и ICANN для каталога и содержимого зон, Контекст, Критерии проверки, Последствия, Решение, Связанные документы

### Community 459 - "healthcheck"
Cohesion: 0.33
Nodes (6): interval, retries, start_period, test, timeout, healthcheck

### Community 460 - "Connection"
Cohesion: 0.24
Nodes (3): Connection, test_old_then_new_primary_does_not_reconnect_or_report_split_brain(), test_two_primary_processes_still_raise_on_the_same_live_connections()

### Community 461 - "build"
Cohesion: 0.60
Nodes (6): context, dockerfile, target, build, build, build

### Community 462 - "ADR-0096: Независимая от потребителей и горизонтально масштабируемая поставка translator-service"
Cohesion: 0.22
Nodes (9): ADR-0096: Независимая от потребителей и горизонтально масштабируемая поставка translator-service, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+1 more)

### Community 463 - "x-telemetry-client"
Cohesion: 0.33
Nodes (6): x-telemetry-client, bind, read_only, source, target, type

### Community 464 - "ADR-0110: Общая диагностика translator-service в группе default"
Cohesion: 0.22
Nodes (9): ADR-0110: Общая диагностика translator-service в группе default, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+1 more)

### Community 465 - "20261017-0143-advance-qwen3-binary-site-lora.md"
Cohesion: 0.05
Nodes (36): ADR-0143: Бинарная оценка сайта Qwen3-8B и собственные пакеты LoRA, Контекст, Критерии выбора, Миграция и откат, Последствия и критерии проверки, Решение, Связанные документы, ADR-0146: Автоматическая установка собственного Qwen runtime на хосте (+28 more)

### Community 466 - "ADR-0111: Отдельный операторский вход и явные режимы запуска"
Cohesion: 0.22
Nodes (9): ADR-0111: Отдельный операторский вход и явные режимы запуска, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+1 more)

### Community 467 - "ADR-0044: Точные разрешения для закрытых служебных входов исследования"
Cohesion: 0.29
Nodes (7): ADR-0044: Точные разрешения для закрытых служебных входов исследования, Контекст, Критерии проверки, Миграция и откат, Последствия, Решение, Связанные документы

### Community 468 - "test_fencing_launcher.py"
Cohesion: 0.28
Nodes (7): test_credentials_volume_has_explicit_owner_and_purpose(), test_credentials_volume_must_be_distinct_and_named(), test_foreign_runtime_is_rejected(), inspect(), test_invalid_operator_input_is_rejected(), test_launcher_uses_only_preexisting_native_owner_resources(), test_world_readable_input_is_rejected()

### Community 469 - "ADR-0038: Независимое глобальное заполнение фронтира"
Cohesion: 0.20
Nodes (10): ADR-0038: Независимое глобальное заполнение фронтира, Источники, Контекст, Критерии проверки, Область сканирования, Платные источники, Последствия, Решение (+2 more)

### Community 470 - "ADR-0036: Допуск внешних источников и операторская проверка"
Cohesion: 0.20
Nodes (10): ADR-0036: Допуск внешних источников и операторская проверка, Интерфейс оператора, Контекст, Критерии проверки, Отдельный жизненный цикл источника обхода, Подтверждения и платный доступ, Последствия, Правило публичного источника (+2 more)

### Community 471 - "ADR-0155: Автоматическое восстановление после временной паузы"
Cohesion: 0.22
Nodes (9): ADR-0155: Автоматическое восстановление после временной паузы, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+1 more)

### Community 472 - "ADR-0039: Служебные входы исследования и доказательная очередь оператора"
Cohesion: 0.20
Nodes (10): ADR-0039: Служебные входы исследования и доказательная очередь оператора, Исследование публичного Web, Контекст, Критерии проверки, Миграция и откат, Очередь решений оператора, Последствия, Решение (+2 more)

### Community 473 - "python-tests"
Cohesion: 0.33
Nodes (6): python-tests, packages, needs, permissions, runs-on, steps

### Community 474 - "Clean-room воспроизведение полного локального профиля"
Cohesion: 0.20
Nodes (10): 1. Зафиксировать исходники, 2. Инициализировать и собрать без запуска, 3. Подготовить owner inputs, 4. Выполнить исчерпывающий preflight, 5. Сформировать release BOM, 6. Функциональная приёмка, 7. Решение Production Ready, 8. Адресная диагностика без полного допуска (+2 more)

### Community 475 - "ADR-0061: Естественный поток операторских решений и адаптивная готовность корпуса crawler"
Cohesion: 0.22
Nodes (9): ADR-0061: Естественный поток операторских решений и адаптивная готовность корпуса crawler, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+1 more)

### Community 476 - "translator-service/USER_MANUAL.md"
Cohesion: 0.03
Nodes (73): 00-INFRA-20261106-0012-translator-technical-capability — Посредник перевода и непрозрачный провайдер, Ключевые решения, Контекст, Официальные основания, Последствия, Проверка и откат, 00-INFRA-20261113-0018-independent-roles-and-translation-mtls — Независимое размещение ролей и mTLS Translator, Ключевые решения (+65 more)

### Community 477 - "ADR-0176: Физическая группа управления исследованием"
Cohesion: 0.22
Nodes (9): ADR-0176: Физическая группа управления исследованием, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+1 more)

### Community 478 - "operator_translation.py"
Cohesion: 0.04
Nodes (19): https_url(), main(), test_only_internal_resource_url_allows_query(), configurations(), local_operator(), swagger_url(), instrument_api(), traced_request() (+11 more)

### Community 479 - "workflow_admission.py"
Cohesion: 0.22
Nodes (5): FencingReleaseGateTests, AdmissionError, fetch_runs(), main(), require_success()

### Community 480 - "Техническая телеметрия и подтверждение устойчивой доставки"
Cohesion: 0.40
Nodes (5): Архив и проекции, Передача между устойчивыми журналами, Стандартные входы, Техническая телеметрия и подтверждение устойчивой доставки, Удостоверения и диагностика

### Community 481 - "include"
Cohesion: 0.40
Nodes (4): include, env_file, path, name

### Community 482 - "20261009-0101-provider-injected-platform-ui.md"
Cohesion: 0.04
Nodes (41): ADR-0100: Устойчивая доставка телеметрии из границ владельца, Контекст, Миграция и откат, Проверка, Рассмотренные альтернативы, Решение, Ссылки, ADR-0101: Универсальная оболочка с разделами и состоянием от владельцев (+33 more)

### Community 483 - "Kafka — руководство пользователя"
Cohesion: 0.11
Nodes (19): Kafka — руководство пользователя, Жизненный тест, Защищённое сетевое подключение, Лёгкая проба издателя, Назначение, Обновление журнала издателя, Обновление нативной пробы, Остановка, обновление и восстановление (+11 more)

### Community 484 - "pathlib"
Cohesion: 0.02
Nodes (37): main(), offsets(), verify(), sample(), test_actual_archive_content_is_restored_and_verified(), test_bad_offset_evidence_is_not_accepted(), test_changed_archive_is_rejected_before_extraction(), test_duplicate_archive_member_is_not_silently_overwritten() (+29 more)

### Community 485 - "volumes"
Cohesion: 0.40
Nodes (5): name, name, volumes, delivery-data, delivery-status-data

### Community 487 - "prepare_identity_volume.py"
Cohesion: 0.12
Nodes (17): Декларация владельца, Живость и отзыв, Модули Platform UI, Собственный UI, Совместимость, Архитектура Platform UI, ADR-0117: Loopback HTTP для внедряемых локальных UI, Контекст (+9 more)

### Community 488 - "tls_config"
Cohesion: 0.40
Nodes (4): tls_config, ca_file, cert_file, key_file

### Community 489 - "volumes"
Cohesion: 0.40
Nodes (5): name, name, volumes, tempo-data, tempo-status-data

### Community 490 - "Владельческая workload identity"
Cohesion: 0.40
Nodes (5): Автоматическое сопровождение, Владельческая workload identity, Границы, Идентификаторы и доверие, Файловая доставка

### Community 491 - "backend_ack"
Cohesion: 0.50
Nodes (3): backend_ack(), test_full_otlp_ack(), test_partial_or_unknown_ack_never_discards_data()

### Community 493 - "HTTP endpoints Public Egress Gateway"
Cohesion: 0.40
Nodes (5): Endpoints, показанные в Swagger, HTTP endpoints Public Egress Gateway, Доступ и общие правила, Служебные endpoints Swagger, Тело `POST /v1/fetch`

### Community 494 - "plistlib"
Cohesion: 0.44
Nodes (4): generic_fixture(), store(), test_gate_accepts_exact_fresh_owner_lifecycle(), test_gate_fails_closed_on_incomplete_lifecycle()

### Community 495 - "include"
Cohesion: 0.40
Nodes (4): include, env_file, path, name

### Community 496 - "Platform UI — проверки поставки"
Cohesion: 0.25
Nodes (8): PASS: `docker compose --env-file .env config --quiet`, PASS: `docker run --rm aelev/platform-ui-checks:local black --check api.py prepare.py provision.py health.py publisher_authority.py test`, PASS: `docker run --rm aelev/platform-ui-checks:local mypy api.py prepare.py provision.py health.py publisher_authority.py`, PASS: `docker run --rm aelev/platform-ui-checks:local pytest -q`, PASS: `docker run --rm aelev/platform-ui-checks:local ruff check api.py prepare.py provision.py health.py publisher_authority.py test`, PASS: `npm run build`, PASS: `npm test`, Platform UI — проверки поставки

### Community 497 - "20261026-0158-deep-screening-sensor-surface.md"
Cohesion: 0.04
Nodes (46): ADR-0158: Deep Screening строит пакет сенсорной поверхности сайта, Контекст, Критерии проверки, Последствия, Решение, Связанные документы, ADR-0160: Deep Screening самостоятельно инъектирует интерфейс, состояние и метрики, Контекст (+38 more)

### Community 498 - "stat"
Cohesion: 0.16
Nodes (11): API, test_isolated_cleanup_rejects_a_neighbor_volume_even_without_its_process(), test_local_password_login_cannot_target_remote_or_untrusted_origin(), test_lost_one_time_token_response_preserves_intent_without_retry(), test_readiness_diagnostic_does_not_export_native_secrets(), test_redirect_cannot_forward_operator_request_to_another_origin(), test_retire_rejects_replaced_identity(), test_retire_removes_only_exact_temporary_identity_and_keeps_publisher() (+3 more)

### Community 499 - "steps"
Cohesion: 0.33
Nodes (6): AELEV_INFRASTRUCTURE_FULL_LOCAL_PROVIDER_FIXTURE, GH_TOKEN, quickstart-contract, runs-on, steps, env

### Community 500 - "20261007-0082-self-contained-service-delivery.md"
Cohesion: 0.05
Nodes (32): ADR-0091: Владение Kafka topics издателями контрактов, Исследование практики, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы (+24 more)

### Community 501 - "ADR-0090: Границы конфигурации инфраструктурных компонентов"
Cohesion: 0.29
Nodes (7): ADR-0090: Границы конфигурации инфраструктурных компонентов, Контекст, Критерии проверки, Миграция и откат, Последствия, Решение, Связанные документы

### Community 502 - "Delivery — руководство пользователя"
Cohesion: 0.11
Nodes (20): delivery: спецификация самостоятельной поставки, Приём, счётчики и восстановление, Продление локальных удостоверений, Читающий экспорт публичных issuer, Delivery — руководство пользователя, Автоматическое продление локальной телеметрии, Диагностика остановки критического цикла, Живость и готовность приёмника (+12 more)

### Community 503 - "ADR-0062: Асимметричный classifier безопасного отсева отрицательных Web-источников"
Cohesion: 0.22
Nodes (9): ADR-0062: Асимметричный classifier безопасного отсева отрицательных Web-источников, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+1 more)

### Community 505 - "Спецификация Public Egress Gateway"
Cohesion: 0.29
Nodes (7): Авторизация, Контракт и состояние, Лимиты и отказ, Локальное операторское продление, Сетевой барьер, Спецификация Public Egress Gateway, Эксплуатационные допуски

### Community 506 - "ui-tests"
Cohesion: 0.50
Nodes (4): ui-tests, needs, runs-on, steps

### Community 507 - "Platform Infrastructure: карта каталога"
Cohesion: 0.50
Nodes (4): Platform Infrastructure: карта каталога, Наблюдаемость, Самостоятельные продукты, Совместная поставка

### Community 508 - "postgresql/compose.yml"
Cohesion: 0.50
Nodes (3): include, path, name

### Community 509 - "Проверки инфраструктурной композиции"
Cohesion: 0.50
Nodes (4): Запуск и проверки, Навигация, Основные возможности, Проверки инфраструктурной композиции

### Community 510 - "ADR-0177: Точная цель исследования и кандидат логического источника"
Cohesion: 0.20
Nodes (9): ADR-0177: Точная цель исследования и кандидат логического источника, Контекст, Контракты и совместимость, Критерии проверки, Миграция и откат, Последствия, Решение, Связанные документы (+1 more)

### Community 512 - "ADR-0121: Единственная политика без семейства и ключа"
Cohesion: 0.29
Nodes (7): ADR-0121: Единственная политика без семейства и ключа, Контекст, Критерии проверки, Миграция и откат, Последствия, Решение, Связанные документы

### Community 513 - "keycloak/USER_MANUAL.md"
Cohesion: 0.05
Nodes (35): Changelog, Keycloak: карта каталога, Keycloak, Запуск, Навигация, Основные возможности, Keycloak — нормативная спецификация, Восстановление формы входа (+27 more)

### Community 514 - "ReloadingTLS"
Cohesion: 0.13
Nodes (9): client_tls(), factory(), ReloadingTLS, test_tls_reload_never_falls_back_after_invalid_material(), Живая проверка, Причина и исправление, Проверки и граница, Сопровождение TLS Advance — проверка 23 октября 2026 года (+1 more)

### Community 515 - "ADR-0006: Владение данными и производные проекции"
Cohesion: 0.22
Nodes (9): ADR-0006: Владение данными и производные проекции, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+1 more)

### Community 516 - "stop"
Cohesion: 0.09
Nodes (25): ADR-0170: Единый владельческий вход вычислительной станции, Контекст, Миграция и проверка, Последствия, Решение, Связанные документы, Параметры `.env`, Данные, перенос и восстановление (+17 more)

### Community 518 - "ADR-0092: Техническая идентичность инфраструктурного MinIO"
Cohesion: 0.29
Nodes (7): ADR-0092: Техническая идентичность инфраструктурного MinIO, Контекст, Критерии проверки, Миграция и откат, Последствия, Решение, Связанные документы

### Community 519 - "ADR-0104: Все режимы Compose принадлежат сервисным поставкам"
Cohesion: 0.12
Nodes (16): ADR-0103: Инфраструктурная оркестрация без знания потребителей, Контекст, Миграция и откат, Последствия, Проверка, Решение, Ссылки, ADR-0104: Все режимы Compose принадлежат сервисным поставкам (+8 more)

### Community 520 - "up"
Cohesion: 0.07
Nodes (32): 00-INFRA-20261112-0017-full-runtime-startup — Полный штатный запуск инфраструктуры, Ключевые решения, Контекст, Официальные основания, Последствия, Проверка и откат, Интерфейс локальной установки инфраструктуры, версия 1, Полный локальный профиль (+24 more)

### Community 521 - "check_state.py"
Cohesion: 0.36
Nodes (3): inspect_state(), main(), verify_extension()

### Community 522 - "test_existing_topics_are_verified_without_empty_creation"
Cohesion: 0.25
Nodes (4): do_POST(), configuration(), test_existing_topics_are_verified_without_empty_creation(), result()

### Community 523 - "canonical"
Cohesion: 0.25
Nodes (4): Authenticator, canonical(), test_legacy_description_hash_survives_optional_navigation_order(), test_legacy_status_hash_survives_optional_presence()

### Community 524 - "Руководство: Проверки инфраструктурной композиции"
Cohesion: 0.29
Nodes (7): Аудит документации, Изолированная диагностика clean-room, Официальные руководства, Проверки структуры и секретов, Реальный тест, Руководство: Проверки инфраструктурной композиции, Файлы и операторское окружение

### Community 525 - "00-INFRA-20261106-0002-infrastructure-repository-layout — Имя и корень инфраструктурного репозитория"
Cohesion: 0.33
Nodes (6): 00-INFRA-20261106-0002-infrastructure-repository-layout — Имя и корень инфраструктурного репозитория, Ключевые решения, Контекст, Официальные основания, Последствия, Проверка и откат

### Community 527 - "test_client_health.py"
Cohesion: 0.27
Nodes (4): journal(), test_foreign_owner_is_rejected(), test_fresh_owned_heartbeat_needs_no_network(), test_stale_or_invalid_heartbeat_is_not_healthy()

### Community 528 - "check_routes.py"
Cohesion: 0.57
Nodes (4): check(), env(), query(), request()

### Community 529 - "ADR-0042: Выбор хранилища по нагрузке и ограниченному контексту"
Cohesion: 0.29
Nodes (7): ADR-0042: Выбор хранилища по нагрузке и ограниченному контексту, Контекст, Критерии проверки, Миграция, Последствия, Решение, Связанные документы

### Community 530 - "ADR-0078: Асинхронный каскад отбора и исследования источников"
Cohesion: 0.29
Nodes (7): ADR-0078: Асинхронный каскад отбора и исследования источников, Контекст, Критерии проверки, Миграция и откат, Последствия, Решение, Связанные документы

### Community 531 - "ADR-0093: Многоплощадочная топология инфраструктурного MinIO"
Cohesion: 0.29
Nodes (7): ADR-0093: Многоплощадочная топология инфраструктурного MinIO, Контекст, Критерии проверки, Миграция и откат, Последствия, Решение, Связанные документы

### Community 533 - "00-INFRA-20261106-0003-owner-boundaries-and-consumer-resources — Границы владельцев и ресурсы потребителей"
Cohesion: 0.33
Nodes (6): 00-INFRA-20261106-0003-owner-boundaries-and-consumer-resources — Границы владельцев и ресурсы потребителей, Ключевые решения, Контекст, Официальные основания, Последствия, Проверка и откат

### Community 536 - "Изменения translator-service"
Cohesion: 0.29
Nodes (7): 2026-10-07, 2026-10-08, 2026-10-09, 2026-10-10, 2026-10-11, Изменения translator-service, create_topics()

### Community 539 - "00-INFRA-20261106-0006-technical-storage-boundaries — Границы технических хранилищ"
Cohesion: 0.33
Nodes (6): 00-INFRA-20261106-0006-technical-storage-boundaries — Границы технических хранилищ, Ключевые решения, Контекст, Официальные основания, Последствия, Проверка и откат

### Community 540 - "Observability — руководство по оркестрации"
Cohesion: 0.25
Nodes (8): Observability — руководство по оркестрации, Настройки слоя и географическое размещение, Обслуживание слоя, Официальные руководства, Подготовка и запуск, Проверки, Секреты оркестрации, Структура поставки

### Community 544 - "00-INFRA-20261106-0010-bounded-recovery-and-process-control — Ограниченное восстановление и управление процессами"
Cohesion: 0.33
Nodes (6): 00-INFRA-20261106-0010-bounded-recovery-and-process-control — Ограниченное восстановление и управление процессами, Ключевые решения, Контекст, Официальные основания, Последствия, Проверка и откат

### Community 545 - "00-INFRA-20261106-0008-platform-ui-owner-injection — Владельческая инъекция Platform UI"
Cohesion: 0.33
Nodes (6): 00-INFRA-20261106-0008-platform-ui-owner-injection — Владельческая инъекция Platform UI, Ключевые решения, Контекст, Официальные основания, Последствия, Проверка и откат

### Community 551 - "00-INFRA-20261106-0009-independent-observability-and-telemetry — Самостоятельная наблюдаемость и устойчивая телеметрия"
Cohesion: 0.33
Nodes (6): 00-INFRA-20261106-0009-independent-observability-and-telemetry — Самостоятельная наблюдаемость и устойчивая телеметрия, Ключевые решения, Контекст, Официальные основания, Последствия, Проверка и откат

### Community 552 - "ADR-0079: Имя быстрой стадии Discovery — base-screening"
Cohesion: 0.33
Nodes (6): ADR-0079: Имя быстрой стадии Discovery — base-screening, Контекст, Миграция и откат, Проверка, Решение, Связанные документы

### Community 553 - "ADR-0129: Base Screening является буквальным фильтром политики"
Cohesion: 0.33
Nodes (6): ADR-0129: Base Screening является буквальным фильтром политики, Контекст, Миграция и откат, Последствия и проверка, Решение, Связанные документы

### Community 556 - "00-INFRA-20261106-0014-product-readiness-and-site-admission — Готовность продукта и допуск площадки"
Cohesion: 0.33
Nodes (6): 00-INFRA-20261106-0014-product-readiness-and-site-admission — Готовность продукта и допуск площадки, Ключевые решения, Контекст, Официальные основания, Последствия, Проверка и откат

### Community 557 - "ADR-0130: Приём очереди Base Screening отделён от чтения Web"
Cohesion: 0.33
Nodes (6): ADR-0130: Приём очереди Base Screening отделён от чтения Web, Контекст, Миграция и откат, Последствия и проверка, Решение, Связанные документы

### Community 558 - "00-INFRA-20261109-0016-opaque-provider-runtime-egress — Сеть внешнего непрозрачного провайдера"
Cohesion: 0.33
Nodes (6): 00-INFRA-20261109-0016-opaque-provider-runtime-egress — Сеть внешнего непрозрачного провайдера, Ключевые решения, Контекст, Официальные основания, Последствия, Проверка и откат

### Community 559 - "inventory"
Cohesion: 0.14
Nodes (19): docker(), cleanup(), cleanup_plan(), inventory(), mounted_volumes(), owned(), owned_containers(), verify_preserved() (+11 more)

### Community 560 - "ADR-0131: Ручные маршрутные решения Base Screening"
Cohesion: 0.33
Nodes (6): ADR-0131: Ручные маршрутные решения Base Screening, Контекст, Миграция и откат, Последствия и проверка, Решение, Связанные документы

### Community 563 - "ADR-0132: Встроенное управление обработкой очереди Base Screening"
Cohesion: 0.33
Nodes (6): ADR-0132: Встроенное управление обработкой очереди Base Screening, Контекст, Миграция и откат, Последствия и проверка, Решение, Связанные документы

### Community 564 - "ADR-0133: Технический отсев и последовательные повторные проверки Base Screening"
Cohesion: 0.33
Nodes (6): ADR-0133: Технический отсев и последовательные повторные проверки Base Screening, Контекст, Миграция и откат, Последствия и проверка, Решение, Связанные документы

### Community 565 - "aggregate"
Cohesion: 0.13
Nodes (12): description(), probe(), server_state(), description(), probe(), server_state(), description(), probe() (+4 more)

### Community 566 - "ADR-0135: Публикация Base Screening не зависит от Web-обработки"
Cohesion: 0.33
Nodes (6): ADR-0135: Публикация Base Screening не зависит от Web-обработки, Контекст, Миграция и откат, Последствия и проверка, Решение, Связанные документы

### Community 567 - "ADR-0138: Технические идентификаторы операторских команд Base Screening создаёт backend"
Cohesion: 0.33
Nodes (6): ADR-0138: Технические идентификаторы операторских команд Base Screening создаёт backend, Контекст, Миграция и откат, Последствия и проверка, Решение, Связанные документы

### Community 569 - "ADR-0166: Полный владельческий жизненный цикл конечных сертификатов"
Cohesion: 0.33
Nodes (6): ADR-0166: Полный владельческий жизненный цикл конечных сертификатов, Контекст, Миграция и проверка, Последствия, Решение, Связанные документы

### Community 572 - "ADR-0122: Симметричная декларация темы без логики сопоставления"
Cohesion: 0.33
Nodes (6): ADR-0122: Симметричная декларация темы без логики сопоставления, Контекст, Критерии проверки, Последствия, Решение, Связанные документы

### Community 576 - "Стоимость проб и приоритет CPU — 19 октября 2026 года"
Cohesion: 0.33
Nodes (6): Контроль после изменения, Объём и исходное состояние, Реализация и установка, Регрессии и границы, Сравнение стоимости пробы, Стоимость проб и приоритет CPU — 19 октября 2026 года

### Community 577 - "Ограниченное восстановление инфраструктуры — 18 октября 2026"
Cohesion: 0.33
Nodes (6): Tempo: подтверждённый OOM и восстановление трасс, Ограниченное восстановление инфраструктуры — 18 октября 2026, Переводчик: отдельное незавершённое обновление, Пробы и адресная выкладка, Проверки и сохранность, Установленный ограничитель

### Community 579 - "production-readiness.md"
Cohesion: 0.03
Nodes (63): Встроенное техническое хранилище SQLite, Границы хранения инфраструктуры, Официальные основания, Clean-room full-local: PASS исправленной версии, 11/11, Область вывода, Причина прежнего цикла и адресная проверка, Проверяемый пакет, Функции (+55 more)

### Community 580 - "Повторный запуск инфраструктуры — 26 октября 2026"
Cohesion: 0.33
Nodes (6): Итог и граница проверки, Оставшееся действие, Повторный запуск инфраструктуры — 26 октября 2026, Почему переводчик отсутствовал после предыдущего запуска, Проверки и наблюдавшиеся результаты, Что произошло при фактическом запуске 26 октября

### Community 581 - "USER_MANUAL.md"
Cohesion: 0.06
Nodes (24): Видение Platform Infrastructure, Аксиомы Platform Infrastructure, Обзор Platform Infrastructure, Публичные технические контракты: карта каталога, Совместимый путь прежнего решения, Инфраструктурная оркестрация — спецификация, Общий gate жизненного цикла сертификатов, Самостоятельный выпуск и локальный установщик (+16 more)

### Community 582 - "ADR-0123: Стабильный операторский HTTP API по редакции политики"
Cohesion: 0.33
Nodes (6): ADR-0123: Стабильный операторский HTTP API по редакции политики, Контекст, Критерии проверки, Последствия, Решение, Связанные документы

### Community 583 - "test_recovery_during_guard_does_not_restart"
Cohesion: 0.33
Nodes (3): enrolled(), stopped_predecessor(), test_recovery_during_guard_does_not_restart()

### Community 584 - "compose.compute-worker.mtls.yml"
Cohesion: 0.50
Nodes (3): networks, worker-routed, services

### Community 585 - "ADR-0139: Готовность продукта Base Screening отделена от допуска конкретной production-платформы"
Cohesion: 0.40
Nodes (5): ADR-0139: Готовность продукта Base Screening отделена от допуска конкретной production-платформы, Контекст, Последствия и проверка, Решение, Связанные документы

### Community 587 - "observability/test/standalone-validation-result.md"
Cohesion: 0.06
Nodes (25): Проверки самостоятельной поставки blackbox-exporter, Проверка самостоятельного запуска blackbox-exporter, Проверки самостоятельной поставки delivery, Проверка самостоятельного запуска delivery, Проверки самостоятельной поставки grafana, Проверка самостоятельного запуска grafana, Проверки самостоятельной поставки otel-collector, Проверка самостоятельного запуска otel-collector (+17 more)

### Community 588 - "Автоматическое восстановление после паузы — 23 октября 2026"
Cohesion: 0.40
Nodes (5): Автоматическое восстановление после паузы — 23 октября 2026, Границы результата, Проверки, Результат реализации, Установка и приёмка

### Community 589 - "Сохраняющая остановка, очистка и запуск — 25 октября 2026"
Cohesion: 0.40
Nodes (5): Квитанции и граница, Очистка, Проверки после запуска, Результат, Сохраняющая остановка, очистка и запуск — 25 октября 2026

### Community 590 - "Устойчивые события восстановления — 23 октября 2026"
Cohesion: 0.40
Nodes (5): Две рабочие роли, Доказательства и ограничения, Причина и исправление, Проверки и установка, Устойчивые события восстановления — 23 октября 2026

### Community 591 - "ADR-0127: Независимые целевые действия политики для Connector Builder"
Cohesion: 0.33
Nodes (6): ADR-0127: Независимые целевые действия политики для Connector Builder, Контекст, Критерии проверки, Последствия, Решение, Связанные документы

### Community 592 - "Развёртывание Platform Infrastructure"
Cohesion: 0.40
Nodes (5): Граница конфигурации инфраструктуры, Композиция, Официальные основания, Профили и приёмка, Развёртывание Platform Infrastructure

### Community 593 - "Ключевые архитектурные решения Platform Infrastructure"
Cohesion: 0.50
Nodes (4): Действующие решения, Ключевые архитектурные решения Platform Infrastructure, Правило нового ADR, Унаследованные решения

### Community 594 - "inherited-adrs/INDEX.md"
Cohesion: 0.08
Nodes (6): ADR-0149: Единая шкала соответствия сайта политике в Advance Screening, Контекст, Проверки и миграция, Решение, Связанные документы, Архив унаследованных решений

### Community 595 - "local"
Cohesion: 0.09
Nodes (26): Интерфейс и граница доказательства, Каталог ролей, Полная опись размещения, версия 1, Поля inventory, ADR-0088: Компонентная поставка и оркестрация инфраструктуры, Контекст, Критерии проверки, Миграция и откат (+18 more)

### Community 596 - "Официальные источники архитектурных и эксплуатационных решений"
Cohesion: 0.40
Nodes (5): Общие технические основания, Официальные источники архитектурных и эксплуатационных решений, Сервисные источники, Собственные инфраструктурные решения, Унаследованный архив

### Community 597 - "x-database-identity"
Cohesion: 0.33
Nodes (6): x-database-identity, bind, read_only, source, target, type

### Community 598 - "translator-service/test/status-validation-result.md"
Cohesion: 0.33
Nodes (3): Проверка публикации собственного состояния, Проверка публикации собственного состояния, Проверка собственного технического состояния

### Community 599 - "Диагностика listener и восстановление приёмника — 21 октября 2026"
Cohesion: 0.29
Nodes (6): Границы результата, Диагностика listener и восстановление приёмника — 21 октября 2026, Полная копия и открытие новым выпуском, Проверенный кандидат, Согласованный объём, Установка и доставка

### Community 600 - "volumes"
Cohesion: 0.29
Nodes (7): create_host_path, volumes, bind, read_only, source, target, type

### Community 601 - "Platform Infrastructure — композиция владельцев"
Cohesion: 0.50
Nodes (4): Platform Infrastructure — композиция владельцев, Запуск, Навигация, Основные возможности

### Community 602 - "x-provider-secret"
Cohesion: 0.22
Nodes (9): create_host_path, bind, x-provider-secret, bind, read_only, source, target, type (+1 more)

### Community 603 - "AELEV Platform Infrastructure"
Cohesion: 0.50
Nodes (4): AELEV Platform Infrastructure, Документация и сопровождение, Локальный запуск, Независимые выпуски

### Community 604 - "Контейнерный CLI ограниченного восстановления — 21 октября 2026"
Cohesion: 0.50
Nodes (4): Контейнерный CLI ограниченного восстановления — 21 октября 2026, Проверенный объём, Реальные проверки Mac/Docker Desktop, Регрессии и границы

### Community 605 - "Пользовательские планировщики ограничителя — 22 октября 2026"
Cohesion: 0.40
Nodes (5): Настоящий macOS-регрессионный прогон, Неподтверждённые границы, Область и результат, Пользовательские планировщики ограничителя — 22 октября 2026, Проверки

### Community 606 - "Сохраняющий общий запуск — 23 октября 2026"
Cohesion: 0.40
Nodes (5): Выполнено, Граница результата, Сохранность и восстановление, Сохраняющий общий запуск — 23 октября 2026, Точная очистка

### Community 607 - "Подтверждение аварийного выхода — 25 октября 2026"
Cohesion: 0.50
Nodes (4): Исправление и проверки, Подтверждение аварийного выхода — 25 октября 2026, Причина, Установка и восстановление

### Community 608 - "Структура поставок и инструкции по секретам"
Cohesion: 0.50
Nodes (4): Выполненные проверки, Область изменений, Реализационные ограничения, Структура поставок и инструкции по секретам

### Community 612 - "healthcheck"
Cohesion: 0.40
Nodes (5): interval, retries, test, timeout, healthcheck

### Community 617 - "Первоначальная регистрация в существующем восстановлении"
Cohesion: 0.50
Nodes (4): Границы, Доказательства, Первоначальная регистрация в существующем восстановлении, Реализовано

### Community 620 - "grpc.md"
Cohesion: 0.09
Nodes (20): Официальные источники, Технические gRPC и HTTPS-интерфейсы, Changelog, Public Egress Gateway: карта каталога, Public Egress Gateway, Запуск, Навигация, Основные возможности (+12 more)

### Community 625 - "Восстановление потерянного ответа рестарта — 21 октября 2026"
Cohesion: 0.40
Nodes (5): Восстановление потерянного ответа рестарта — 21 октября 2026, Изолированная проверка Docker и LaunchAgent, Причина и исправление, Проверки и границы, Установка на стенд

### Community 627 - "local-http-validation-result.md"
Cohesion: 0.33
Nodes (4): Platform UI — внешние локальные HTTP-ссылки, translator-service — проверка локального HTTP/OIDC, Пройденные проверки, Состояние и ограничения

### Community 632 - "ADR-0151: Физическая группа и совместная композиция Discovery Engine"
Cohesion: 0.22
Nodes (9): ADR-0151: Физическая группа и совместная композиция Discovery Engine, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+1 more)

### Community 635 - "gateway.py"
Cohesion: 0.05
Nodes (25): Settings, openapi(), swagger_url(), asset(), build_server(), ConcurrencyGate, configure_logging(), GatewayServer (+17 more)

### Community 641 - "Аудит документации инфраструктуры"
Cohesion: 0.50
Nodes (4): Аудит документации инфраструктуры, Выполненные проверки, Выявленные реализационные ограничения, Последовательная сверка владельцев

### Community 643 - "pre_promote"
Cohesion: 0.04
Nodes (49): ADR-0106: Выбираемое ограждение экземпляров PostgreSQL, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Решение (+41 more)

### Community 644 - "services"
Cohesion: 0.50
Nodes (3): ports, services, keycloak

### Community 645 - "services"
Cohesion: 0.50
Nodes (3): ports, services, platform-ui

### Community 654 - "ADR-0148: Ограниченное локальное восстановление инфраструктуры"
Cohesion: 0.20
Nodes (8): ADR-0148: Ограниченное локальное восстановление инфраструктуры, Контекст, Критерии выбора, Критерии проверки, Миграция и откат, Последствия, Рассмотренные альтернативы, Связанные документы

### Community 656 - "healthcheck"
Cohesion: 0.40
Nodes (5): interval, retries, test, timeout, healthcheck

### Community 659 - "otel-collector/status_publisher.py"
Cohesion: 0.53
Nodes (3): description(), probe(), server_state()

### Community 663 - "00-INFRA-20261106-0007-workload-and-operator-identity.md"
Cohesion: 0.03
Nodes (60): Изменения Observability, История изменений, Telemetry Delivery: карта каталога, Telemetry Delivery, Запуск, Навигация, Основные возможности, Задачи Telemetry delivery: публикация состояния (+52 more)

### Community 665 - "Жизненный цикл вычислителя и давление памяти — 26 октября 2026"
Cohesion: 0.33
Nodes (5): Жизненный цикл вычислителя и давление памяти — 26 октября 2026, Исправление, Почему swap большой, Проверки и выкладка, Согласованный объём

### Community 669 - "prometheus/USER_MANUAL.md"
Cohesion: 0.07
Nodes (21): История изменений, Prometheus: карта каталога, Prometheus, Запуск, Навигация, Основные возможности, prometheus: спецификация самостоятельной поставки, Локальная живость и восстановление (+13 more)

### Community 672 - "platform-ui/test/lifecycle.py"
Cohesion: 0.16
Nodes (7): admin(), command(), inventory(), Page, request(), run(), administrative()

### Community 690 - "Сохранение истории остановленных предшественников — 22 октября 2026"
Cohesion: 0.50
Nodes (3): Объём и результат, Проверка, Сохранение истории остановленных предшественников — 22 октября 2026

## Knowledge Gaps
- **75 isolated node(s):** `aelev-kafka-operations`, `AELEV_INFRASTRUCTURE_KAFKA_COMPOSE_PROJECT`, `AELEV_INFRASTRUCTURE_KAFKA_BIND`, `AELEV_INFRASTRUCTURE_KAFKA_PORT`, `AELEV_INFRASTRUCTURE_KAFKA_ADVERTISED_LISTENERS` (+70 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 5795 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **50 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `up()` connect `up` to `stop`, `ADR-0093: Многоплощадочная топология инфраструктурного MinIO`, `Changelog`, `00-INFRA-20261106-0007-workload-and-operator-identity.md`, `Tempo — руководство пользователя`, `Observability — руководство по оркестрации`, `Prometheus — руководство пользователя`, `Подключение к Public Egress Gateway`, `json`, `full_runtime.py`, `OpenTelemetry Collector — руководство пользователя`, `Platform UI — эксплуатация поставщика`, `Руководство: метрики и панели нового владельца`, `Диагностика listener и восстановление приёмника — 21 октября 2026`, `Loki — руководство пользователя`, `Kafka — руководство пользователя`, `grpc.md`, `Keycloak — руководство пользователя`, `ADR-0090: Границы конфигурации инфраструктурных компонентов`, `Создание и подключение UI нового сервиса`, `full_local.py`, `ADR-0151: Физическая группа и совместная композиция Discovery Engine`, `MinIO — руководство пользователя`, `Blackbox Exporter — руководство пользователя`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **What connects `aelev-kafka-operations`, `AELEV_INFRASTRUCTURE_KAFKA_COMPOSE_PROJECT`, `AELEV_INFRASTRUCTURE_KAFKA_BIND` to the rest of the system?**
  _75 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `certificate_lifecycle.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13277310924369748 - nodes in this community are weakly interconnected._
- **Why does `suspend()` connect `time` to `test_recovery_history.py`, `kafka/USER_MANUAL.md`, `Ограниченное восстановление инфраструктуры — 18 октября 2026`, `Kafka — руководство пользователя`, `pre_promote`, `test_cancel_suspend.py`, `os`, `test_automatic_recovery.py`, `Автоматическое восстановление после паузы — 23 октября 2026`, `Руководство translator-service`, `ADR-0148: Ограниченное локальное восстановление инфраструктуры`, `json`, `re`, `ADR-0155: Автоматическое восстановление после временной паузы`, `test_restart_intent.py`, `Контейнерный CLI ограниченного восстановления — 21 октября 2026`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Should `time` be split into smaller, more focused modules?**
  _Cohesion score 0.04148293320267842 - nodes in this community are weakly interconnected._
- **Why does `delivery: спецификация самостоятельной поставки` connect `Delivery — руководство пользователя` to `delivery/renewal.py`, `00-INFRA-20261106-0007-workload-and-operator-identity.md`?**
  _High betweenness centrality (0.016) - this node is a cross-community bridge._
- **Should `uuid` be split into smaller, more focused modules?**
  _Cohesion score 0.08807017543859649 - nodes in this community are weakly interconnected._