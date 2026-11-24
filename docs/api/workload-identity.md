# Владельческая workload identity

Действующее решение — [00-INFRA-0019](../adr/00-INFRA-20261124-0019-owner-managed-workload-pki-without-spire.md). SPIRE, Workload API, join tokens и SVID volumes удалены из действующей поставки. Исторические квитанции старых выпусков не дают новых полномочий.

## Идентификаторы и доверие

Роль владеет собственным ключом и конечным сертификатом. mTLS проверяет цепочку, hostname сервера, точный разрешённый URI SAN, соответствие ключа leaf, EKU и сроки. Синтаксис `spiffe://…` сохраняется как URI principal без SPIRE. Доверия только к CA недостаточно. Человеческий вход использует отдельные Keycloak/OIDC clients.

## Файловая доставка

Вычислительные receivers используют `pem-files-v1`. Неизменяемый `identity.json` содержит ровно `schema_version=1`, `environment`, `delivery=pem-files-v1`, `server_spiffe_id`, `client_spiffe_id`. Допускаются local, test и production; production issuer принимает владелец площадки отдельно. Различные URI принадлежат владельцу и одному trust domain.

Получатель принимает явный абсолютный путь к доверенной read-only конфигурации существующей формы `{consumer_owner, report, certificates}`: report — абсолютный путь к публичному отчёту, certificates — точное отображение owner IDs в абсолютные пути leaf. Глобального имени отчёта или ID нет; certificate map включает собственный фактический leaf. Client paths — `client.crt`, `client.key`, `ca.crt`; server paths — `server.crt`, `server.key`, `client-ca.crt`. Ключ закрыт для группы и остальных; ссылки, специальные файлы и изменение immutable policy/settings отклоняются.

Проверяется существующий report schema1 с owner `telemetry-certificate-renewal`: точный consumer_owner, полный уникальный набор IDs, healthy каждого leaf, ready/renewal_healthy, конечные timestamps не в будущем, checked_at не старше 180 секунд, фактический SHA/expiry leaf, >30 дней runway leaf/CA стандартного профиля. Отдельного 180-секундного age для last_success_at нет. Утверждённые короткоживущие инфраструктурные profiles сохраняют свои пороги.

## Автоматическое сопровождение

Сохраняются существующие владельческие enroll/bind-delivery/install/once/check/rotate/revoke и [контракт доставки](../../CERTIFICATE_DELIVERY.md). Leaf/issuer/report публикуются проверенным набором, report последним; private key остаётся у получателя. Для atomic replacement монтируется минимальный каталог или собственный volume целиком, а не одиночный leaf inode. Новые TLS connections перечитывают материал и report. Ротация во время handshake отклоняется до текста. Startup-only сервер использует собственный reload/controlled activation. Отказ не разрешает HTTP fallback, старый неподтверждённый материал или статические PEM без сопровождения.

## Границы

Одинаковый контракт работает с маршрутизируемыми endpoints локально и на независимых узлах. Общий daemon, Docker DNS или filesystem не являются межузловым интерфейсом. Lifecycle readiness не доказывает качество модели, grants, quota или завершённый E2E. Выдача, отзыв, автоматическое обновление и installation admission остаются у владельца.
