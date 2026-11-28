# Kafka

Межсервисный транспорт с постоянным хранением сообщений.

## Основные возможности

- Kafka broker/controller в поддерживаемом одноузловом профиле.
- Хранение сообщений и offsets.
- Технические пробы и публикация состояния.

## Запуск

Сетевой mTLS-профиль использует `compose.yml` + `compose.network.yml` с действующим issuer и точными владельческими ACL. Канонический root выбирает его через `AELEV_INFRASTRUCTURE_KAFKA_PROFILE=network` в Kafka env; `local` сохраняет прежний локальный профиль и не считается защищённым full deployment. Второй broker не создаётся. [Параметры и ACL](USER_MANUAL.md#защищённое-сетевое-подключение).

После подготовки по [руководству](USER_MANUAL.md), из этого каталога:

```sh
docker compose config --quiet
docker compose up -d --no-build --pull never
```

Первоначальная сборка, обновление и восстановление описаны в руководстве. При работе через общую инфраструктурную композицию не запускайте отдельный проект поверх тех же данных.

## Навигация

- [architecture.mmd](architecture.mmd) — диаграмма границы, компонентов и основных потоков владельца.
- [USER_MANUAL.md](USER_MANUAL.md), [SPEC.md](SPEC.md) — использование и правила продукта.
- [INDEX.md](INDEX.md), [TASKS.md](TASKS.md), [CHANGELOG.md](CHANGELOG.md) — агентская карта, ограничения и история.
