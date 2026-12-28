# AI Studio: опись документации, 28.12.2026

Марьям, живым браузером. Начало адреса - `https://aistudio.yandex.ru/ru/docs/`. В карте сайта 968 русских страниц, открыто 355.

| Пометка | Страниц |
|---|---|
| прочитана | 11 |
| сверена: числа и имена полей из базы найдены на живой странице | 20 |
| открыта, не читала: причина ниже | 324 |
| не открывала: причина ниже | 613 |

Ещё прочитаны условия: https://yandex.ru/legal/yagpt_termsofuse/ru/ и https://yandex.ru/legal/cloud_terms_yandex_ai_studio/ru/ (редакция от 23.12.2026).

## Прочитаны

- ai-studio/concepts/security/guardrails
- ai-studio/concepts/security/data-storage
- ai-studio/operations/disable-logging
- ai-studio/pricing
- ai-studio/concepts/limits
- ai-studio/release-notes/deprecations
- vision/concepts/ocr/models
- ai-studio/concepts/workflows/workflow
- ai-studio/concepts/workflows/yawl/integration/disk
- ai-studio/concepts/workflows/cron
- ai-studio/operations/workflows/execution/start-by-telegram

## Сверены с базой

- speechkit/pricing
- speechkit/concepts/limits
- speechkit/stt/speaker-labeling
- speechkit/tts/voices
- speechkit/tts/markup/tts-markup
- ai-studio/concepts/generation/models
- ai-studio/concepts/embeddings
- ai-studio/api/Responses/createResponse
- ai-studio/concepts/agents/skills
- ai-studio/concepts/agents/text-agents
- ai-studio/operations/agents/publish-agent-widget
- ai-studio/operations/get-api-key
- ai-studio/operations/workflows/execution/start-by-timer
- ai-studio/operations/workflows/execution/start-by-yandex-forms
- translate/concepts/supported-languages
- speechkit/stt/models
- search-api/pricing
- vision/ocr/api-ref/TextRecognition/recognize
- ai-studio/sdk/
- ai-studio/quickstart/workflows

## Открыты, не читала

### `ai-studio/…`: 48 - понятия и вопросы: главное уже в базе, остальное - по делу

api/Files/createFile, api/Images/createImage, api/Models/, api/Models/listModels, api/Responses/cancelResponse, api/Vector-stores/createVectorStore, at-ref, concepts/, concepts/agents/, concepts/agents/conversations-api, concepts/agents/realtime, concepts/agents/realtime-sessions, concepts/agents/tools/, concepts/agents/tools/code-interpreter, concepts/agents/tools/filesearch, concepts/agents/tools/image-generation, concepts/agents/tools/mcp-tool, concepts/agents/tools/shell-tool, concepts/agents/tools/websearch, concepts/api, concepts/classifier/, concepts/classifier/models, concepts/evaluation/, concepts/generation/, concepts/generation/chain-of-thought, concepts/generation/function-call, concepts/generation/structured-output, concepts/generation/tokens, concepts/glossary, concepts/logging/tracing, concepts/mcp-hub/, concepts/mcp-hub/templates, concepts/search/, concepts/search/vectorstore, concepts/search/vectorstore-cli, metrics, public-talks, qa/, qa/realtime, quickstart/, quickstart/agent-atelier, quickstart/realtime/, quickstart/realtime/voice-agent-api, realtime/, release-notes/, security/, troubleshooting/error-codes, tutorials/traces-for-litellm-proxy

### `ai-studio/concepts/workflows/…`: 32 - шаги процессов: то же

execution, templating, yawl/, yawl/integration/aistudioagent, yawl/integration/containercall, yawl/integration/databasequery, yawl/integration/foundationmodelscall, yawl/integration/functioncall, yawl/integration/grpccall, yawl/integration/httpcall, yawl/integration/maxmessenger, yawl/integration/mcp, yawl/integration/objectstorage, yawl/integration/ocr, yawl/integration/postbox, yawl/integration/stt, yawl/integration/telegrambot, yawl/integration/tracker, yawl/integration/vectorstore, yawl/integration/workflow, yawl/integration/yandexmessenger, yawl/integration/ydbdocument, yawl/integration/yds, yawl/integration/ymq, yawl/management/fail, yawl/management/foreach, yawl/management/noop, yawl/management/parallel, yawl/management/success, yawl/management/switch, yawl/management/wait, yawl/management/while

### `ai-studio/manage/…`: 7 - подписки и сотрудники организации

concepts/, concepts/subscription, concepts/subscription-usage, operations/add-organization-plugin, operations/manage-profiles, operations/manage-runtimes, operations/manage-subscriptions

### `ai-studio/operations/…`: 78 - пошаговые примеры: наша обёртка `yandeks.py` уже умеет это или нам не нужно

