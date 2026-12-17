# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- **Opt-in usage snapshot file.** Set `usage_snapshot_path` and the app writes whole-percent usage readings (plus a summary line like `5h 12% · 7d 42%`) to that JSON file after every successful update, so tools such as a Claude session can show usage before and after a task without the token. Off by default; the file never holds the token, account details, or the raw API response.

[Show all code changes](https://github.com/lawyerplayingaround/usage-monitor-for-claude-mac/compare/v1.20.0-fork.6...HEAD)

## [1.20.0-fork.6] - 2026-07-27

### Fixed

- **Windows popup footer no longer clipped on mixed-DPI multi-monitor setups.** With monitors on different display scales, the WebView viewport comes out shorter than the window, hiding the refresh button and version line at the bottom. The popup now measures the viewport while still invisible and grows the window by the shortfall before showing itself (restores a fix from the 1.15 fork that was lost in the v1.20.0 merge).

[Show all code changes](https://github.com/lawyerplayingaround/usage-monitor-for-claude-mac/compare/v1.20.0-fork.5...v1.20.0-fork.6)

## [1.20.0-fork.5] - 2026-07-24

### Added

- **Credentials file fallback on macOS.** The monitor now reads the Claude Code token from the Keychain first and falls back to `~/.claude/.credentials.json`, so it keeps working when Claude Code is switched to file-based credential storage. A new README troubleshooting section explains the frequent-login mechanics on macOS and the storage trade-off.

### Fixed

- **Menu choices on macOS now truly apply immediately.** Picking an Icon style, a Language, the Fable toggle, or Restart previously only took effect after one more click on the menu-bar icon - the app now restarts itself the moment the choice is made.
- **Double-click opens Claude Desktop again on macOS.** Newer macOS releases stopped counting status-item double-clicks, so the app never saw them; clicks are now timed by the app itself. A double-click also brings an already-running, minimized Claude Desktop back to the front instead of doing nothing.
- **Double-click works on Windows without any configuration.** The "Double-click opens Claude Desktop" toggle now drives the Windows tray as well; a configured `on_double_click_command` still takes precedence.
- **The "Icon style" submenu and the double-click toggle are back in the Windows menu** (they had disappeared in the v1.20.0 merge).
- **Windows popup footer no longer cut off.** The refresh button and version line could be clipped below the window's bottom edge; the popup now re-measures its height after the first layout.

[Show all code changes](https://github.com/lawyerplayingaround/usage-monitor-for-claude-mac/compare/v1.20.0-fork.4...v1.20.0-fork.5)

## [1.20.0-fork.4] - 2026-07-20

### Added

- **"Show Fable usage separately" menu toggle.** With Fable moving to credit-based usage, its weekly limit bar can now be hidden from the popup, tooltip, and alerts via the right-click menu (on by default; applies after the automatic restart).

### Fixed

- **Menu choices on macOS apply immediately.** Picking an Icon style, a Language, or any other restart-applied preference previously left the app frozen on the old state until the next click on the menu-bar icon - the restart now happens the moment the choice is made.

[Show all code changes](https://github.com/lawyerplayingaround/usage-monitor-for-claude-mac/compare/v1.20.0-fork.3...v1.20.0-fork.4)

## [1.20.0-fork.3] - 2026-07-19

### Changed

- **The Windows and macOS forks are now one project.** Each release ships the Windows portable EXE and the macOS app, built from this single source tree (the Windows EXE by a public GitHub Actions workflow); versions drop the platform token (`-fork.N` instead of `-fork.win.N` / `-fork.mac.N`). The former Windows fork repository is archived and points here.
- **Windows catches up to upstream v1.20.0 in one jump.** Windows builds from this tree include everything from upstream 1.16.0-1.20.0 (previously the Windows fork was based on 1.15.1) plus the fork's Language submenu and "Log in to Claude Code" menu item.
- **The custom app icon** from the former Windows fork now lives in this tree (`icons/`). The optional Windows installer is retired - the fork returns to upstream's portable, zero-config distribution.

[Show all code changes](https://github.com/lawyerplayingaround/usage-monitor-for-claude-mac/compare/v1.20.0-fork.mac.2...v1.20.0-fork.3)

## [1.20.0-fork.mac.2] - 2026-07-19

### Added

- **"Log in to Claude Code" menu item (macOS).** One click opens Terminal running `claude auth login`, which itself opens the browser window for the OAuth approval - so recovering from a logged-out or expired session no longer requires finding the right command. The item is always available, especially when the app shows an authentication error.
- **Language submenu (macOS).** The right-click menu now offers all 13 UI languages by their native names, plus "System default". The choice is stored in the standard preferences domain, outranks the `language` setting from `usage-monitor-settings.json`, and the app restarts itself to apply it.

[Show all code changes](https://github.com/lawyerplayingaround/usage-monitor-for-claude-mac/compare/v1.20.0-fork.mac.1...v1.20.0-fork.mac.2)

## [1.20.0-fork.mac.1] - 2026-07-19

### Changed

- **Merged upstream v1.20.0.** Everything from upstream releases 1.16.0 through 1.20.0 - the sections below - is now included in the fork: per-model weekly limit bars, extra usage amounts in your billing currency, reset times that follow your clock format, pace markers and a warning fill on the tray icon bars, hour dividers on the session bar, multi-account support via `--config-dir`, the `cli_command` setting for installs the app cannot see (such as WSL), the app logo on notifications, the `notify_claude_update` setting, and all of upstream's fixes.
- **Not yet on macOS:** upstream's pinned popup - including moving it while pinned and the compact `compact_hide` view - is currently available on Windows only; the macOS popup does not implement pinning yet.
- **Clock format works on macOS too.** Upstream's new reset-time formatting detects the Windows clock setting; the fork extends it with a native macOS implementation, so reset times follow your system's 24-hour or 12-hour format on both platforms (override with the `time_format` setting).
- **Refresh button retained.** The fork's manual refresh button in the popup carries over unchanged and now works alongside upstream's immediate refresh on account switch - both force a prompt update instead of waiting for the next poll.

[Show all code changes](https://github.com/lawyerplayingaround/usage-monitor-for-claude-mac/compare/v1.15.1-fork.mac.5...v1.20.0-fork.mac.1)

## [1.20.0] - 2026-07-17

### Added

- [Multi-account support](https://github.com/jens-duttke/usage-monitor-for-claude/discussions/23) - launch additional instances with `--config-dir="<path>"` to monitor a second Claude account side by side; each instance reads its own credentials and settings, gets its own tray tooltip prefix and autostart entry, and keeps its `--config-dir` across restarts (thanks to [@hybrid2102](https://github.com/hybrid2102) for the contribution)
- [Custom CLI command](https://github.com/jens-duttke/usage-monitor-for-claude/issues/65) - set `cli_command` (e.g. `{"WSL": ["wsl", "/home/<user>/.local/bin/claude"]}`) to list the Claude Code version of an install the app cannot detect on its own, such as one running inside WSL, alongside the native CLI and the IDE extensions

### Changed

- When a custom config directory is in effect (`--config-dir` or `CLAUDE_CONFIG_DIR`), a `usage-monitor-settings.json` in that directory now takes priority over the one next to the EXE, so each instance can have its own settings

### Fixed

- Closing a pinned popup no longer keeps its system-wide input hooks installed - previously every pin-and-close cycle left another set of hooks behind, gradually adding input lag machine-wide until the app was restarted
- The popup no longer stays invisible (and permanently refuses to open again until restart) when its rendered content happens to be exactly 400 pixels tall
- Starting the app while another instance runs with different rights (e.g. one of them "as administrator") now shows the usual "already running" dialog instead of silently starting a second instance with a second tray icon and doubled API polling
- Answering "Yes" in the "already running" dialog now verifies that the old instance is really gone before starting - if it could not be terminated (for example because it runs with administrator rights), an error message appears instead of both instances silently running side by side
- An account switch is no longer missed for the rest of the session when the profile request fails once around the switch - previously that also suppressed the "account switched" notification and could fire a false "quota reset" notification and reset command instead
- Opening the popup roughly 3 to 5 minutes before a quota reset no longer delays the reset-confirming poll - the tray and the "quota reset" notification/command now react a few seconds after the reset instead of up to two minutes late
- On Chinese, Hindi, and Indonesian Windows systems the app now starts in the system language instead of silently falling back to English (the shipped zh-CN, zh-TW, hi, and id translations were never picked up by the automatic language detection)
- A credentials file with an unexpected structure (e.g. `claudeAiOauth` left empty by a logout, or a file rewritten by another tool) no longer crashes the app and kills polling until restart - it is treated as "no token available right now"
- A profile response with an empty account or organization section no longer crashes the poll loop or the popup
- Configuring `tooltip_fields` or `icon_fields` with a response key that is not a quota field (e.g. `limits`) no longer freezes the tray on stale data - the entry is skipped in the tooltip and rendered as 0% in the icon
- An IDE extensions folder that exists but cannot be read (permission denied, broken junction) no longer breaks the popup or its live updates - the folder is skipped in the Claude Code version list
- Confirming the "already running" dialog after the old instance already exited on its own can no longer terminate an unrelated process that happened to receive the same process ID
- A settings file saved as UTF-8 with BOM (the default of older PowerShell and Notepad versions) is now accepted instead of being rejected with an "Invalid JSON" error that discarded all settings
- Notifications deferred while you were away can no longer stay stuck in the queue for hours (or get lost to a rare crash) when you return at just the wrong moment - they now appear promptly once you are back
- Setting an event command to an empty string (`"on_double_click_command": ""`) now disables it like `[]` does - previously it still activated the double-click machinery, delaying every single click by the double-click interval and launching an empty shell on double-click
- Two quotas resetting at the same time (e.g. a weekly window together with its per-model limit) now produce a single "quota reset" notification instead of identical back-to-back toasts
- When the retry after an expired-token refresh is answered with a rate limit (HTTP 429), the app now honors the server's requested wait time and shows the rate-limit state instead of keeping the credentials-error icon and re-polling the already limited endpoint too early
- Setting the system clock backwards (manual correction, time sync, resuming a virtual machine snapshot) no longer freezes the tray on stale data for the duration of the jump - polling re-anchors to the new clock right away
- A pinned popup no longer stops receiving live updates after a single transient failure (it could previously show stale bars for days with only the clock still ticking) - a failed update is retried on the next tick
- The tray icon no longer permanently stops following light/dark theme switches after a single failed re-render (e.g. during an Explorer restart)
- Two content-height changes arriving in quick succession (e.g. toggling the compact view right as a data update lands) can no longer leave the popup clipped or oversized until the next content change
- When the set of quota bars changes while the popup is open but their number stays the same (e.g. an account switch between two plans), the bars now rebuild with the correct labels instead of showing the new values under the old quota names
- The tray icon shows "99" instead of a clipped, three-digit "100" while utilization is between 99.5% and 100% - "100" stays reserved for the actually-exhausted state
- A tray bar in `overage` mode no longer flips to a plain utilization fill in the short window between a quota reset and the confirming poll - it keeps its overage reading (empty while within budget)
- A `currency_symbol` override that happens to match the system's currency symbol now works - previously it was silently ignored and the billing currency reported by the API won; an empty override now consistently means "no symbol"
- On a weekly usage bar spanning a daylight-saving changeover, the day dividers after the changeover now stay on the actual local midnights instead of drifting by one hour
- The `--verbose` diagnostics now redact the Windows username from paths reliably - previously a differently-cased path (e.g. a lowercase `CLAUDE_CONFIG_DIR`) slipped through unredacted, and a neighboring user profile could be partially mangled
- On Windows 10 versions older than 1703 the app no longer dies at startup with an unhandled error dialog - it now starts with the legacy DPI behavior instead
- The popup's time marker and day dividers no longer shift by one pixel (with a visible slide animation on the marker) after the first live data update
- [Notification icon](https://github.com/jens-duttke/usage-monitor-for-claude/issues/67) - alerts and reset notifications now show the app logo instead of the current tray icon, so the icon no longer says "you have nothing left" when a limit was just reset or is only partway used

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/compare/v1.19.0...v1.20.0)

## [1.19.0] - 2026-07-14

### Added

- New `on_double_click_command` event - run a custom command when you double-click the tray icon, while a single click still opens the usage popup. Handy for launching a companion tool like [Agent Monitor for Claude](https://github.com/jens-duttke/agent-monitor-for-claude) straight from the tray. Since a double-click is a user-driven action, a command that fails (non-zero exit code) shows its error output in a dialog instead of failing silently
- [Turn off the Claude update notification](https://github.com/jens-duttke/usage-monitor-for-claude/issues/64) - set the new `notify_claude_update` setting to `false` to stop the notification shown when a background token refresh installs a new Claude CLI version

### Changed

- The **Test event commands** menu now prints each command's exit code, stdout, and stderr once it finishes (visible when running from source or with `--verbose`), and pops up an error dialog with stderr when a command exits with a non-zero code, so a command that silently does nothing - a wrong path, for example - is easy to diagnose
- Switching your Claude account now updates the tray icon and popup right away instead of at the next poll (previously up to several minutes, and slower still when the old token had already been rejected and triggered a background `claude update`) - the new account's usage loads as soon as the credentials change
- After your access token expires and gets refreshed, the app now recovers usage and account info as soon as the new token appears, instead of waiting for the next poll or needing a restart

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/compare/v1.18.1...v1.19.0)

## [1.18.1] - 2026-07-09

### Fixed

- Usage again refreshes promptly right after a session limit resets when the detail popup was opened, or you returned from idle, shortly before the reset - such a fetch no longer delays the reset-confirming poll by up to a full update interval, so the tray and popup stop showing the exhausted state late

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/compare/v1.18.0...v1.18.1)

## [1.18.0] - 2026-07-02

### Added

- Per-model weekly limits (for example a Fable limit) now appear as their own usage bar, tooltip entry, and alert - Claude's newer usage data reports model-scoped limits in a format the app did not read before, so such a limit would otherwise stay invisible until it blocked you
- Extra usage amounts now show in the account's actual billing currency and precision - Claude's usage data now reports the currency and decimal places, so the amount no longer guesses the symbol from the Windows locale and stays correct even when the billing currency differs from the system's

### Fixed

- Usage now refreshes right after a session limit resets instead of up to a few minutes late - the poll that confirms the reset is timed to land just after it, so the tray icon and popup stop showing the old, exhausted state
- The reset time no longer vanishes from the popup during the last minute before a reset - it now shows a "Reset imminent" note (matching Claude's own usage screen) instead of leaving the line blank

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/compare/v1.17.0...v1.18.0)

## [1.17.0] - 2026-06-27

### Added

- The detail popup can now be pinned open and moved while pinned, so usage details stay visible during long Claude Code sessions (thanks to [@nmxi](https://github.com/nmxi) for the contribution)
- [New `compact_hide` setting](https://github.com/jens-duttke/usage-monitor-for-claude/issues/55) shrinks the pinned popup to a compact view by hiding chosen sections (account, extra usage, Claude Code versions, status footer) and individual usage bars while it is pinned, so you can keep just the bars you care about on screen; when only the usage bars remain, the "Usage" heading is dropped as well
- Reset times now follow your Windows clock format automatically, showing 24-hour (14:30) or 12-hour (2:30 PM) without any setup; override with the `time_format` setting (thanks to [@rohitjalan142](https://github.com/rohitjalan142) for the contribution)

### Fixed

- [The status footer no longer cuts off text in several languages](https://github.com/jens-duttke/usage-monitor-for-claude/issues/53) - the "next update" line was too long to fit the popup width in Spanish, French, Italian, Portuguese, Ukrainian, and Indonesian and got truncated; the affected phrases are now shorter so the full status fits on one line, and a long error message now shows in full on hover

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/compare/v1.16.0...v1.17.0)

## [1.16.0] - 2026-06-13

### Added

- Tray icon bars now mirror the detail popup's pace cues: each bar in `utilization` mode shows a thin marker at the elapsed-time position of the quota period, and the bar fill turns red once usage moves ahead of the elapsed time (or reaches 100%), so you can tell at a glance whether you are ahead of or behind the clock without opening the popup. A new `fg_warn` color in the `icon_light`/`icon_dark` settings controls the warning fill (thanks to [@timyjsong](https://github.com/timyjsong) for the contribution)
- The five-hour session bar in the detail popup is now subdivided into five equal hour sections by subtle dividers, matching the day dividers on the weekly bars, so you can gauge your position within the session window at a glance (thanks to [@timyjsong](https://github.com/timyjsong) for the contribution)

### Fixed

- [Profile requests no longer ignore the rate-limit backoff](https://github.com/jens-duttke/usage-monitor-for-claude/issues/48) - while the API is returning HTTP 429, opening the popup could keep firing account-profile requests against the already rate-limited endpoint and prolong the backoff; profile fetches now wait out the backoff window like usage fetches do

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/compare/v1.15.1...v1.16.0)

## [1.15.1-fork.mac.5] - 2026-06-01

### Fixed

- **Popup error messages are no longer cut off.** When the status line shows an error (for example a temporary API rate limit), it now wraps to display the full message instead of truncating it next to the version, and hovering reveals the complete text.

### Changed

- **The refresh button now has a short cooldown.** After a manual refresh it briefly greys out (about 15 seconds) so rapid repeat clicks cannot burst-fetch the usage endpoint into a rate limit. The first click is still immediate, and the disabled state is visible rather than a silent dead-click.

[Show all code changes](https://github.com/lawyerplayingaround/usage-monitor-for-claude-mac/compare/v1.15.1-fork.mac.4...v1.15.1-fork.mac.5)

## [1.15.1-fork.mac.4] - 2026-06-01

### Fixed

- **Popup refresh button now actually refreshes.** Clicking it within a couple of minutes of opening the popup did nothing, because the manual refresh was being silenced by the same cooldown that throttles automatic polling. The button now forces an immediate fetch and bypasses that cooldown (the server-side rate-limit backoff is still respected, so it never hammers a throttled API).

[Show all code changes](https://github.com/lawyerplayingaround/usage-monitor-for-claude-mac/compare/v1.15.1-fork.mac.3...v1.15.1-fork.mac.4)

## [1.15.1-fork.mac.3] - 2026-06-01

### Fixed

- **Popup footer no longer truncates.** The status line ("Updated X ago · Next in Ym") was getting cut off on the right next to the version; the countdown wording was shortened ("Next in ...") so the whole line fits.

### Changed

- **macOS autostart item is associated with the app bundle** (`AssociatedBundleIdentifiers`), so macOS can attribute the Login Items entry to the app rather than to a standalone binary. (An unsigned build still shows macOS's "unidentified developer" label and a generic icon there until the app is code-signed.)

[Show all code changes](https://github.com/lawyerplayingaround/usage-monitor-for-claude-mac/compare/v1.15.1-fork.mac.2...v1.15.1-fork.mac.3)

## [1.15.1-fork.mac.2] - 2026-06-01

### Added

- **Refresh button in the popup.** A refresh control next to the "updated ... ago" status forces an immediate usage update on demand, instead of waiting for the next automatic poll. The icon spins while the fetch is in flight.
- **Icon Style submenu (macOS).** The menu-bar right-click menu now offers `Classic` (two bars - session over weekly) and `Compact` (a single session bar with a large percentage), matching the Windows fork. The choice is stored in the standard macOS preferences domain (`com.usage-monitor-for-claude.settings`) and applied on the next launch; Compact stays the default.
- **Double-click toggle (macOS).** "Double-click opens Claude Desktop" can now be turned off from the menu; when disabled, the menu-bar icon is single-click only (it still opens the popup).

### Changed

- **Autostart menu label on macOS** now reads "Open at Login" instead of the Windows-specific "Start with Windows".
- **Snappier menu-bar single-click on macOS.** Clicking the icon now opens the usage popup after a short fixed delay (120 ms, matching the Windows fork) instead of waiting out the full system double-click interval, so the popup feels responsive while double-clicks still open Claude Desktop.

### Fixed

- **Automatic token refresh now works from the `.app` (macOS).** A bundle launched by Finder/launchd inherits a minimal `PATH` that excludes Homebrew, so the app could not find the `claude` CLI and silently failed to refresh an expired token, leaving a stuck "Session expired". CLI discovery now also probes the common install locations (`/opt/homebrew/bin`, `/usr/local/bin`, `~/.local/bin`), so the token refreshes and the popup's CLI version display work from the bundle.

[Show all code changes](https://github.com/lawyerplayingaround/usage-monitor-for-claude-mac/compare/v1.15.1-fork.1...v1.15.1-fork.mac.2)

## [1.15.1-fork.1] - 2026-05-28

> Fork notice: entries below this line are introduced by the `lawyerplayingaround` macOS-port fork. All credit for the original app goes to [@jens-duttke](https://github.com/jens-duttke). The macOS code, build configuration, and macOS-specific test suite were developed with Claude (Anthropic) assistance, then reviewed and tested by the fork maintainer.

### Added

- **macOS port** (Apple Silicon, macOS 11+). The same source tree now builds either `UsageMonitorForClaude.exe` (Windows, unchanged) or `UsageMonitorForClaude.app` (macOS, ~32 MB onedir bundle) depending on the host platform. See [`MAC_PORT.md`](MAC_PORT.md) for the full technical writeup of each module's macOS divergence.
- **Keychain credential read on macOS** ([`api.py`](usage_monitor_for_claude/api.py)). The OAuth token is read from the system Keychain via `/usr/bin/security find-generic-password`, supporting both the legacy service name (`Claude Code-credentials`) and the v2.1.52+ hashed variant (`Claude Code-credentials-<HASH>`) discovered through `security dump-keychain`. The token is cached in memory only - never written to disk, never logged.
- **Menu bar icon on macOS** ([`tray_icon.py`](usage_monitor_for_claude/tray_icon.py), [`_macos_tray.py`](usage_monitor_for_claude/_macos_tray.py)). A minimalist menu-bar glyph: a large session-usage percentage above a single progress bar (the weekly quota is shown in the popup). Rendered with SF Pro Semibold at 2x status-bar thickness and marked as an AppKit template image, so it adapts automatically to light/dark menu bars at retina density. Light/dark detection uses `defaults read -g AppleInterfaceStyle`.
- **Native popup on macOS** ([`_macos_popup.py`](usage_monitor_for_claude/_macos_popup.py), [`popup.py`](usage_monitor_for_claude/popup.py)). The popup is hosted in a native `NSPanel` + `WKWebView` (not pywebview's Cocoa backend) so AppKit's `NSApplication.run()` is owned cleanly by pystray. The upstream `popup.html`/`popup.css`/`popup.js` are reused unchanged - a small `WKUserScript` injected at `documentStart` shims `window.pywebview.api.{close, open_url, report_height}` onto a `WKScriptMessageHandler`. Panel is created at `NSPopUpMenuWindowLevel` with `CanJoinAllSpaces | FullScreenAuxiliary` so it stays visible when another app is in fullscreen mode.
- **Idle and screen-lock detection on macOS** ([`idle.py`](usage_monitor_for_claude/idle.py)). Uses `CGEventSourceSecondsSinceLastEventType` (Quartz) for idle seconds and `CGSessionCopyCurrentDictionary` for screen-lock detection.
- **Autostart via LaunchAgent on macOS** ([`autostart.py`](usage_monitor_for_claude/autostart.py)). Writes `~/Library/LaunchAgents/com.usage-monitor-for-claude.plist` on toggle, deletes it on disable. `launchd` picks the agent up at the next login automatically thanks to `RunAtLoad=true`, so the toggle never has to round-trip through `launchctl bootstrap` (which would also spawn a second instance). `sync_autostart_path` rewrites the plist if the `.app` is dragged to a new location.
- **POSIX single-instance guard on macOS** ([`single_instance.py`](usage_monitor_for_claude/single_instance.py)). Uses `flock` on `~/.usage-monitor-for-claude.lock` (a small file containing only PID + app version - no credentials).
- **Double-click on the menu bar icon launches Claude Desktop** ([`tray_dblclick.py`](usage_monitor_for_claude/tray_dblclick.py), cross-platform). Left single-click opens the usage popup, left double-click launches Claude Desktop via `claude://`, falling back to the `com.anthropic.claudefordesktop` bundle ID, then to `claude.ai` in the default browser. Right-click or Ctrl+click shows the context menu. On macOS the menu would otherwise intercept every click, so `install_macos_dblclick_handler` patches `_update_menu` to detach the menu after each rebuild, swaps the button's target/action for a module-level `_ClickDispatcher` Objective-C class, and re-shows the menu on right-click via `popUpMenuPositioningItem:atLocation:inView:`.
- **Multi-platform build configuration** ([`build.py`](build.py), [`usage_monitor_for_claude.spec`](usage_monitor_for_claude.spec)). The single spec file branches on `sys.platform` to keep build config in one auditable place. macOS produces a `.app` (onedir layout, `target_arch='arm64'`, `LSUIElement=true`, `CFBundleIdentifier='com.usage-monitor-for-claude'`, `LSMinimumSystemVersion='11.0'`) with the version pulled from `__init__.py` at spec parse time.
- **Custom app icon on macOS** ([`usage_monitor_for_claude.icns`](usage_monitor_for_claude.icns)). The `.app` bundle ships with a dedicated icon shown in Finder, the app switcher, and the Dock, instead of the generic Python rocket.
- **macOS-specific tests** ([`tests/test_api.py`](tests/test_api.py), [`tests/test_popup.py`](tests/test_popup.py), [`tests/test_autostart.py`](tests/test_autostart.py), [`tests/test_macos_popup.py`](tests/test_macos_popup.py), [`tests/test_tray_dblclick.py`](tests/test_tray_dblclick.py)). New tests cover Keychain reads (legacy + hashed service names, OS errors, timeouts, malformed JSON, missing OAuth key, and an explicit assertion that the token is never written to disk), the LaunchAgent plist lifecycle (XML parsing, escaping, idempotency, path sync), the popup position math, and the cross-platform click dispatcher.
- **End-to-end macOS smoke test** ([`scripts/mac_smoke_popup.py`](scripts/mac_smoke_popup.py)). Launches the app, opens the popup, introspects the live `WKWebView` DOM, asserts geometry against the status item frame, exercises a close/re-open cycle, and (optionally) captures screenshots when the parent process has the Screen Recording permission.

### Changed

- **`single_instance.py`** falls back to a `flock` lock file on POSIX instead of a named Win32 mutex + shared memory. The interactive "kill the other instance?" dialog is replaced by a silent "refuse to start" when the lock is held; the user must quit the other instance manually.
- **`app.crash_log`** writes to `stderr` on non-Windows instead of calling `MessageBoxW`.
- **`CREATE_NO_WINDOW`** is replaced with a `_NO_CONSOLE_KWARGS` dict that expands to nothing on POSIX (in `claude_cli.py`, `command.py`, `app.py`).

[Show all code changes](https://github.com/lawyerplayingaround/usage-monitor-for-claude-mac/compare/v1.15.1...v1.15.1-fork.1)

## [1.15.1] - 2026-05-17

### Fixed

- Popup window now appears at the correct screen corner on high-DPI displays and on multi-monitor setups where the primary monitor is not positioned at virtual x=0; previously the popup could render oversized and overflow the screen edges at 150%/200% scaling, or land at the wrong edge when secondary monitors sat to the left of the primary (thanks to [@jnwildfire](https://github.com/jnwildfire) for the contribution)

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/compare/v1.15.0...v1.15.1)

## [1.15.0] - 2026-05-01

### Added

- `on_startup_command` event - run a custom command once after the first successful API update following app start (also after using the **Restart** menu option). Receives per-quota utilization and reset timestamps as environment variables, so a command can decide what to do based on which sessions are active - for example, send a Claude Code ping when no five-hour session is running yet
- [Dim usage bars when data is stale](https://github.com/jens-duttke/usage-monitor-for-claude/discussions/28) - the usage section fades to 40% opacity when no successful update has been received for longer than the poll interval, clearly indicating that the displayed data may be outdated
- Account switch notification - switching to a different Claude account now shows an "Account Switched" notification with the new account's email address instead of a misleading "Quota Reset" notification
- Overage bar mode for tray icon bars - each entry in `icon_fields` now accepts an optional `:overage` suffix (e.g. `"five_hour:overage"`) to switch that bar to an over-budget view: the bar is empty when usage is at or below the time marker (on pace or ahead) and fills proportionally as usage climbs toward 100%, making it immediately visible how far you have overrun your expected pace
- Tray icon now distinguishes between "blocked" and "pay-as-you-go" states: a `$` replaces the `C`/percentage when any displayed quota is at 100% but your account still has paid extra-usage credits available, warning that further requests will now consume credits; a `✕` appears only when you are fully blocked (either no extra usage enabled or all credits spent). The `✕` also triggers when the bottom bar reaches 100%, not only the top bar

### Changed

- Tray icon now shows the usage percentage as soon as there is any usage; the `C` placeholder appears only while the top quota is still at 0% (previously the `C` stayed visible up to 50%)

### Fixed

- Usage bars are now always shown in red when they reach 100%, regardless of the time marker position
- Auto-refresh of the OAuth token now works for users who installed Claude Code via npm - the CLI is discovered via PATH and `%APPDATA%\npm`, not only the native Anthropic installer path (thanks to [@timyjsong](https://github.com/timyjsong) for the contribution)

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/compare/v1.14.0...v1.15.0)

## [1.14.0] - 2026-03-27

### Added

- Verbose mode (`--verbose`) - prints system diagnostics (OS, DPI, WebView2, .NET, Python, dependencies, credentials) to the terminal, making it easy to troubleshoot startup issues without a Python installation

### Changed

- Running from source (`python -m usage_monitor_for_claude`) no longer shows log output by default - use `--verbose` to enable diagnostics

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/compare/v1.13.1...v1.14.0)

## [1.13.1] - 2026-03-27

### Fixed

- App no longer crashes when the API returns `null` instead of an object for a quota field, e.g. `five_hour: null` (thanks to [@2wplayer](https://github.com/2wplayer) for reporting [#26](https://github.com/jens-duttke/usage-monitor-for-claude/issues/26))

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/compare/v1.13.0...v1.13.1)

## [1.13.0] - 2026-03-21

### Added

- [Show app version in popup](https://github.com/jens-duttke/usage-monitor-for-claude/discussions/20) - the popup footer now shows the app version (e.g. "1.13.0") in the bottom-right corner
- [Dynamic quota bars](https://github.com/jens-duttke/usage-monitor-for-claude/discussions/12) - the popup now automatically detects and displays all usage fields from the API response; no code change needed when Anthropic adds new quota types. Includes configurable `popup_fields` setting and per-variant alert threshold overrides
- [Configurable tray icon bars](https://github.com/jens-duttke/usage-monitor-for-claude/discussions/11) - new `icon_fields` setting lets you choose which two usage fields are shown in the tray icon (e.g. `["five_hour", "seven_day_sonnet"]`)
- [Configurable tooltip fields](https://github.com/jens-duttke/usage-monitor-for-claude/discussions/10) - new `tooltip_fields` setting lets you choose which usage fields appear in the tray tooltip (e.g. `["five_hour", "seven_day_sonnet"]`)
- Support for the `CLAUDE_CONFIG_DIR` environment variable - the app now reads credentials and settings from a custom Claude config directory when set, falling back to `~/.claude/` as before
- Event commands now receive `USAGE_MONITOR_VERSION` with the running app version, so scripts can use it without hardcoding
- Configurable `bar_divider` color for midnight dividers on weekly progress bars

### Changed

- Improved visibility of midnight dividers on weekly bars
- Time marker color default changed from solid white to slightly transparent (`#fffc`) with a subtle shadow for better contrast on colored bars

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/compare/v1.12.0...v1.13.0)

## [1.12.0] - 2026-03-20

### Added

- "Project on GitHub" link in the tray context menu to quickly open the project repository
- Live status timer in popup - shows "Updated Xs ago" counting up every second instead of a static timestamp, with "Next update in ..." countdown after 60 seconds
- Tray tooltip now includes the server's error message (e.g. "Rate limited") alongside the HTTP error

### Fixed

- Context menu hover effect not showing on displays with DPI scaling above 100%
- Popup no longer shows an icon in the taskbar while open
- Popup appearing at the wrong position after changing DPI scaling without restarting the app

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/compare/v1.11.0...v1.12.0)

## [1.11.0] - 2026-03-20

### Added

- Single-instance guard - if the app is already running, a dialog shows the running version and asks whether to replace it (thanks to [@GitHubEtienne](https://github.com/GitHubEtienne) for reporting [#6](https://github.com/jens-duttke/usage-monitor-for-claude/issues/6))

### Fixed

- Popup no longer dismisses immediately or appears off-screen on displays with DPI scaling above 100% (thanks to [@GitHubEtienne](https://github.com/GitHubEtienne) for reporting [#6](https://github.com/jens-duttke/usage-monitor-for-claude/issues/6) and [@igorrr01](https://github.com/igorrr01) for testing)

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/compare/v1.10.0...v1.11.0)

## [1.10.0] - 2026-03-18

### Added

- New color settings `fg_link` (link text) and `bar_marker` (time-position marker on progress bars) for finer theme control

### Changed

- Context-specific titles: popup shows "Usage Monitor for Claude", tooltip shows "Claude Usage", and context menu shows "Show Claude Usage" instead of the generic "Account & Usage" everywhere
- Popup window rebuilt with HTML/CSS rendering (via Edge WebView2) replacing tkinter - smoother bar animations with CSS transitions, no flickering on updates, and more flexible layout
- Executable size reduced by more than a third (from ~20 MB to ~12.5 MB) by removing unused image codecs and bundled modules

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/compare/v1.9.0...v1.10.0)

## [1.9.0] - 2026-03-15

### Added

- Day dividers on the weekly usage bar - subtle gaps at local midnight boundaries visually group usage into day segments

### Changed

- `on_reset_command` and `on_threshold_command` now accept an array of command strings to run multiple commands per event (single strings still work)
- `on_reset_command` now fires promptly even when the computer is idle or locked, so automated workflows (e.g. resuming a Claude session) are not delayed until the user returns

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/compare/v1.8.0...v1.9.0)

## [1.8.0] - 2026-03-15

### Added

- `on_reset_command` and `on_threshold_command` settings to run shell commands when usage events occur (e.g. push notifications, agent orchestration), with event details passed as environment variables. The reset command fires on any usage drop and includes the previous utilization so your script can decide when to act
- "Restart" option in the tray context menu to reload settings without manually closing and reopening the app
- "Test event commands" submenu to fire configured event commands with sample data for quick verification

### Fixed

- Brief console window flash when checking CLI version or refreshing the authentication token

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/compare/v1.7.0...v1.8.0)

## [1.7.0] - 2026-03-14

### Added

- Ukrainian language support (thanks to [@Actpohomoc](https://github.com/Actpohomoc) for the contribution)
- Configurable alert notifications for extra usage (paid overage) via `alert_thresholds_extra_usage` setting (default: 50%, 80%, 95%)

### Changed

- Usage bars now turn red only when usage passes the time marker (usage ahead of elapsed time), instead of always at 80%
- **Breaking:** Setting `bar_fg_high` renamed to `bar_fg_warn`

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/compare/v1.6.0...v1.7.0)

## [1.6.0] - 2026-03-10

### Added

- `language` setting to manually override the auto-detected UI language (e.g., `"language": "ja"`)
- Live countdown for reset times in the popup - timers now tick down between API polls instead of staying frozen

### Fixed

- Popup sections could appear in wrong order when usage data was not yet available at startup

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/compare/v1.5.0...v1.6.0)

## [1.5.0] - 2026-03-08

### Added

- Idle and lock detection - polling pauses when the computer is idle (default: 300 seconds of no keyboard/mouse input) or locked, and resumes immediately when activity returns. Configurable via the `idle_pause` setting (set to `0` to disable)
- Automatic token refresh - when the OAuth session expires, the app runs `claude update` in the background to renew the token without user intervention
- Claude Code version display in the detail popup showing installed versions for CLI, VS Code, Cursor, and Windsurf
- Notification when `claude update` installs a newer CLI version
- Clickable changelog link in the Claude Code section of the detail popup, opening the official Claude Code changelog on GitHub
- User-configurable `max_backoff` setting to cap rate-limit backoff duration (default 15 minutes)
- Terminal logging when running via `python -m usage_monitor_for_claude` - shows API calls, skip reasons, and results (silent in EXE builds)

### Changed

- Increased default polling intervals to reduce API rate-limit errors (`poll_interval`: 120 to 180 seconds, `poll_fast`: 60 to 120 seconds)
- Numeric settings (`poll_interval`, `poll_fast`, etc.) now require integer values - fractional numbers like `120.5` are no longer accepted

### Removed

- "Refresh now" context menu entry - automatic polling makes manual refresh unnecessary, and it could trigger API rate-limit errors

### Fixed

- A successful token refresh followed by a transient API error (e.g. HTTP 500) no longer permanently blocks the new token from being used
- Eliminated race condition where opening the popup could trigger a redundant API call alongside the poll loop, causing HTTP 429 rate-limit errors
- Opening the popup during an active rate-limit backoff no longer triggers an additional API call - the popup shows cached data instead
- Prevented duplicate profile fetches when multiple threads check the account profile simultaneously
- Clicking the tray icon while the popup is open no longer causes the popup to briefly close and immediately reopen
- Fixed double separator line in the popup when usage data is unavailable (e.g. API error on startup)

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/compare/v1.4.0...v1.5.0)

## [1.4.0] - 2026-03-05

### Changed

- Rate-limit errors (HTTP 429) now use exponential backoff instead of the short error interval, preventing the app from making the problem worse by polling faster
- API error messages now include the server's error detail (e.g. "Rate limited.") when available

### Fixed

- API requests could be permanently rejected (HTTP 429) due to endpoint restrictions on the server side

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/compare/v1.3.0...v1.4.0)

## [1.3.0] - 2026-03-02

### Added

- Configurable usage alerts when quota exceeds defined thresholds (e.g., 80%, 95%), with separate settings for session and weekly quotas
- Time-aware alert mode (on by default) - suppresses notifications when usage is on track with elapsed time; `alert_time_aware_below` controls up to which threshold this applies, so high thresholds can always fire
- Extra usage section in the detail popup when extra usage is enabled on your account, with automatic currency symbol detection from the system locale (overridable via `currency_symbol` in the settings file)
- Status line in the popup showing when data was last updated and whether a refresh is in progress or failed

### Changed

- Server errors (HTTP 5xx) now show a specific "temporarily unavailable" message instead of the generic HTTP error
- Popup opens immediately with cached data instead of waiting for the API response; errors are shown in the status line while usage bars remain visible
- Popup grows away from the taskbar edge regardless of taskbar position (bottom, top, left, or right)

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/compare/v1.2.0...v1.3.0)

## [1.2.0] - 2026-03-01

### Added

- Optional settings file (`usage-monitor-settings.json`) to customize polling intervals, popup colors, and icon colors

### Changed

- The code has been split into smaller, focused modules. Running from source now uses `python -m usage_monitor_for_claude`

### Fixed

- No longer sends repeated API requests after a 401 auth error; polls only re-read the credentials file until the token actually changes

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/compare/v1.1.0...v1.2.0)

## [1.1.0] - 2026-02-28

### Added

- Tray icon supports the Windows light theme
- Session expiry detection with distinct "C!" tray icon when the Anthropic API returns HTTP 401, instead of showing a generic error
- Windows toast notification when quota resets after near-exhaustion (session >95% or weekly >98%), so users know Claude is available again without manually checking
- Adaptive polling that aligns to imminent quota resets for near-immediate feedback when quota refreshes
- Simplified Chinese (zh-CN) and Traditional Chinese (zh-TW) translations

### Changed

- Reassigned tray icon symbols for clearer meaning: "✕" for depleted quota, "!" for errors, "C!" for expired session

### Fixed

- Updated repository URL in setup instructions

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/compare/v1.0.0...v1.1.0)

## [1.0.0] - 2026-02-26

Initial release.

### Added

- Windows system tray tool displaying live Claude.ai rate-limit usage
- Authentication via Claude Code OAuth token
- Adaptive polling intervals based on current usage levels
- Session (5h) and weekly (7d) limits shown as progress bars in tray icon and detail popup
- Dark-themed detail popup with usage breakdown
- PyInstaller build tooling (spec file + build script)
- 10-language i18n support

[Show all code changes](https://github.com/jens-duttke/usage-monitor-for-claude/releases/tag/v1.0.0)
