# Yandex Cloud: опись документации, 28.12.2026

Марьям, живым браузером.

**Откуда.** Основной сайт просит программы его не обходить и сам называет другую дверь: https://yandex.cloud/llms.txt → https://docs.yandex.cloud/index.md. Это официальная копия той же документации. Начало адреса - `https://docs.yandex.cloud/ru/ru/`, в конце `.md`.

**Что сделано.** Числа и команды базы сверены с 37 страницами: программа нашла нужные строки, их прочла я, а не страницы целиком. Прочитан список всех служб. Обзорную страницу каждой остальной службы не открывала: решала по строке в списке.

## Сверены

- billing/concepts/serverless-free-tier
- functions/pricing
- functions/concepts/limits
- functions/concepts/function-invoke
- functions/concepts/runtime/index
- functions/concepts/trigger/timer
- functions/operations/function/lockbox-secret-transmit
- functions/operations/function/function-public
- functions/operations/function/function-private
- api-gateway/concepts/limits
- api-gateway/concepts/extensions/cors
- api-gateway/pricing
- serverless-containers/concepts/limits
- serverless-containers/concepts/container
- serverless-containers/pricing
- storage/pricing
- storage/concepts/limits
- storage/concepts/hosting
- storage/concepts/pre-signed-urls
- ydb/pricing/serverless
- ydb/concepts/limits
- lockbox/pricing
- iam/concepts/authorization/iam-token
- iam/concepts/authorization/api-key
- iam/concepts/authorization/access-key
- billing/concepts/budget
- smartcaptcha/pricing
- managed-postgresql/pricing
- managed-mysql/pricing
- managed-clickhouse/pricing
- managed-valkey/pricing
- storedoc/pricing
- managed-opensearch/pricing
- getting-started/usage-grant
- websql/pricing
- postbox/quickstart
- postbox/pricing
- overview/concepts/services

## Остальные службы: сейчас не нужны

- **Сеть и железо: есть свой сервер:** application-load-balancer, baremetal, backup, cdn, interconnect, cloud-router, compute, network-load-balancer, vpc, dns, cos, cloud-desktop.
- **Большие данные: столько данных у нас нет:** data-proc, data-transfer, data-streams, datalens, datasphere, managed-airflow, managed-kafka, managed-spark, managed-greenplum, managed-spqr, managed-trino, managed-ytsaurus, metadata-hub.
- **Для организаций: безопасность, сотрудники, партнёры:** audit-trails, certificate-manager, ycdr, siem, gost-gateway, kms, organization, security, security-deck, smartwebsecurity, partner, support, microsoft, marketplace.
- **Для больших команд разработки:** cloud-registry, container-registry, managed-gitlab, managed-kubernetes, monium, cloud-apps, quota-manager, message-queue, notifications.
- **Другое: открыть по делу:** video, api-design-guide, architecture, cli, console, getting-started, glossary, overview, resource-manager, tutorials.
- **Закрыты хозяином или переезжают:** iot-core, logging, monitoring, serverless-integrations.

## Не нашла

- Лицензия документации: на зеркале и поиском. В `robots.txt` зеркала читать для ответов ИИ разрешено (`ai-input=yes`), но это не лицензия на перепечатку.
- Тексты в наши материалы не копируем, ставим ссылку.
