# Changelog

## Unreleased

### ✨ Features

- **Russian (ru)** — PWA language menu, Home Assistant config and entity strings, and `README.ru.md`. A browser language of `ru` is selected automatically.

## v2.2.2 (2026-12-23)

> **Home Assistant 2025.11+ compatibility**

### 🐛 Fixes

- **Deprecated device registry API (#94)** — `device_registry.devices` mapping access is deprecated in Home Assistant 2025.11. Room device handoff, room device reconciliation, button reconciliation, and room device removal now use `async_entries_for_config_entry`. Removes the startup warning on HA 2025.11+.

---

## v2.2.1 (2026-09-12)

> **PWA room order, icons, and firmware sync**

### ✨ Features

- **Room order (#76)** — drag rooms in ⚙ → Rooms; `PUT /rooms/order` persists catalog key order so the grid comes back the same after refresh. **All** stays first and is not in the list.
- **Room card icons (#85)** — add/edit room includes an allowlisted emoji picker. `icon` is stored on the room and used on the grid and settings list. Missing/invalid falls back to the old key map or 🔊. **All** stays 📢.
- **Firmware Sync** — ⚙ → Button firmware fetches the latest GitHub `intercom-button` release into the OTA cache so device Update badges do not wait for the hourly poll.
- **ota_cancel** — `POST /devices/manage` action `ota_cancel` clears leftover hello `ota` without deapproving (HIL / a PWA Update that already applied).

### 🐛 Fixes

- **Phone reorder** — HTML5 drag-and-drop never fires on iOS. A short hold then slide reorders the settings list without blocking a flick-to-scroll.

---

## v2.2.0 (2026-09-10)

> **PWA-managed rooms**

Rooms are added, edited, and deleted in the PWA. YAML and a hand-edited `rooms.json` are no longer how you operate the catalog.

### ⚠️ Breaking changes

- **YAML rooms (#75)** — `home_intercom:` in `configuration.yaml` is deprecated. On first start after upgrade, leftover YAML rooms are imported into the writable UI entry (existing UI keys win) and the YAML config entry is removed. Then delete the YAML block from `configuration.yaml`.
- **Docker seed catalog (#75)** — the image no longer ships a bundled `rooms.json`, and `GET /rooms.json` is gone. New volumes start empty; add speakers in **⚙ → Rooms**. Live config is still `/data/rooms.json` on the `./data` volume — existing catalogs are kept. Do not bind-mount a `rooms.json` file onto the container.
- **Empty new installs** — Add Integration creates an empty room list. Open the PWA to add speakers.

### ✨ Features

- **Rooms write API (#72)** — `PUT` / `PATCH` / `DELETE` on `/rooms/<id>` (HA `/api/home_intercom/rooms/...` and Docker `/rooms/...`).
- **Media player catalog (#73)** — `GET /media_players` for the room picker (grouped by area; `play_media` only).
- **PWA room settings (#74)** — add, edit, and delete rooms from ⚙ → Rooms. Missing speakers stay labelled; deleting a room also drops its HA device.
- **GPIO → room map (#78)** — multi-button panels store per-GPIO room targets from hello `pins` and the PWA device card.

### 🐛 Fixes

- **YAML import deadlock** — leftover YAML is imported after setup so the UI entry can load.
- **Rooms form** — closing the editor resets it; a removed speaker stays selectable as a labelled option.

---

## v2.1.3 (2026-09-10)

> **Server-Triggered OTA from GitHub over LAN**

ESP32 OTA is HTTP-only. Home Intercom downloads the latest `intercom-button` GitHub `.bin` (and `.sig` when present), caches it, and serves it on the LAN so a PWA **Update** can flash buttons without HTTPS.

### ✨ Features

- **Server-triggered OTA (#79)** — PWA Update fetches/caches the latest GitHub firmware; the next hello returns `ota: true` and the ESP32 flashes from `GET /api/home_intercom/firmware`.
- **Update status on device cards** — “可更新” when behind the cached latest image; Update is enabled only when an update is known and the button is online.
- **Background GitHub poll** — hourly cache refresh while at least one button is registered; first hello on an empty registry kicks a fetch so you do not wait an hour.

### 🐛 Fixes

- **Docker hello 500** — QNAP file bind-mounts reject `os.replace` of `device_registry.json` (EBUSY); the store falls back to writing in place.
- **Stale online status** — returning to the PWA no longer marks live buttons offline; `/devices` is refetched when the tab becomes visible.
- **Stale firmware.sig** — replacing the cache drops a previous version’s signature and leftover `.tmp` files.

---

## v2.1.2 (2026-09-09)

> **Pending Device Approval + PWA Device Cards**

Closes the **Server-Driven Configuration** milestone: ESP32 identity is MAC-only; the server owns pairing, auth, and device lifecycle.

### ✨ Features

- **Pending approval (#51)** — new buttons stay pending until approved in the PWA or the HA Approved switch. Hello is held so approve can return `status: ok` without waiting for the next heartbeat.
- **PWA device cards** — approve/deapprove, revoke/unrevoke, and delete in place. List stays sorted by name.
- **Docker `/device/record` alias (#70)** — firmware upload path works on the Flask server, same as HA.

### 🐛 Fixes

- **HA device leftover** — PWA delete also removes the native Settings → Devices card. First hello registers that HA device so it exists to remove.
- **Online window** — a button is online for 30s (three missed hellos) instead of 5 minutes; the PWA list re-renders every 10s.

---

## v2.1.1 (2026-09-09)

> **PWA Theme Switcher + Device List + HA Language Sync**

### ✨ Features

- **Theme switcher (#69)** — Auto / Light / Dark in the PWA footer. Auto follows the OS `prefers-color-scheme`; the choice is persisted. Glyphs are static SVG assets painted with CSS masks.
- **Intercom button list (#52, #59)** — read-only registered buttons in the PWA, collapsed by default.
- **HA language sync (#35)** — PWA language inherits the HA user language from `localStorage`.

### 🐛 Fixes

- **Hyphen panel path (#68)** — `/home-intercom` works for HA sidebar and webpage cards (underscore path still works as a direct URL). README updated.

---

## v2.1.0 (2026-08-31)

> **Custom Chime via PWA + Tier-3 Playback Fixes**

### 🆕 Custom Pre-Announce Chime (#66, #67)

- **PWA settings UI** — upload, preview, and reset a custom broadcast chime from the ⚙ settings panel (MP3 auto-converted to 16 kHz mono WAV in the browser).
- **`/chime` API** — `GET` status, `POST` upload, `DELETE` reset; available on both HA (`/api/home_intercom/chime`) and Docker (`/chime`).
- **Music Assistant** — when a custom chime exists, MA players use `pre_announce_url` instead of the built-in chime.
- **Shared backend** — `resolve_chime_wav`, validation, and storage helpers used by HA integration and Docker server.

### 🐛 Fixes

- **Tier-3 auto-pause** — shared `auto_pause.py` for HA and Docker; basic (Xiaomi/miot) speakers no longer stay `playing` indefinitely when state never reports `playing`.
- **Config entry reload (#64)** — unload platforms before re-setup so saving options no longer triggers `"already been setup"` errors.

---

## v2.0.3 (2026-07-27)

> **ESP32 Buttons as Native HA Devices + YAML Device Lifecycle Fix**

### 🆕 Intercom Buttons as Native HA Devices (#48, #61)

- ESP32 intercom buttons now appear as **native HA devices** with their own config entry ("Home Intercom Buttons").
- Each button gets a **device card** in HA with sensor entities: Last Seen, Firmware Version, Online status.
- **Revoke switch** per device — turn on to block a lost/unknown button without deleting it. Delete the device to permanently remove.
- Device registry edits (rename, move to area) sync back to `device_store.json`.
- MAC-based authentication on `/device/record` — no HA token needed on ESP32 (#47).
- Global audio config endpoint `GET /api/home_intercom/config` — discoverable pre-registration (#39).

### 🐛 Fixes

- **YAML room removal** — when a room is removed from `configuration.yaml`, its device and entities are now properly cleaned up on next restart (#63).
- **Config reload broken** — adding a room via Configure (OptionsFlow) no longer causes `"already been setup"` errors on reload (#64).

---

> **Patch: PWA token persistence — no more 401 after HA restart**

- **PWA 401 fix (#54)** — `pwa_token` was regenerated in memory on every HA restart / integration reload, so already-open PWA pages got `401 unauthorized` on `POST /record` until manually refreshed (worst on iOS home-screen PWA and Companion App). The token is now persisted in `.storage` and survives restarts.
- **Frontend self-heal** — if `POST /record` still returns 401 (e.g. `.storage` deleted or backup restored), the page reloads itself once to pick up the fresh token; a `sessionStorage` guard prevents reload loops.

⚠️ **After upgrading**: pages opened before this release need one final manual refresh (they still hold the old in-memory token). One time only.

---

## v2.0.1 (2026-07-20)

> **Patch: lower min HA version to 2025.7.0**

- Lower `homeassistant` minimum version in `hacs.json` from `2026.7.0` to `2025.7.0` — no 2026.7-specific APIs are used.

---

## v2.0.0 (2026-07-16)

> **Native HA Integration + Config Flow + Device Registry**

### 🔥 Major Changes

- **HA Integration** — Moved from standalone Docker Flask server to native `custom_component`. Now lives in `custom_components/home_intercom/`. Handles `play_media` via `hass.services.async_call()`, `/record` served by `HomeAssistantView`.
- **Config Flow (#36)** — Add Home Intercom via the HA Integrations UI (Settings → Devices & Services → Add Integration). Single-step: pick area, media player, optional announce volume and pause buffer.
- **Options Flow** — Manage rooms via Configure button: add, edit (change media player, volume, buffer), delete. All changes take effect immediately.
- **Dual Config Entry** — YAML (`configuration.yaml`) generates a read-only SOURCE_IMPORT entry. UI creates an editable entry. Rooms from both sources merge; UI rooms override YAML rooms on key collision.
- **Device Registry** — Each room registers as a HA Device with auto-linking to Area. Device names sync with HA Device Edit.
- **PWA Auth Fix** — Shared secret (`secrets.token_urlsafe(32)`) injected as `window._PWA_TOKEN` + `X-PWA-Token` header. Works reliably from HA Companion App WebView.
- **Xiaomi Screen Fix (#33)** — Screen-equipped speakers no longer show random cloud metadata after announcements. Silent `xiaomi_miot.intelligent_speaker` TTS clears the display.

### ✨ Features

- **Three-tier playback** — Music Assistant `play_announcement` → modern player `repeat_set(off)` → basic player with auto-pause timer
- **Pre-announce chime** — WAV-level concatenation, `use_pre_announce` for MA players
- **Configurable announce volume** — per-room `announce_volume` with UI slider
- **Room status endpoint** — `/rooms/status` returns `{status, friendly_name}`, offline speakers greyed out
- **Smart Media Player Filter** — Dropdowns only show entities with `SUPPORT_PLAY_MEDIA`, sorted by area name then friendly name
- **i18n** — Full English + 中文 (zh-Hans), dropdown language selector
- **Insecure Context Warning (#42, #45)** — HTTP (non-HTTPS) access shows a red warning banner explaining microphone requires HTTPS. All PTT buttons disabled until user switches to external HTTPS URL.

### 🔧 Infrastructure

- **GitHub Actions** — CI (lint + test + smoke), Docker build/push, release workflow with HACS ZIP
- **HACS validation** — `hassfest` + `hacs/action` validate integration structure
- **Docker pre-release tags** — Pre-releases push version tag only (not `latest`); stable releases get `latest`
- **YAML Protection** — Trying to delete YAML entry raises `HomeAssistantError` with translated messages
- **Translations** — Full English + 中文 (zh-Hans). Error messages respect browser language via `Accept-Language`

### 📦 Versions

| Component | Version |
|-----------|---------|
| manifest.json | `2.0.0` |
| Docker | `ghcr.io/mdj2812/home-intercom:v2.0.0` |
| HA min version | `2025.7.0` |

---

## v2.0.0-rc2 (2026-07-15)

> **Config Flow + Options Flow + Device Management**

### 🔥 Major Changes

- **Config Flow (#36)** — Add Home Intercom via the HA Integrations UI (Settings → Devices & Services → Add Integration). Single-step: pick area, media player, optional announce volume and pause buffer.
- **Options Flow** — Manage rooms via Configure button: add, edit (change media player, volume, buffer), delete. All changes take effect immediately via `async_reload`.
- **Dual Config Entry** — YAML (`configuration.yaml`) generates a read-only SOURCE_IMPORT entry (`unique_id: home_intercom_yaml`). UI creates an editable entry (`unique_id: home_intercom`). Rooms from both sources merge; UI rooms override YAML rooms on key collision.
- **Device Registry** — Each room registers as a HA Device (`identifiers={(DOMAIN, room_id)}`). Auto-links to Area when room_id is a valid HA area UUID. Device names sync with HA Device Edit.
- **YAML Protection** — Trying to delete YAML entry or device raises `HomeAssistantError` with translated messages (en + zh-Hans). YAML Configure button shows read-only info screen.
- **Smart Media Player Filter** — Dropdowns only show entities with `SUPPORT_PLAY_MEDIA`, sorted by area name then friendly name.
- **Translations** — Full English + 中文 (zh-Hans). `HomeAssistantError` messages respect browser language via `Accept-Language`.

### 🔧 Details

- `vol.Optional` fields use `0 = disabled` convention — HA form behavior workaround
- Config entry data/options merge pattern with `entry_rooms` dict
- `_apply_optional_fields` helper shared between add/edit flows
- Room key collision logged as warning
- `_media_player_choices` sorts by area name (no-area entities sort last)

### 🐛 Fixes

- Fixed: editing room clears optional fields when user sets 0
- Fixed: Manage Rooms dropdown shows device-level names (from Device Edit)

### 📦 Versions

| Component | Version |
|-----------|---------|
| manifest.json | `2.0.0-rc2` |
| Docker | `ghcr.io/mdj2812/home-intercom:v2.0.0-rc2` |
| HA min version | `2025.7.0` |

---

## v2.0.0-rc1 (2026-07-13)

> **Breaking**: Docker-centric Flask server replaced by native HA integration.  
> The integration now lives in `custom_components/home_intercom/`.

### 🔥 Major Changes

- **Home Assistant Integration** — Moved from standalone Docker Flask server to native HA `custom_component`. Handles `play_media` via `hass.services.async_call()`, `/record` endpoint served by `HomeAssistantView`. Room configuration via `rooms.json`.
- **PWA Auth Fix** — Switched from HA token authentication to shared secret (`secrets.token_urlsafe(32)`). Injected into HTML as `window._PWA_TOKEN` and sent via `X-PWA-Token` header. Works reliably from Home Assistant Companion App WebView.
- **Xiaomi Screen Fix (#33)** — Screen-equipped speakers no longer show random cloud metadata ("心灵之谜"). After playback, silent `xiaomi_miot.intelligent_speaker` TTS clears the display.

### ✨ Features

- **Three-tier playback** — Music Assistant → modern player (repeat_set) → basic player with auto-pause timer. Same logic, now running inside HA.
- **Pre-announce chime** — WAV-level concatenation, `use_pre_announce` for MA players
- **Configurable announce volume** — per-room `announce_volume` with UI slider
- **Room status endpoint** — `/rooms/status` returns `{status, friendly_name}`, offline speakers greyed out
- **i18n** — zh-CN / en with dropdown language selector

### 🔧 Infrastructure

- **GitHub Actions** — CI (lint + test + smoke), Docker build/push, release workflow with HACS ZIP
- **Docker pre-release tags** — Pre-releases push version tag only (not `latest`); stable releases get `latest`
- **HACS validation** — `hassfest` + `hacs/action` validate integration structure

### 📦 Versions

| Component | Version |
|-----------|---------|
| manifest.json | `2.0.0-rc1` |
| Docker | `ghcr.io/mdj2812/home-intercom:v2.0.0-rc1` |
| HA min version | `2025.7.0` |

---

## v1.6.3 (2026-07-10)

- **Room status & friendly names** — `/rooms/status` now returns `{status, friendly_name}` per room, device names displayed on room cards
- **Offline button disable** — PTT buttons greyed out when speaker is unavailable or lacks `play_media` support
- **State timeout** — `STATE_TIMEOUT` env var (default 5s) for slow Bluetooth/MA entities; query timeouts are handled gracefully
- **Preview fallback** — local dev without `HA_TOKEN` now shows mock room data instead of a blank grid
- **i18n dropdown** — language selector moved to footer with dropdown UX, emojis removed from i18n strings
- **Room card redesign** — room name + device name on left, icon on right; horizontal broadcast card layout
- **PTT icon** — unified 9-cell grid structure for CSS theming flexibility
- **Footer** — version number + language selector in footer, avoiding header layout jumps
- **CSS refactor** — grid → flexbox, responsive sizing, stylelint compliance
- **Tests** — 96 pytest tests, 88% coverage

## v1.6.2 (2026-07-08)

- **Pre-announce chime** — doorbell sound prepended to announcements via WAV-level concatenation
- **Two-tier chime strategy** — MA players use native `use_pre_announce`, standard players get chime baked into audio
- **Configurable announcement volume** — `announce_volume` per room in `rooms.json`, volume slider + mute/unmute in web UI (MA players only)
- **Disable unavailable speakers** — greyed out button with tooltip, frontend guard on start recording
- **`_concat_wavs()`** — WAV concatenation helper with format mismatch fallback (copies original on mismatch)
- **Chime file** — Universfield Clear Bell Chime (2s, +12dB), served from `/static/pre_announce.wav`
- **Stylelint** — restored `extends: stylelint-config-standard`, Python test uses `npm install -g` to match CI
- **Tests** — 88 pytest tests, 94% coverage

## v1.6.1 (2026-07-07)

- **Chinese README** — added `README.zh-CN.md` with localized UI screenshot
- **English README** — switched primary language to English, de-branded (generic `media_player`, not Xiaomi-specific)
- **Public release cleanup** — sanitized internal IPs, domains, and device IDs
- **AUDIO_DIR fix** — moved `os.makedirs()` after config validation to avoid empty directory residue
- **GitHub Actions CI** — quality (lint + test + coverage≥85%) and build-docker workflows
- **Docker image** — split `docker/.docker-image` into version-only, CI variables managed separately
- **Three-tier auto-stop** — MA `play_announcement` → modern `repeat_set(off)` → basic timer fallback
- **repeat_set smart stop** — HomePod/Chromecast players stop naturally via `SUPPORT_REPEAT_SET`, no timer needed
- **PAUSE_BUFFER configurable** — env var to adjust timer buffer duration, fixes Xiaomi early cutoff
- **Entity attribute caching** — `_get_entity_info()` with double-checked locking + success-only cache, prevents transient errors from permanently downgrading speaker capabilities
- **Refactor** — `state()` as single entry point, `_play_media()` and `_entity_attrs()` extracted, eliminates duplicate API calls
- **Music Assistant guide** — README section recommending MA players for native `play_announcement` (no timer needed)
- **Tests** — 74 pytest tests, 94% coverage

## v1.6.0 (2026-06-28)

- **去掉 ffmpeg** — Docker 镜像 579→131MB，纯 Python PCM→WAV，无外部依赖
- **PCM 录音** — MediaRecorder opus 采集 → decodeAudioData 解码 → OfflineAudioContext 重采样 16kHz
- **`/record` 端点** — 替代 `/convert`，支持裸 PCM（PWA）和完整 WAV（ESP32 按键）双输入
- **PUBLIC_URL** — 反代场景（Caddy）支持，HA 通过域名获取音频
- **setPointerCapture** — PPT 按键可靠性修复，避免手指晃动导致录音截断
- **review** — 常量化（WAV_MAGIC/PCM_BPS/WAV_HEADER_SIZE），函数封装，ruff 格式化
- **测试** — 59 个 pytest 测试，93% 覆盖率

## v1.5.2 (2026-06-15)

- **i18n** — PWA 中英文切换（zh-CN / en），右上角按钮，localStorage 持久化
- **i18n 房间名** — 语言切换时房间名同步翻译，使用 `rooms.json` 的 `name_en` 字段
- **测试** — 57 个 pytest 测试，93% 覆盖率，含 HTML/JS 质量检查
- **lint** — ruff 静态检查 + format，CI 自动执行
- **CI quality workflow** — push/PR 自动 lint + test + coverage≥85%

## v1.5.1 (2026-06-15)

- **修复** — ffmpeg 失败时 `os.unlink()` 文件不存在导致 500 crash，加 `os.path.exists()` 守卫

## v1.5.0 (2026-06-15)

- **去掉 n8n** — Flask 直接调 HA REST API，不再依赖 n8n webhook
- **HAClient** — 抽取 `ha_client.py`，封装 HA 状态查询、服务调用、播放+自动暂停
- **auto-pause** — 后台线程轮询确认播放开始 → 等音频时长 → pause + 5 次重试，防止小爱 repeat
- **HA_URL** — 废弃 `HA_HOST` + `HA_SCHEME`，改为单一 `HA_URL` 变量，`urlparse()` 解析
- **SELF_URL 移除** — 废代码清理，URL 自动检测
- **docker-compose.example** — 同步更新 HA_URL 配置

## v1.4.4 (2026-06-15)

- **修复** — `stopRecording()` 中停止 MediaStream tracks 后漏设 `mediaRecorder = null`，导致第二次录音失败（400）

## v1.4.3 (2026-06-15)

- **WAV 直通** — ESP32 硬件按键发来的 PCM WAV 跳过 ffmpeg，直接 serve；用 `wave` 模块解析头，不硬编码 offset
- **音频处理重构** — 抽出 `_handle_wav_passthrough()` / `_handle_webm_convert()`，`convert()` 路由瘦身
- **常量声明** — `WAV_MAGIC`、`TMP_PREFIX`、`FFMPEG_SR`/`BPS`/`BYTERATE` 模块级常量，消除魔数
- **麦克风释放时机** — 从 `sendAudio()` 移到 `stopRecording()`，录音结束立即释放，不等网络请求
- **ffmpeg 异常处理** — try/except 仅包裹 ffmpeg 分支，失败时 `os.unlink()` 清理残留文件

## v1.4.2 (2026-06-14)

- **Flask → waitress** — 生产级 WSGI 服务器，支持多线程并发，去掉开发服务器警告
- **waitress trusted_proxy 配置** — 正确传递 `X-Forwarded-Proto` header，Caddy 反代时 URL 正确拼 `https://`
- **麦克风释放** — 发送完成后释放 MediaStream，浏览器不再显示麦克风占用
- **日志修复** — `PYTHONUNBUFFERED=1` + logging 配置，waitress 下日志正常输出

## v1.4.1 (2026-06-14)

- **去掉 SELF_URL** — 改用 `request.host_url` + `X-Forwarded-Proto` 自动获取，Caddy 反代时正确拼 `https://`
- **去掉 compose ports** — host 网络模式无需端口映射
- **README 清理** — 去掉环境变量默认值

## v1.4.0 (2026-06-14)

- **去掉 SCP/SSH** — Flask 本地 serve 音频，HA 通过 HTTP 直接拉取，不再依赖 SSH key
- 新增 `SELF_URL`、`AUDIO_DIR` 环境变量
- Dockerfile 移除 openssh-client，compose 移除 SSH key 挂载

## v1.3.2 (2026-06-14)

- **全部广播卡片横排布局** — 左文右按钮，Grid 布局，space-around 均匀分布
- **标题优化** — 缩小字号、左对齐、减少顶部间距

## v1.3.1 (2026-06-14)

- **UI 大改版** — Apple Home 风格卡片网格，圆形按压说话按钮，录音/发送/已发送状态动效
- **绿色主题统一** — 录音→发送→已发送，按钮、边框全程绿色，橙色转圈标识发送中
- **音箱在线指示** — 房间名右侧绿点/灰点，每 30s 轮询 HA 查询小爱音箱状态
- **修复** — 发送中动画不显示（CSS selector）、状态文字抖动（固定高度）、按钮溢出裁剪

## v1.2.2 (2026-06-14)

- **NAS 部署** — 确认 Celeron N5095 转码足够快（10s 音频 < 10ms），迁移到 NAS
- **超时调整** — ffmpeg 15→60s, SCP 10→30s，兼容低性能设备
- **CI** — 建立 Gitea Actions，`.docker-image` 变更自动 build & push

## v1.2.1 (2026-06-14)

- **端口改为 8764** — 避免与 NAS 上其他容器冲突

## v1.2.0 (2026-06-14)

- **PWA 图标** — 广播主题图标（SVG + 4 尺寸 PNG），支持添加到主屏幕
- **Caddy 反向代理** — `https://broadcast.example.com/` HTTPS 访问，满足 PWA getUserMedia 要求
- **项目目录整理** — `src/` 源码、`docker/` 容器配置、`assets/` 素材、`n8n/` workflow 备份
- **静态文件路由** — `/static/<path>` catch-all 替代 5 个独立路由
- **镜像版本管理** — `docker/.docker-image` 单一真相源

## v1.1.0 (2026-06-14)

- **全部广播** — 顶部金色「全部」按钮，一次录音同时发送到所有房间
- **n8n 状态轮询** — 播放后轮询 `state=="playing"` 确认音箱真正开始播，再倒计时 Wait(duration)；Pause 后循环确认停止，解决 repeat:all 导致的重播
- **固定文件名** — 每房间一个固定文件 `intercom_<room>.wav`，新录音覆盖旧，不会堆积
- **rooms.json 外部化** — 添加/修改房间只需改 JSON，PWA 按钮自动生成，无需改代码
- **PWA 触感优化** — 按钮间距、高度自适应、「按住录音松开发送」提示