(главная), agents/create-agent-ui, agents/create-filesearch-text-agent, agents/create-function-text-agent, agents/create-image-generation-text-agent, agents/create-prechunked-search-agent, agents/create-voice-agent, agents/create-voice-agent-ui, agents/create-websearch-text-agent, agents/delete-agent-ui, agents/delete-voice-agent-ui, agents/files-remove-ui, agents/files-upload, agents/files-upload-chunks, agents/files-upload-ui, agents/manage-agent-access, agents/manage-context, agents/manage-searchindex, agents/migrate-prompt-id, agents/publish-agent-max, agents/publish-agent-telegram, agents/publish-agent-telemost, agents/skills-create-ui, agents/skills-delete-ui, agents/update-agent-ui, agents/update-voice-agent-ui, agents/use-code-interpreter, agents/use-skill, agents/vectorstore-add-file-ui, agents/vectorstore-create, agents/vectorstore-create-ui, agents/vectorstore-delete, agents/vectorstore-delete-ui, agents/vectorstore-remove-file, agents/vectorstore-remove-file-ui, agents/vectorstore-search, agents/vectorstore-update-ui, agents/voice-agent-asterisk-integration, agents/voice-agent-kz, agents/voice-text-agent, base64-encode, classifier/readymade, consumption-details, embeddings/search, embeddings/search-openai, enable-tracing, evaluation/one-prompt, evaluation/rag, generation/async-request, generation/background-request, generation/completions-basic, generation/completions-function, generation/completions-structured, generation/create-prompt, generation/evaluate-request, generation/function-call, generation/images-generation, generation/mcp-server-access, generation/multimodels-request, generation/multimodels-request-responses, generation/yandexart-request-ui, get-iam-token, mcp-servers/connect-external, mcp-servers/connect-external-api, mcp-servers/create-brand-new, mcp-servers/create-brand-new-api, mcp-servers/create-from-cloud-apps, mcp-servers/create-from-template, mcp-servers/delete-server, mcp-servers/delete-server-api, mcp-servers/get-server-info, mcp-servers/get-server-info-api, mcp-servers/update-server-api, models/get, sdk-migration, security/analyze-logs, security/manage-dictionaries, security/manage-guardrails

### `ai-studio/operations/workflows/…`: 58 - кнопки конструктора процессов: открыть, когда заведём первый процесс

access-rights/role-add, access-rights/role-list, access-rights/role-revoke, constructor/, constructor/aistudioagent, constructor/containercall, constructor/databasequery, constructor/fail, constructor/foreach, constructor/foundationmodelscall, constructor/functioncall, constructor/grpccall, constructor/httpcall, constructor/maxmessenger, constructor/mcp, constructor/noop, constructor/objectstorage, constructor/ocr, constructor/parallel, constructor/postbox, constructor/setup-catch-rule, constructor/setup-restart-policy, constructor/stt, constructor/success, constructor/switch, constructor/telegrambot, constructor/tracker, constructor/vectorstore, constructor/wait, constructor/while, constructor/workflow, constructor/yadisk, constructor/yandexmessenger, constructor/ydbdocument, constructor/yds, constructor/ymq, execution/get-history, execution/get-info, execution/get-list, execution/start, execution/start-by-link, execution/stop, execution/terminate, workflow/create-constructor, workflow/create-yawl, workflow/delete, workflow/get-info, workflow/get-list, workflow/label-add, workflow/label-delete, workflow/label-update, workflow/logs-read, workflow/logs-write, workflow/make-private, workflow/make-public, workflow/monitoring, workflow/network-add, workflow/update

### `alice-ai-pro/…`: 18 - приложение для команд по подписке

(главная), concepts/limits, concepts/memory, concepts/models, concepts/permissions, concepts/plugin-catalog, concepts/plugins, concepts/workplace-project-chat, operations/chats, operations/formulate-task, operations/git, operations/manage-chat-context, operations/projects, operations/scheduled-tasks, qa/troubleshooting, quickstart, quickstart-desktop, release-notes

### `search-api/…`: 24 - свой поиск по интернету: модель ищет сама

at-ref, concepts/, concepts/generative-response, concepts/image-search, concepts/limits, concepts/search-operators, concepts/web-search, concepts/wordstat, operations/generative-search, operations/search-images, operations/search-images-by-pic, operations/smart-snippets, operations/v2-mobile, operations/web-search, operations/web-search-geo, operations/web-search-sync, operations/wordstat-getdynamics, operations/wordstat-getregionsdistribution, operations/wordstat-getregiontree, operations/wordstat-gettop, quickstart/, reference/error-codes, reference/regions, release-notes/

### `speechkit/…`: 40 - речь: в базе цены, пределы, голоса, разметка; остальное - когда начнём озвучку

concepts/api, concepts/ivr-integration, concepts/response, concepts/support-headers, formats, operations/stt-playground, operations/tts-playground, overview, qa/general, qa/stt, qa/tts, quickstart/, quickstart/stt-quickstart-v1, quickstart/stt-quickstart-v2, quickstart/tts-quickstart-v1, quickstart/tts-quickstart-v3, release-notes-stt, release-notes-tts, stt-v3/api-ref/grpc/AsyncRecognizer/recognizeFile, stt/, stt/additional-training, stt/analysis, stt/eou, stt/llm-results, stt/normalization, stt/request, stt/streaming, stt/transcribation, tts/, tts/api/tts-v3-rest, tts/brand-voice/, tts/brand-voice/roles-records, tts/markup/, tts/markup/ssml, tts/markup/ssml-supported-phonemes, tts/markup/tts-supported-phonemes, tts/models, tts/request, tts/roles, tts/templates

### `translate/…`: 10 - перевод: коми-пермяцкого нет

api-ref/Translation/listLanguages, api-ref/Translation/translate, concepts/, concepts/glossary, concepts/glossary-supported-pairs, concepts/translate-html, operations/better-quality, operations/detect, operations/list, operations/translate

### `vision/…`: 9 - OCR: модели и цены в базе

concepts/ocr/, concepts/ocr/supported-languages, ocr/api-ref/TextRecognitionAsync/getRecognition, ocr/api-ref/TextRecognitionAsync/recognize, operations/ocr/text-detection-handwritten, operations/ocr/text-detection-image, operations/ocr/text-detection-pdf, operations/ocr/text-detection-table, release-notes

## Не открывала: 613

- `onprem` и `speechkit-hybrid` - установка на свои серверы организации.
- `speechsense` - разбор звонков покупателей.
- `sdk-ref` - справочник библиотеки: у нас своя обёртка.
- Остальные `api` и `api-ref` - поля методов: открыть, когда будем звать метод.
