# LOBO — Autonomous AI Desktop Pet Robot & Cryptographic Hardware Copilot (HWA26-V746)

LOBO pairs an ESP32-S3 with a Python Brain. Touch-to-talk sends microphone PCM to the host, which transcribes speech, routes the request, and returns speech and face states. Desktop automation has a strict policy mode, signed command envelopes on supported control messages, and physical confirmation for risky actions.

**Phase-2 evidence** — 20 December 2026

- Voice benchmark. 10/10 under four seconds to first audio. 8/10 finished synthesis under four seconds. Median first audio 1432.8 ms.
- Intent benchmark. 36/40 (90.0%) with synthesized input and stubbed OS effects.
- Brain coverage. 64% statement coverage, 1 failed, 54 passed in 25.98s.
- Mobile. 360 px across all five desktop UI tabs, with a 96/100 Lighthouse accessibility score and a replayable four-step tour.

The voice and intent runs used synthetic speech. Physical audio timing, TFT frame rate, and hardware reconnect timing require a connected device. English labels remain in the translated UI, and the local Brain used an English voice for Telugu TTS. [Full requirement and test matrix](EVIDENCE.md)

## Architecture

```text
┌───────────────────────────────────────────────────────────────┐
│ ESP32-S3 N16R8 · ST7735 · INMP441 · MAX98357A · two TTP223 ears │
└─────────────────────────────┬─────────────────────────────────┘
          UDP :8444 discovery │ PB WebSocket :8443, PCM16 audio,
                             │ face state and touch challenges
┌─────────────────────────────┴─────────────────────────────────┐
│ Python Brain                                                   │
│ Whisper STT → Hermes [local tools / chat / scoped agent]        │
│              → Kokoro TTS → reply audio and face state          │
│ ConsentGate · HMAC verification · RBAC · audit events           │
└───────────────┬──────────────────────────┬────────────────────┘
       HTTP :8080 UI / simulator      JSON WS :8765
       Settings and audit API         Desktop UI / Dynamic Island
```

The Agentic firmware exchanges binary `PB` frames on port 8443. UDP 8444 discovers the Brain. The web UI, simulator and authenticated HTTP endpoints use port 8080. The desktop UI and Dynamic Island use the JSON event WebSocket on port 8765. The larger ecosystem firmware and its widget simulator are separate implementations in `firmware/` and `tools/virtual-robot-emulator/`.

## ESP32-S3 N16R8 wiring

| Module | ESP32 GPIO | Power and wiring |
|---|---|---|
| ST7735 TFT | MOSI 11 · SCLK 12 · CS 10 · DC 9 · RST 14 · BL 21 | Logic at 3.3 V. Verify the breakout power and backlight labels. |
| INMP441 microphone | BCLK 4 · WS 5 · SD 6 | 3.3 V. L/R to GND for the left channel. |
| MAX98357A amplifier | BCLK 15 · LRC 16 · DIN 7 · SD/MODE 17 | 5 V VIN, common GND. Connect speaker to amplifier outputs. |
| TTP223 ear sensors | Left OUT 1 · right OUT 2 | 3.3 V, common GND, active high. |
| Optional microSD | CS 38 · MOSI 39 · MISO 40 · SCK 41 | Use the voltage specified by the breakout. |

Common ground is required. Keep GPIO 33–37 free on N16R8 boards with octal PSRAM. The Agentic firmware pinout is authoritative for this build. [Agentic firmware pins](agentic-mode/esp32-firmware/include/pins.h)

## Setup and launch

1. Install Python 3.12, Git and the platform audio dependencies, including PortAudio. A first run can download the speech model files. Pre-stage verified models in the ignored model directory for an offline run.
2. Copy `agentic-mode/.env.example` to `agentic-mode/.env`. Set the model configuration for a local Ollama model or a provider. Set the bind to loopback for a single-machine evaluation. Configure the owner and admin password hashes before allowing LAN access.
3. Run `./start_lobo.sh` from the repository root. It creates the virtual environment, installs the Brain dependencies, and starts the service. Set `LOBO_PYTHON` to reuse a provisioned interpreter.
4. Open `http://127.0.0.1:8080/` for Agentic Mode or `http://127.0.0.1:8080/sim` for the virtual ESP32. Windows users can start the PC voice service and Dynamic Island with `start-pc-voice-island.ps1` after configuring that stack.
5. Install PlatformIO. Copy `agentic-mode/esp32-firmware/include/config.example.h` to `agentic-mode/esp32-firmware/include/config.h`, then configure Wi-Fi and the device secret locally. The following command only compiles.

