# Qase → Maestro → CI

Test cases live in [Qase](https://qase.io). A case marked **"To be automated"** is turned
into a draft [Maestro](https://maestro.mobile.dev) flow, proposed as a pull request, reviewed
by hand and, once merged, set to **"Automated"** in Qase. Every CI run reports its results
back to Qase as a test run.

```
Qase test case: "To be automated"
   ↓  scheduled GitHub Actions job polls the Qase API
Generator translates the steps → Maestro flow (draft)
   ↓
Pull request + run on an Android emulator → manual review → merge
   ↓
Qase: "Automated"; every run → JUnit report → test run in Qase
```

> Work in progress.

## Structure

| Path | Content |
|---|---|
| `flows/` | Maestro flows, one per Qase case (`QA-1_login.yaml`) |
| `generator/` | Python: Qase API client and step → Maestro translator |
| `.github/workflows/` | CI: emulator, Maestro, Qase report; scheduled generator job |

## App under test

Android only. Candidate: [Mobitru demo app](https://github.com/Mobitru/demo-android-app)
(Apache-2.0).

## Roadmap

- [ ] **0 – Setup**: tools installed, app built, "hello world" flow runs locally
- [ ] **1 – Hand-written flows**: 5 Qase cases, 5 Maestro flows
- [ ] **2 – CI + Qase report**: GitHub Actions, JUnit → Qase test run, screenshots on failure
- [ ] **3 – Qase → flow**: fixed step language, Python generator, scheduled PR job, status sync
- [ ] **4 – optional**: AI-assisted generator using `maestro hierarchy`
- [ ] **5 – optional**: accessibility flow + manual TalkBack report (WCAG)
