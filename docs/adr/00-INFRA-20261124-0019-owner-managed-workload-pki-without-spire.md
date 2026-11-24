# 00-INFRA-20261124-0019-owner-managed-workload-pki-without-spire — Владельческая mTLS без SPIRE

- **Статус:** Принят по явному решению владельца от 2026-11-24
- **Дата:** 2026-11-24
- **Supersedes:** 0007, 0017 и 0018 только в части SPIRE, Workload API, SVID и отдельного native coordinator. Остальные границы сохраняются.

## Контекст

Независимые роли требуют защищённого транспорта и отдельных полномочий, но не определённого поставщика удостоверений. Владелец отказался от SPIRE из-за стоимости регистрации, первоначальных полномочий, агентов и дополнительного установочного контура. Решение сохраняет mTLS и существующее автоматическое сопровождение сертификатов по 0013. OAuth-миграция не выбрана.

## Ключевые решения

- SPIRE Server, Agent, Workload API, join tokens, SVID volumes, installer/bootstrap/export/renewal и связанные Compose, образы, каталожные роли и CI исключаются из действующей поставки. Git и исторические ADR сохраняют происхождение; старые подписанные выпуски не объявляются изменёнными.
- Сохраняются mTLS, строгая цепочка, hostname, точный разрешённый URI SAN, соответствие ключа leaf, EKU, сроки и разделение владельцев. URI `spiffe://…` является идентификатором субъекта и не требует SPIRE. Человеческий вход остаётся Keycloak/OIDC, предметный транспорт — Kafka.
- Production использует утверждённый внешний issuer; local/test — существующие процедуры владельческой PKI. Runtime получает собственный ключ и минимальное публичное доверие, но не ключ CA или право выпуска чужих удостоверений.
- Вычислительные receivers используют `pem-files-v1`; неизменяемая identity policy сохраняет прежние пять полей. Отдельные доверенные read-only settings имеют существующую форму `{consumer_owner, report, certificates}`. Пути report/leaf абсолютные; IDs и пути объявляет владелец. Нового формата либо глобального имени файла нет.
- Проверяется существующий report schema 1 с `owner=telemetry-certificate-renewal`, точный consumer_owner и полный набор IDs, фактический SHA/expiry leaf, ready, renewal_healthy, checked_at возрастом ≤180 секунд и конечный last_success_at не в будущем. Отдельного age-предела last_success_at нет. Стандартный leaf/CA runway >30 дней; утверждённые короткоживущие profiles сохраняют собственные пороги.
- Существующий owner operator автоматически обновляет материал и публикует report последним. Монтируется минимальный каталог либо собственный volume целиком, чтобы atomic replacement был виден. Новые соединения перечитывают материал; startup-only TLS использует штатный owner reload/controlled activation. Статические PEM сами по себе не закрывают готовность сопровождения.
- Полный запуск не содержит SPIRE prerequisite. Runtime health, functional acceptance и production admission остаются разными результатами. Общий daemon, bridge или соседний checkout не становятся межузловым контрактом.

## Последствия

Убирается отдельная система workload identity; выдача, доставка, отзыв, обновление и readiness остаются у владельца и issuer. Мгновенный криптографический отзыв уже выданного leaf не обещается: он определяется PKI и авторизационными барьерами. Версии ОС и зависимостей, inference envelopes, модели, grants и предметные схемы не меняются.

## Проверка и откат

Проверки отклоняют чужой URI/CA/hostname, неверную пару ключ/leaf, истёкший сертификат, отсутствующий/устаревший report, подменённый SHA и неполный certificate set до передачи текста. Владельческое обновление принимается новыми соединениями без сброса очередей. Чистый запуск и bounded functional E2E фиксируются отдельно; unit tests не объявляются production admission. Откат требует операторского решения и не превращает исторические registration receipts в новое полномочие.

## Официальные основания

- [Python 3.13 SSL](https://docs.python.org/3.13/library/ssl.html).
- [OpenSSL x509](https://docs.openssl.org/3.5/man1/openssl-x509/).
- [Docker bind mounts](https://docs.docker.com/engine/storage/bind-mounts/).
- [Владельческий lifecycle](00-INFRA-20261106-0013-owner-certificate-lifecycle.md), [доставка](../../CERTIFICATE_DELIVERY.md), [workload identity](../api/workload-identity.md).