```sh
./start_lobo.sh
pio run -d agentic-mode/esp32-firmware
```

The wider TypeScript workspace uses Node and the pnpm version in `package.json`. Run `pnpm install --frozen-lockfile`, then `pnpm build`. `pnpm test:e2e` runs the ecosystem flows. [PlatformIO target](agentic-mode/esp32-firmware/platformio.ini) · [Windows launcher](start-pc-voice-island.ps1)

## Environment variables

| Names | Purpose |
|---|---|
| `LLM_PROVIDER`, `LLM_MODEL` | Select the provider and model identifier. |
| `LLM_API_KEY`, `LLM_BASE_URL` | Generic provider credential and optional OpenAI-compatible endpoint. |
| `NVIDIA_API_KEY`, `ZAI_API_KEY`, `GLM_API_KEY` | Provider-specific NVIDIA and Z.ai credentials. |
| `GEMINI_API_KEY`, `GOOGLE_API_KEY`, `OPENROUTER_API_KEY` | Provider-specific Google and OpenRouter credentials. |
| `OPENAI_API_KEY`, `ANTHROPIC_API_KEY` | Credentials used by the Brain config loader for those providers. |
| `WS_HOST`, `WS_UI_PORT`, `WS_ESP32_PORT`, `HTTP_SIM_PORT` | Host bind and ports for UI WebSocket, ESP32 PB WebSocket and web UI. UDP discovery uses port 8444. |
| `WHISPER_MODEL`, `WHISPER_DEVICE`, `WHISPER_LANGUAGE`, `WHISPER_HOTWORDS` | STT model, compute device, PC-router input language and recognition hints. |
| `KOKORO_MODEL_PATH`, `KOKORO_VOICES_PATH`, `KOKORO_VOICE` | Local ONNX model path, voice table path and default speaker. |
| `TTS_ENGINE`, `TTS_VOICE`, `RESPONSE_LANGUAGE` | Saved engine setting, speaker and response locale. This Brain runs Kokoro. |
| `AUDIO_PLAYBACK`, `MIC_ENABLED` | Enable local speaker playback and continuous host microphone capture. |
| `BREAK_REMINDERS_ENABLED`, `REMINDER_INTERVAL_MIN`, `NOTIFICATION_SUMMARY_ENABLED` | Persist break, interval and summary preferences. |
| `DEVICE_SHARED_SECRET_HEX`, `CONSENT_2FA_TIMEOUT_MS` | Provisioned device HMAC secret and gesture confirmation timeout. |
| `LOBO_STRICT_PHASE2_POLICY`, `LOBO_REQUIRE_COMMAND_HMAC` | Enable Phase-2 allow-list for privileged roles and require command envelopes on supported messages. |
| `LOBO_OWNER_USERNAME`, `LOBO_ADMIN_USERNAME` | Owner and admin login identifiers. |
| `LOBO_OWNER_PASSWORD_HASH`, `LOBO_ADMIN_PASSWORD_HASH` | Scrypt password hashes for owner and admin accounts. |
| `LOBO_SESSION_SECRET`, `LOBO_BRAIN_BUS_TOKEN` | Independent session-signing secret and optional BrainBus authentication token. |
| `LOBO_HTTP_RATE_LIMIT`, `LOBO_WS_RATE_LIMIT` | Tune HTTP and WebSocket request caps. |
| `LOBO_ALLOW_LAN_UI_WS`, `LOBO_ALLOW_UI_2FA` | UI WebSocket LAN origin and optional simulator confirmation controls. |
| `PETBOT_ALLOW_UNVERIFIED_2FA`, `PETBOT_REQUIRE_UI_HMAC` | Legacy simulator/UI authentication controls. |
| `HERMES_HOME_DIR`, `LOBO_FULL_DESKTOP_TOOLS`, `LOBO_CHROME_CDP_PROFILE` | Hermes state directory, desktop tool profile and optional Chrome profile. |
| `LOBO_AUDIT_LOG_PATH`, `LOBO_INDIC_CLOUD_STT`, `LOBO_DISCOVER` | Audit output location, Indic recognition option and discovery toggle for launch tools. |
| `BRAIN_WS_URL`, `LOBO_ENABLE_AUTOSTART` | Dynamic Island BrainBus URL and Windows autostart preference. |
| `HF_HOME`, `HF_HUB_OFFLINE` | Model cache location and offline mode for Hugging Face assets. |
| `PYTHON_BIN`, `LOBO_PYTHON` | Python executable for setup and optional already-provisioned interpreter used by the scripts. |
| `PC_STT_AUTH_TOKEN`, `PC_STT_HTTP_PORT`, `PC_LOCAL_SPEAKER` | Separate PC voice service speech endpoint authentication, bind port and local playback. |
| `GROQ_API_KEY`, `PETBOT_DEVICE_SHARED_SECRET_HEX` | Optional PC voice service provider credential and device secret alias. |
| `ENABLE_LOCAL_OLLAMA`, `OLLAMA_HOST`, `OLLAMA_MODEL`, `LOBO_LOCAL_ONLY` | Local PC router provider controls. |
| `LOBO_MIC_SOURCE`, `LOBO_LOG_TURN_METRICS`, `LOBO_HARNESS_HTTP_URL` | PC voice input routing, diagnostic timing log and optional host daemon URL. |
| `NVIDIA_MODEL`, `NVIDIA_BASE_URL`, `GEMINI_MODEL`, `OPENROUTER_MODEL`, `OPENAI_MODEL` | Optional PC-router model identifiers and NVIDIA endpoint override. |
| `KOKORO_LANG`, `LOBO_PERSIST_UI_LANGUAGE` | PC speech locale and whether the application saves the UI language. |
| `LOBO_ALLOW_UNAUTH_LAN_STT`, `LOBO_SESSION_PASSKEY`, `PETBOT_LOOPBACK_TOKEN`, `PETBOT_HERMES_BRIDGE_TOKEN` | PC speech and desktop-harness authentication settings. |
| `PETBOT_PC_BRIDGE_IDENTITY_PATH`, `LOBO_MEMORY_PATH`, `LOBO_PERSIST_MEMORY` | PC bridge identity path and optional conversation memory settings. |
| `LOBO_DEBUG_TRANSCRIPTS`, `LOBO_CMD_DEDUPE_SEC`, `LOBO_FOLLOW_UP_AFTER_SPEECH` | PC turn diagnostics, command deduplication window and follow-up listening. |
| `LOBO_AGENT_MAX_TOKENS`, `LOBO_LIGHT_MAX_TOKENS`, `LOBO_LLM_TIMEOUT_SEC`, `LOBO_ROUTE_DEADLINE_SEC` | Token budgets and time limits for local and cloud PC routing. |
| `LOBO_ADAPTIVE_THINKING`, `LOBO_USE_HERMES_HARNESS`, `HERMES_INTERACTIVE` | Optional planning and Hermes runtime modes for the PC stack. |
| `LOBO_HERMES_ALLOW_MIGRATION`, `LOBO_HERMES_API_MAX_RETRIES`, `LOBO_HERMES_AUTO_RECOVERY_CYCLES`, `LOBO_HERMES_SMART_APPROVAL` | PC Hermes routing compatibility, retry and approval settings. |
| `LOBO_ORCHESTRATOR_ENABLED`, `LOBO_ORCH_THINKING`, `LOBO_ORCH_TIMEOUT_SEC` | Enable the optional task orchestrator and set its thinking mode and request timeout. |
| `LOBO_ORCH_MAX_STEPS`, `LOBO_ORCH_MAX_STEP_RETRIES`, `LOBO_ORCH_MAX_TOTAL_EXECS`, `LOBO_ORCH_MAX_WALL_SEC` | Orchestration limits for steps, retries, executions and overall runtime. |
| `LOBO_TERMINAL_TIMEOUT`, `LOBO_TERMINAL_MAX_TIMEOUT`, `TERMINAL_TIMEOUT`, `TERMINAL_MAX_FOREGROUND_TIMEOUT` | Terminal execution timeout bounds in the PC service and Hermes host. |
| `LOBO_VL_VERIFY_ENABLED`, `LOBO_VL_VERIFY_TIMEOUT_SEC`, `LOBO_VL_LAUNCH_SETTLE_SEC`, `LOBO_VISION_DEDUPE_TTL_SEC` | Optional PC screenshot verification and timing controls. |
| `LOBO_ICON_DETECT_MODEL`, `LOBO_VL_VERIFY_JPEG_QUALITY`, `LOBO_VL_VERIFY_MAX_DIM`, `LOBO_VL_VERIFY_MAX_TOKENS` | Visual model and screenshot encoding limits for the optional PC verification path. |
| `GROQ_VISION_MODEL`, `LOBO_GROQ_VISION_JPEG_QUALITY`, `LOBO_GROQ_VISION_MAX_DIM`, `LOBO_GROQ_VISION_MAX_TOKENS` | Optional Groq vision model and visual input/output limits. |
| `HOST`, `PORT`, `LOG_LEVEL` | Service bind, port and logging configuration in the wider workspace. |
| `PETBOT_WIFI_SSID`, `PETBOT_WIFI_PASSWORD` | Local hardware bridge Wi-Fi provisioning inputs. |

