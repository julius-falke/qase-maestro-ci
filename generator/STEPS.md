# Step vocabulary

Qase test cases are written in Gherkin, using **only** the steps listed below.
The generator translates each step into exactly one Maestro command.
A step that is not on this list is an error: the generator stops instead of guessing.

## Steps

| Keyword | Step                            | Maestro command                         | Example                               |
| ------- | ------------------------------- | --------------------------------------- | ------------------------------------- |
| `Given` | `the app is started fresh`      | `launchApp` with `clearState: true`     | `Given the app is started fresh`      |
| `When`  | `I scroll until I see "<text>"` | `scrollUntilVisible` (direction `DOWN`) | `When I scroll until I see "Google"`  |
| `When`  | `I tap on "<text>"`             | `tapOn`                                 | `When I tap on "Google"`              |
| `Then`  | `I expect to see "<text>"`      | `assertVisible`                         | `Then I expect to see "All services"` |


## Rules

1. **One step per line.** Every line starts with `Given`, `When`, `Then` or `And`.
2. **`And` repeats the previous keyword.** `And` after `When` counts as `When`.
   A case must not start with `And`.
3. **Order:** `Given` steps first, then `When`, then `Then`. A `When` may follow a `Then`
   (act, check, act again), but nothing comes before the first `Given`.
4. **Whole-line match.** A line must match one step completely, not just contain it.
5. **Keywords and step words are case-insensitive** (`given The App is started fresh` is accepted).
   **Text in quotes is case-sensitive**, because it must match the screen exactly.
6. **`<text>` is the exact text shown on screen**, in the device language (English in CI).
   It must not contain `"`.
7. **The app is not part of the step.** Each Qase project tests one app; its `appId`
   is set once in the generator configuration, not in the test case.

## Full example

Qase test case:

```gherkin
Given the app is started fresh
When I scroll until I see "Google"
And I tap on "Google"
Then I expect to see "All services"
```

Generated Maestro flow:

```yaml
appId: com.android.settings
---
- launchApp:
    clearState: true
- scrollUntilVisible:
    element:
      text: "Google"
    direction: DOWN
- tapOn: "Google"
- assertVisible: "All services"
```

## Adding a step

A new step needs all three: a row in the table above, a translation in the generator,
and an example case that uses it.
