# LOBO Phase-2 Evidence — HWA26-V746

**Run date** · 20 December 2026  
**Scope** · The extracted portable source, an isolated copy of the Brain for HTTP and browser evidence, Playwright Chrome, and compile-only PlatformIO.

The benchmark OS adapters were stubbed. Browser fixtures use fictional accounts, notifications and consent requests. The source archive has a fresh Git history as authorized. Video timestamps are placeholders for the separately supplied demo.

## Requirement-to-proof matrix

| Req ID | Rubric Criterion | Implementation (file:line) | Automated Test / Benchmark Proof | Screenshot | Demo Video Timestamp |
|---|---|---|---|---|---|
| **R1.1** | ESP32-S3 touch or wake streams microphone audio over Wi-Fi | [`agentic-mode/esp32-firmware/src/main.cpp:593`](agentic-mode/esp32-firmware/src/main.cpp#L593)<br>[`agentic-mode/esp32-firmware/src/main.cpp:733`](agentic-mode/esp32-firmware/src/main.cpp#L733)<br>[`agentic-mode/brain/bus.py:1200`](agentic-mode/brain/bus.py#L1200)<br>[`agentic-mode/brain/main.py:1393`](agentic-mode/brain/main.py#L1393) | Compiled with example firmware config. UDP discovery and PB audio/frame software tests passed. Physical capture and speaker round trip pending. | `01_desktop_agentic_en.png` | [Demo: MM:SS — fill from final video] |
| **R1.2** | Speech to spoken reply under 4 s for at least 8 of 10 questions | [`tools/bench_voice_latency.py:64`](tools/bench_voice_latency.py#L64)<br>[`agentic-mode/brain/main.py:1393`](agentic-mode/brain/main.py#L1393) | 10/10 to first synthesized audio, 8/10 for full synthesis. Synthetic Kokoro input, local router and safe OS stubs. Wi-Fi transport and audible playback excluded. | `10_nfr_tests_coverage.png` | [Demo: MM:SS — fill from final video] |
| **R1.3** | Listening, thinking and speaking at ≥30 fps on TFT and UI | [`agentic-mode/esp32-firmware/src/main.cpp:188`](agentic-mode/esp32-firmware/src/main.cpp#L188)<br>[`agentic-mode/esp32-firmware/src/display_ui.cpp:547`](agentic-mode/esp32-firmware/src/display_ui.cpp#L547)<br>[`agentic-mode/desktop-ui/app.js:449`](agentic-mode/desktop-ui/app.js#L449) | Headless Chromium canvas fps with real render loop and injected BrainBus states: Listening 60.0 / Thinking 60.0 / Speaking 60.0. TFT uses a 33 ms minimum draw interval. Physical display rate pending. | `01_desktop_agentic_en.png` | [Demo: MM:SS — fill from final video] |
| **R1.4** | Automatically recover a dropped connection in <10 s | [`agentic-mode/esp32-firmware/src/main.cpp:349`](agentic-mode/esp32-firmware/src/main.cpp#L349)<br>[`agentic-mode/esp32-firmware/src/main.cpp:714`](agentic-mode/esp32-firmware/src/main.cpp#L714)<br>[`agentic-mode/tests/test_phase2_bridge.py:53`](agentic-mode/tests/test_phase2_bridge.py#L53) | Brain client reconnect integration test passed. Firmware WebSocket retry and UDP discovery are 2 s intervals. Physical reconnect elapsed time pending. Separate ecosystem fallback test failed. | `01_desktop_agentic_en.png` | [Demo: MM:SS — fill from final video] |
| **R2.1** | Host daemon restricts open app, timer, reminder, music and screen lock | [`agentic-mode/brain/consent_gate.py:611`](agentic-mode/brain/consent_gate.py#L611)<br>[`agentic-mode/brain/consent_gate.py:677`](agentic-mode/brain/consent_gate.py#L677)<br>[`agentic-mode/brain/consent_gate.py:964`](agentic-mode/brain/consent_gate.py#L964) | Strict policy covers these five actions plus a separate consent path for risky actions. Policy/audit integration passed. Privileged roles require explicit strict-policy configuration. | `02_r2_security_hmac_2fa.png` | [Demo: MM:SS — fill from final video] |
| **R2.2** | HMAC-SHA256 on every command, reject unsigned and replayed commands | [`agentic-mode/brain/bus.py:50`](agentic-mode/brain/bus.py#L50)<br>[`agentic-mode/brain/bus.py:304`](agentic-mode/brain/bus.py#L304)<br>[`agentic-mode/brain/bus.py:759`](agentic-mode/brain/bus.py#L759)<br>[`agentic-mode/tests/test_phase2_hardening.py:382`](agentic-mode/tests/test_phase2_hardening.py#L382) | Strict JSON WS integration rejected an unsigned text command and a repeated nonce. Verification applies to four command message types with the shared secret and strict flag enabled. | `02_r2_security_hmac_2fa.png` | [Demo: MM:SS — fill from final video] |
| **R2.3** | Shutdown and delete require touch-ear confirmation | [`agentic-mode/brain/consent_gate.py:614`](agentic-mode/brain/consent_gate.py#L614)<br>[`agentic-mode/brain/consent_gate.py:1093`](agentic-mode/brain/consent_gate.py#L1093)<br>[`agentic-mode/brain/consent_gate.py:1240`](agentic-mode/brain/consent_gate.py#L1240)<br>[`agentic-mode/esp32-firmware/src/security_2fa.cpp:70`](agentic-mode/esp32-firmware/src/security_2fa.cpp#L70) | Signed-ear and unsigned UI approval test passed. Isolated live dry-run shutdown displayed the challenge and expired. Physical tap awaits hardware validation. | `02_r2_security_hmac_2fa.png`<br>`04_r4_rbac_audit_admin.png` | [Demo: MM:SS — fill from final video] |
| **R2.4** | At least 85% intent accuracy on 40 recorded voice commands | [`tools/bench_intent_40.py:31`](tools/bench_intent_40.py#L31)<br>[`tools/bench_intent_40.py:96`](tools/bench_intent_40.py#L96) | 36/40 (90.0%) on synthetic Kokoro audio with real Whisper and stubbed OS effects. Recorded human voice corpus is pending. | `10_nfr_tests_coverage.png` | [Demo: MM:SS — fill from final video] |
| **R3.1** | 25/5 Pomodoro with break reminders and session count | [`firmware/src/apps/builtin_pages.cpp:664`](firmware/src/apps/builtin_pages.cpp#L664)<br>[`firmware/src/apps/builtin_pages.cpp:678`](firmware/src/apps/builtin_pages.cpp#L678)<br>[`apps/companion/src/store/usePetBotStore.ts:3065`](apps/companion/src/store/usePetBotStore.ts#L3065)<br>[`apps/companion/src/store/usePetBotStore.ts:3136`](apps/companion/src/store/usePetBotStore.ts#L3136) | Companion focus timer shown from live simulator. Firmware phase/chime and elapsed-time model checks passed in builtin-pages.test.ts. Physical alarm playback pending. | `03_r3_focus_pomodoro_notifs.png` | [Demo: MM:SS — fill from final video] |
| **R3.2** | Summarize desktop notifications and read the result aloud | [`agentic-mode/dynamic-island/main.py:942`](agentic-mode/dynamic-island/main.py#L942)<br>[`agentic-mode/brain/bus.py:288`](agentic-mode/brain/bus.py#L288)<br>[`services/pc-voice-brain/brain_router.py:522`](services/pc-voice-brain/brain_router.py#L522)<br>[`agentic-mode/brain/main.py:743`](agentic-mode/brain/main.py#L743) | Live Brain summarized fictional notifications submitted over WebSocket. English TTS returned a valid WAV. Real Windows capture and audible playback pending. | `03_r3_focus_pomodoro_notifs.png` | [Demo: MM:SS — fill from final video] |
| **R3.3** | At least three distinct touch-ear reactions | [`agentic-mode/esp32-firmware/src/main.cpp:593`](agentic-mode/esp32-firmware/src/main.cpp#L593)<br>[`agentic-mode/esp32-firmware/src/main.cpp:605`](agentic-mode/esp32-firmware/src/main.cpp#L605)<br>[`agentic-mode/esp32-firmware/src/main.cpp:618`](agentic-mode/esp32-firmware/src/main.cpp#L618)<br>[`agentic-mode/brain/bus.py:909`](agentic-mode/brain/bus.py#L909) | Source assigns left tap to toggle talk, right hold/release to talk and right tap to happy chirp. Live screen shows ear controls. Physical reactions pending. | `01_desktop_agentic_en.png` | [Demo: MM:SS — fill from final video] |
| **R3.4** | Settings change voice, language and reminders | [`agentic-mode/desktop-ui/index.html:796`](agentic-mode/desktop-ui/index.html#L796)<br>[`agentic-mode/desktop-ui/index.html:837`](agentic-mode/desktop-ui/index.html#L837)<br>[`agentic-mode/desktop-ui/app.js:1031`](agentic-mode/desktop-ui/app.js#L1031)<br>[`agentic-mode/brain/provider_manager.py:570`](agentic-mode/brain/provider_manager.py#L570) | Live settings UI and language switch captured. HTTP settings integration passed. English and Hindi speech WAVs generated. | `05_r4_settings_masked_keys.png`<br>`06_r5_telugu_ui.png`<br>`07_r5_hindi_ui.png` | [Demo: MM:SS — fill from final video] |
| **R4.1** | Owner and admin login, wrong role gets HTTP 403 | [`agentic-mode/brain/main.py:189`](agentic-mode/brain/main.py#L189)<br>[`agentic-mode/brain/main.py:637`](agentic-mode/brain/main.py#L637)<br>[`agentic-mode/brain/auth_rbac.py:66`](agentic-mode/brain/auth_rbac.py#L66) | Live login HTTP 200 for owner and admin. Authenticated user gets 403 on /audit. Source gives owner at least admin privileges. | `04_r4_rbac_audit_admin.png` | [Demo: MM:SS — fill from final video] |
| **R4.2** | Validate inputs, rate-limit main endpoints to 429 and stay running | [`agentic-mode/brain/main.py:140`](agentic-mode/brain/main.py#L140)<br>[`agentic-mode/brain/main.py:235`](agentic-mode/brain/main.py#L235)<br>[`agentic-mode/brain/auth_rbac.py:160`](agentic-mode/brain/auth_rbac.py#L160)<br>[`agentic-mode/tests/test_phase2_hardening.py:201`](agentic-mode/tests/test_phase2_hardening.py#L201) | Live malformed JSON returned 400. The /auth/status burst returned 429 with Retry-After. Valid application endpoints continued responding. | `04_r4_rbac_audit_admin.png` | [Demo: MM:SS — fill from final video] |
| **R4.3** | Hashed passwords, env-only secrets, no API or log leaks | [`agentic-mode/brain/auth_rbac.py:73`](agentic-mode/brain/auth_rbac.py#L73)<br>[`agentic-mode/brain/auth_rbac.py:120`](agentic-mode/brain/auth_rbac.py#L120)<br>[`agentic-mode/brain/provider_manager.py:429`](agentic-mode/brain/provider_manager.py#L429)<br>[`agentic-mode/brain/main.py:381`](agentic-mode/brain/main.py#L381) | Scrypt and redaction tests passed. Settings live capture uses a masked disposable fixture. Provider credentials are loaded from local environment settings. Audit scope covers inspected outputs and shipped files. | `05_r4_settings_masked_keys.png` | [Demo: MM:SS — fill from final video] |
| **R4.4** | Record user, timestamp and action in admin-only audit log | [`agentic-mode/brain/consent_gate.py:792`](agentic-mode/brain/consent_gate.py#L792)<br>[`agentic-mode/brain/consent_gate.py:826`](agentic-mode/brain/consent_gate.py#L826)<br>[`agentic-mode/brain/main.py:333`](agentic-mode/brain/main.py#L333) | Live audit returned user, time and action columns. Admin and owner can both read it and user receives 403. Timeout events record system as actor. | `04_r4_rbac_audit_admin.png` | [Demo: MM:SS — fill from final video] |
| **R5.1** | English, Telugu and Hindi UI switch, zero hardcoded English on main screens | [`agentic-mode/desktop-ui/index.html:68`](agentic-mode/desktop-ui/index.html#L68)<br>[`agentic-mode/desktop-ui/i18n.js:203`](agentic-mode/desktop-ui/i18n.js#L203)<br>[`agentic-mode/desktop-ui/i18n.js:383`](agentic-mode/desktop-ui/i18n.js#L383)<br>[`agentic-mode/desktop-ui/app.js:1070`](agentic-mode/desktop-ui/app.js#L1070) | Browser switched between en, te and hi without reload. English badges including 60 FPS RIG remain in translated views. | `01_desktop_agentic_en.png`<br>`06_r5_telugu_ui.png`<br>`07_r5_hindi_ui.png` | [Demo: MM:SS — fill from final video] |
| **R5.2** | Read key results aloud in the selected language | [`agentic-mode/desktop-ui/i18n.js:11`](agentic-mode/desktop-ui/i18n.js#L11)<br>[`agentic-mode/brain/tts_kokoro.py:168`](agentic-mode/brain/tts_kokoro.py#L168)<br>[`agentic-mode/brain/tts_multi.py:100`](agentic-mode/brain/tts_multi.py#L100)<br>[`agentic-mode/brain/main.py:743`](agentic-mode/brain/main.py#L743) | English and Hindi returned valid WAVs with their selected Kokoro voices. Telugu request produced a valid English-fallback WAV. Native Telugu readout remains unverified. | `05_r4_settings_masked_keys.png`<br>`06_r5_telugu_ui.png`<br>`07_r5_hindi_ui.png` | [Demo: MM:SS — fill from final video] |
| **R5.3** | 360 px layout with zero horizontal overflow and accessibility ≥90 | [`agentic-mode/desktop-ui/index.html:5`](agentic-mode/desktop-ui/index.html#L5)<br>[`agentic-mode/desktop-ui/styles.css:263`](agentic-mode/desktop-ui/styles.css#L263)<br>[`agentic-mode/desktop-ui/styles.css:1634`](agentic-mode/desktop-ui/styles.css#L1634) | Playwright measured 360 px viewport and 360 px document/body width on all five main tabs. Lighthouse mobile accessibility 96/100 at 360 px. | `08_r5_mobile_360px.png` | [Demo: MM:SS — fill from final video] |
| **R5.4** | Replayable first-run tour of at most five steps | [`agentic-mode/desktop-ui/index.html:910`](agentic-mode/desktop-ui/index.html#L910)<br>[`agentic-mode/desktop-ui/app.js:1132`](agentic-mode/desktop-ui/app.js#L1132)<br>[`agentic-mode/desktop-ui/app.js:2199`](agentic-mode/desktop-ui/app.js#L2199)<br>[`agentic-mode/desktop-ui/app.js:2625`](agentic-mode/desktop-ui/app.js#L2625) | Playwright opened a fresh browser context, clicked through all four steps and confirmed Replay Tour returns to step 1. | `09_r5_onboarding_tour.png` | [Demo: MM:SS — fill from final video] |
| **NFR.1** | Under 4 s voice response and 30+ fps face | [`tools/bench_voice_latency.py:64`](tools/bench_voice_latency.py#L64)<br>[`agentic-mode/desktop-ui/app.js:449`](agentic-mode/desktop-ui/app.js#L449)<br>[`agentic-mode/esp32-firmware/src/display_ui.cpp:547`](agentic-mode/esp32-firmware/src/display_ui.cpp#L547) | 10/10 to first generated audio and 60.0 fps measured on the idle browser canvas. Live hardware voice/TFT timing pending. | `01_desktop_agentic_en.png`<br>`10_nfr_tests_coverage.png` | [Demo: MM:SS — fill from final video] |
| **NFR.2** | At least 60% backend coverage and a one-command test run | [`run_tests.sh:1`](run_tests.sh#L1)<br>[`agentic-mode/tests/test_phase2_hardening.py:201`](agentic-mode/tests/test_phase2_hardening.py#L201) | pytest measured 64% line coverage for agentic-mode/brain. 54 passed and 1 failed in 25.98s. One Hermes tool-profile assertion remains failing. | `10_nfr_tests_coverage.png` | [Demo: MM:SS — fill from final video] |
| **NFR.3** | At least one integration or end-to-end main user flow | [`agentic-mode/tests/test_phase1.py:234`](agentic-mode/tests/test_phase1.py#L234)<br>[`agentic-mode/tests/test_phase2_bridge.py:53`](agentic-mode/tests/test_phase2_bridge.py#L53)<br>[`agentic-mode/tests/test_phase2_hardening.py:201`](agentic-mode/tests/test_phase2_hardening.py#L201) | BrainBus consent and desktop reconnect integration tests passed. Separate Node ecosystem E2E run reported 6 passed and 1 failed. | `02_r2_security_hmac_2fa.png`<br>`04_r4_rbac_audit_admin.png`<br>`10_nfr_tests_coverage.png` | [Demo: MM:SS — fill from final video] |
| **NFR.4** | One-command setup plus run steps, env variables and architecture | [`start_lobo.sh:1`](start_lobo.sh#L1)<br>[`README.md:1`](README.md#L1)<br>[`agentic-mode/.env.example:1`](agentic-mode/.env.example#L1)<br>[`agentic-mode/brain/main.py:1482`](agentic-mode/brain/main.py#L1482) | Repo-root launcher creates the Python environment and reads local configuration. A provisioned-interpreter smoke test served the UI with HTTP 200. Both ESP32 targets compiled. | `01_desktop_agentic_en.png`<br>`10_nfr_tests_coverage.png` | [Demo: MM:SS — fill from final video] |

## Raw pytest excerpt

Command `./run_tests.sh --color=no`, with the provisioned Python 3.12 interpreter. All 55 Agentic tests were collected.

```text
Name                            Stmts   Miss  Cover
---------------------------------------------------
brain/__init__.py                   0      0   100%
brain/auth_rbac.py                299     71    76%
brain/automation_scheduler.py     252     86    66%
brain/bus.py                      795    357    55%
brain/config.py                   122     20    84%
brain/consent_gate.py             508    162    68%
brain/data_store.py               211     26    88%
brain/desktop_tools.py            391    206    47%
brain/hermes_agent.py             738    268    64%
brain/main.py                     969    345    64%
brain/pb_protocol.py              305     93    70%
brain/provider_manager.py         336     86    74%
brain/sd_manager.py               136     42    69%
brain/stt_whisper.py              353    166    53%
brain/tts_kokoro.py               273     81    70%
brain/tts_multi.py                169     35    79%
brain/widget_runtime.py           368    182    51%
brain/widgets_store.py            115     39    66%
---------------------------------------------------
TOTAL                            6340   2265    64%
FAILED tests/test_phase10_assistant_tools.py::test_dynamic_tool_loading_and_token_reduction
1 failed, 54 passed in 25.98s
```

The failing assertion expects the named process-management tool in the current Hermes profile. Coverage is statement coverage for the full `brain` package (not a percentage of passing tests). `test_consent_gate_and_bus_end_to_end`, `test_brain_client_connector_end_to_end_and_reconnect` and `test_http_auth_settings_masking_limits_and_audit` passed. The separate Node ecosystem run returned 6 passes and 1 failure in heartbeat fallback. The companion suite stopped the workspace-wide Node run after 189 passes and 1 audio-fallback test failure. The targeted emulator built-in-pages run passed 10/10 tests, including Pomodoro phase progression.

## R1 latency summary

```json
{
  "source": "synthetic_kokoro",
  "liveTools": false,
  "total": 10,
  "passedUnder4s": 10,
  "meetsRubric8of10": true,
  "fullSynthesisUnder4s": 8,
  "firstAudioMedianMs": 1432.8,
  "firstAudioMaxMs": 3596.3
}
```

The script times speech-end to generated first audio and separately records when synthesis completes. It excludes reply playback and device transport. Synthetic Kokoro audio was transcribed by Faster-Whisper. In the browser, a `clearRect` count on the actual face canvas observed 60.0 fps while idle. Injected BrainBus render states measured Listening 60.0 / Thinking 60.0 / Speaking 60.0 fps. The compiled TFT loop has a 33 ms draw gate. Hardware TFT throughput and <10 s hardware recovery were not measured.

## R2 intent summary

```json
{
  "source": "synthetic_kokoro",
  "total": 40,
  "passed": 36,
  "accuracyPct": 90.0,
  "meetsRubric85Pct": true,
  "misses": [
    "c07",
    "c10",
    "c13",
    "c36"
  ]
}
```

Each of 40 synthetic speech inputs was scored against its expected intent plus required argument. The benchmark recorded calls and stubbed desktop actions. No recorded human-voice corpus was present in the extracted repository.

## R4 live HTTP evidence

- Login 200 for owner and admin · audit owner 200, admin 200, user 403 · malformed JSON 400 · rate limit 429.
- Incomplete custom-provider settings without a model returned HTTP 400 after validation was added.
- Public settings fixture returned masked provider value(s) nvidia ****daa8.
- The challenge was sent by the real ConsentGate to the live UI without an OS execution callback. It expired without approval. The endpoint’s role hierarchy allows admin and owner to read audit entries.
- Credentials are excluded from screenshots, archives and the fresh Git snapshot. The secret audit checks recognized prefixes, known local credential values and HMAC/Wi-Fi assignments.

## R5 responsive, accessibility and language evidence

```json
{
  "AGENTIC": {
    "viewport_px": 360,
    "document_px": 360,
    "body_px": 360
  },
  "WIDGETS": {
    "viewport_px": 360,
    "document_px": 360,
    "body_px": 360
  },
  "ISLAND": {
    "viewport_px": 360,
    "document_px": 360,
    "body_px": 360
  },
  "SD": {
    "viewport_px": 360,
    "document_px": 360,
    "body_px": 360
  },
  "SETTINGS": {
    "viewport_px": 360,
    "document_px": 360,
    "body_px": 360
  }
}
```

- Lighthouse 13.9.1 mobile accessibility at 360 px — **96/100**. Color contrast was the failed weighted accessibility audit.
- First-run tour advanced through four steps. Replay returned to step 1.
- Telugu and Hindi switched without a page reload. The visible English FPS badge confirms an untranslated label remains.
- English request resolved to `en-us` with `af_heart`. Hindi resolved to `hi` with `hf_alpha`. Telugu resolved to `en-us` with `af_heart`. Each successful preview returned a RIFF/WAVE response. The Telugu result used the English fallback.

## Compile and syntax excerpts

```text
RAM:   [==        ]  15.9% (used 51964 bytes from 327680 bytes)
Flash: [==        ]  23.5% (used 984813 bytes from 4194304 bytes)
========================= [SUCCESS] Took 10.87 seconds =========================
```

The Agentic compile used the example configuration. The ecosystem firmware also compiled ([SUCCESS] Took 35.18 seconds). Both runs were compile-only. The launcher served the Brain UI with HTTP 200 using a provisioned Python 3.12 interpreter. `node -c` passed on the three desktop UI JavaScript files and both JavaScript files in the Android web bundle. `pnpm build` completed 16/16 tasks across the Node workspace.