Configuration references include additional optional PC service tuning flags. [Brain config](agentic-mode/brain/config.py) · [Provider settings](agentic-mode/brain/provider_manager.py) · [PC voice service](services/pc-voice-brain/pc_bridge.py)

## Run verification

```sh
./run_tests.sh
agentic-mode/.venv/bin/python tools/bench_voice_latency.py
agentic-mode/.venv/bin/python tools/bench_intent_40.py
node -c agentic-mode/desktop-ui/app.js
node -c agentic-mode/desktop-ui/face_renderer.js
node -c agentic-mode/desktop-ui/i18n.js
pio run -d agentic-mode/esp32-firmware
```

The R1 and R2 scripts accept `--wav-dir` for the recorded corpora. The default runs used built-in Kokoro-generated test audio. Verified on 20 December 2026 with Python 3.12, CPU Whisper and Kokoro, and Chrome. The full Brain run reported **1 failed, 54 passed in 25.98s**, with **64%** statement coverage. Agentic PlatformIO compile and five JavaScript syntax checks passed. The ecosystem E2E run reported **6 passed, 1 failed**. [Commands, test names and logs](EVIDENCE.md)

## Phase-2 checklist

| Item | Implemented path and audit finding |
|---|---|
| R1 | Firmware PTT and discovery, desktop face, real synthetic-audio benchmark. Hardware timing pending. [Firmware](agentic-mode/esp32-firmware/src/main.cpp#L593) · [Brain coordinator](agentic-mode/brain/main.py#L1393) |
| R2 | Strict five-action allow-list, HMAC and replay rejection in strict command tests, touch approval gate. Recorded corpus pending. [Policy](agentic-mode/brain/consent_gate.py#L611) · [HMAC](agentic-mode/brain/bus.py#L304) |
| R3 | 25/5 phase logic and count, notification summary WAV, ear gestures and settings. [Timer](firmware/src/apps/builtin_pages.cpp#L678) · [Summary](agentic-mode/brain/bus.py#L288) |
| R4 | Owner/admin login, lower-role 403, HTTP 429, scrypt, masked credentials and audit. The owner inherits audit access. [RBAC](agentic-mode/brain/auth_rbac.py#L66) · [Audit endpoint](agentic-mode/brain/main.py#L333) |
| R5 | Live EN/TE/HI UI and replayable onboarding, verified 360 px width. English badges and local Telugu TTS fallback are open. [Languages](agentic-mode/desktop-ui/i18n.js#L11) · [Tour](agentic-mode/desktop-ui/app.js#L1132) |
| NFR | Startup, measured coverage above 60%, passing Brain integration paths, documented suite failures. [Setup](start_lobo.sh) · [Tests](run_tests.sh) · [Evidence](EVIDENCE.md) |
