---
name: electron-apps
description: Create, modify, debug, or package Electron desktop apps. Use for Electron process architecture, secure preload and IPC, native desktop integration, performance, and development versus packaged behavior.
---

# Electron Apps

## Start with the app's constraints

- For an existing app, inspect the Electron version, package scripts, main and preload entrypoints, renderer build output, and packaging configuration. Trace the relevant feature from UI to preload to handler and service. Reuse the app's framework, package manager, and build tools.
- For a new app, identify target operating systems, offline needs, and native capabilities. Start with one window, a small main entrypoint, and a web renderer. Use an isolated preload for each window that needs native capabilities. Consider Electron Forge when no packaging tool is chosen.
- Keep main responsible for lifecycle, windows, OS integration, and privileged operations. Keep UI in the renderer. Put domain logic and persistence behind services that can be tested independently of Electron. Share serializable contracts when both sides need them. Add a dedicated process when workload or isolation warrants it.
- Match architecture to the workload. A web companion may need only a desktop shell. An offline companion needs bundled UI and explicit cache behavior. An offline-first app with heavy local processing may need a dedicated service process.

## Set the trust boundary

- Keep `nodeIntegration: false`, `contextIsolation: true`, `sandbox: true`, and web security enabled. Bundle production UI. For new privileged local content, favor a scoped custom protocol over `file://`. Keep dev-server configuration out of the packaged startup path.
- Use a restrictive Content Security Policy. Deny unexpected navigation, window creation, and permission requests. Keep remote content away from privileged preloads. Pass only parsed URLs that meet the app's explicit scheme and destination policy to `shell.openExternal`.
- Expose named operations through `contextBridge`. Map each operation to a fixed channel and keep Electron objects inside the preload. For subscriptions, forward payload data, omit the Electron event, and return a cleanup function that removes the specific listener.
- Use `ipcRenderer.invoke` and `ipcMain.handle` for requests with replies. Use events for ongoing progress or notifications. In main, verify the expected sender frame and window, validate payloads at runtime, and enforce operation-specific authorization before accessing data or invoking OS APIs. TypeScript contracts help callers, but runtime checks enforce the boundary. Return serializable data and avoid exposing internal error details.
- Keep Electron and dependencies on supported versions. Consult the security checklist when changing content loading, permissions, preload, or IPC.

## Keep the desktop responsive

- Measure the reported problem before restructuring. Compare startup, interaction latency, or idle CPU and memory as appropriate, ideally using the packaged build.
- Defer optional imports and window creation. Use asynchronous I/O in main. Use a Web Worker for CPU-bound browser-side work. Consider Node worker threads for suitable Node compute or `utilityProcess.fork` for a dedicated Node service with its own process lifecycle. Keep heavy work off both UI and main event loops.
- Avoid synchronous IPC and high-frequency transfer of large payloads. Batch updates, keep progress messages small, and handle worker shutdown and failure. Add cancellation when the user can abandon a job. Throttle expensive renderer work and virtualize long lists when they affect responsiveness.
- Match the OS with native menu roles, dialogs, shortcuts, and system theme where appropriate. Preserve keyboard focus and accessible progress feedback. For startup flash, consider a matching window background or showing the window on `ready-to-show`. Surface renderer load failures if the window starts hidden.
- Handle supported launch paths and close/reopen behavior. Preserve unsaved work and persist app data outside the installation directory. Make offline behavior explicit where the feature depends on connectivity.

## Verify the affected path

- Unit-test domain logic and validate IPC acceptance and rejection at the handler. Use the existing Electron integration or E2E setup for lifecycle or native behavior. For new suites, consider Playwright Electron with isolated app data. Exercise the visible user flow, including keyboard access when UI changes.
- For startup or packaging changes, launch the packaged app with the dev server stopped. Check preload paths, renderer assets and routes, and any bundled workers or native dependencies. On blank windows, inspect load failures and renderer console errors, then confirm the resolved paths inside the artifact.
- For release work, build for the requested platform and architecture. Rebuild native dependencies for the target Electron runtime when required. Verify installation, signing or notarization, and updates when they are part of the task.

## References

- [CoddyKit Electron best practices](https://www.coddykit.com/pages/blog-detail?id=512568&slug=electron-best-practices-building-performant-secure-and-user-friendly-desktop-app) covers startup, native UX, and development workflow.
- [LogRocket advanced Electron architecture](https://blog.logrocket.com/advanced-electron-js-architecture/) explains how offline requirements and local workloads change the process model.
- Check current API guidance in [Electron security](https://www.electronjs.org/docs/latest/tutorial/security), [IPC](https://www.electronjs.org/docs/latest/tutorial/ipc), [performance](https://www.electronjs.org/docs/latest/tutorial/performance), and [utility processes](https://www.electronjs.org/docs/latest/api/utility-process).
- For verification and releases, see [automated testing](https://www.electronjs.org/docs/latest/tutorial/automated-testing), [native modules](https://www.electronjs.org/docs/latest/tutorial/using-native-node-modules/), and [distribution](https://www.electronjs.org/docs/latest/tutorial/distribution-overview).
