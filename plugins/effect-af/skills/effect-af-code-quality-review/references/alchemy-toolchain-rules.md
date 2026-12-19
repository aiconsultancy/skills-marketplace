# Alchemy Toolchain & Effect AF Reference

Reference configuration patterns distilled from `alchemy-run/alchemy` (`oxlint.config.ts`, `oxfmt.config.ts`, `AGENTS.md`), `@effect/tsgo`, and Effect 4 (`effect@4.x`) best practices.

## Implicit State & Ambient Global Replacement Map

| Smell in `src/` | Effect 4 Replacement | Enforced By |
| --- | --- | --- |
| Module-level `let cache = null` | `Ref.make(null)` owned by a `Layer` or passed explicitly | Architectural review / zero module `let` |
| Closure `let count = 0` / `let untilMs = 0` | `Ref.make(0)` + `Ref.updateAndGet` | Architectural review |
| `Date.now()` / `new Date()` | `Clock.currentTimeMillis` / `DateTime.now` | `effecttsgo/global-date-in-effect` |
| `Math.random()` | `Random` for non-security uses | `effecttsgo/global-random-in-effect` |
| `crypto.randomUUID()` | `yield* (yield* SecureRandom.SecureRandom).uuidV4()` with `SecureRandom` from `effect/crypto` (unstable in 4.2.1) | `effecttsgo/crypto-random-uuid-in-effect` |
| `process.env["FOO"]` | `Config.option(Config.String("FOO"))` + `ConfigProvider` | `effecttsgo/process-env-in-effect` |
| `fetch(url, ...)` | `HttpClient.HttpClient` + `FetchHttpClient.layer` + `FetchHttpClient.RequestInit` | `effecttsgo/global-fetch-in-effect`, `no-restricted-globals` |
| `setTimeout` / `AbortController` | `Effect.sleep`, `Effect.timeout`, `Schedule`, fiber interruption | `effecttsgo/global-timers-in-effect`, `effecttsgo/abort-controller-in-effect` |
| `console.log` / `console.error` | `Effect.log*` / `Console.log` | `effecttsgo/global-console-in-effect` |
| `Schema.decodeUnknownSync` in Effect | `Schema.decodeUnknownEffect` / `Schema.decodeEffect` | `effecttsgo/schema-sync-in-effect`, `effecttsgo/prefer-typed-schema-decoder` |
| `try { ... } finally { close() }` | `Effect.acquireRelease` / `Effect.acquireUseRelease` + `Scope` | `effecttsgo/scope-in-layer-effect` |
| `new Error(...)` / `catch: (e) => e` | `Data.TaggedError` / `Schema.TaggedError` | `effecttsgo/unknown-in-effect-catch`, `effecttsgo/global-error-in-effect-failure` |
| `async` / `await` / `Promise` | `Effect.fn`, `Effect.gen`, `Effect.forEach(..., { concurrency })` | `oxc/no-async-await`, `no-restricted-globals` |

## `@effect/tsgo` + Oxlint (`effecttsgo/*`) Configuration

`@effect/tsgo` ships Effect-patched `tsrs`, `tsc`, and `oxlint` binaries without patching `node_modules`:

- Typecheck: `bunx --no-install effect-tsgo tsrs --noEmit`
- Lint: `bunx --no-install effect-tsgo oxlint -c oxlint.config.ts --deny-warnings src tests scripts`

Check the project's lockfile first. The tested combination is `effect@4.2.1`, `@effect/tsgo@0.79.0`, `oxlint@1.98.0`, `oxlint-tsgolint@7.1.2000` and `oxfmt@0.83.0`. Keep the project's choice of `tsc` or `tsrs`. When upgrading, run the [Effect wrappers](https://github.com/Effect-TS/tsgo) with `--version` to confirm which builds they select. Check that the real lint command rejects a floating Effect and accepts the corrected file.

If an unstable API is intentional, follow the project's exception policy. Scope any approved `@effect/language-service` override to the adapter file and exact symbol, such as `effect/crypto/SecureRandom#SecureRandom`. Verify the same use still fails outside that file.

### High-Value `effecttsgo/*` Rules (from `alchemy-run/alchemy/oxlint.config.ts`)

Enable these at `"error"` in `oxlint.config.ts` (`plugins: ["effecttsgo", "typescript", "unicorn", "oxc"]`, `options: { reportUnusedDisableDirectives: "error", typeAware: true }`):

- **Correctness & Error Hygiene:** `floating-effect`, `missing-effect-context`, `missing-effect-error`, `missing-layer-context`, `missing-return-yield-star`, `missing-star-in-yield-effect-gen`, `try-catch-in-effect-gen`, `run-effect-inside-effect`, `any-unknown-in-error-context`, `unknown-in-effect-catch`, `global-error-in-effect-catch`, `global-error-in-effect-failure`, `promise-in-effect-success`, `lazy-promise-in-effect-sync`, `effect-in-failure`, `effect-in-void-success`, `scope-in-layer-effect`, `unsafe-effect-type-assertion`, `extends-native-error`, `service-not-as-class`, `outdated-api`.
- **No Ambient Globals in Effects:** `abort-controller-in-effect`, `crypto-random-uuid-in-effect`, `global-console-in-effect`, `global-date-in-effect`, `global-fetch-in-effect`, `global-random-in-effect`, `global-timers-in-effect`, `process-env-in-effect`.
- **Schema Hygiene:** `schema-sync-in-effect`, `prefer-typed-schema-decoder`, `schema-union-of-literals`, `schema-struct-with-tag`, `redundant-schema-tag-identifier`, `new-schema-class`, `instance-of-schema`.
- **Idiomatic Simplification:** `all-of-map-to-for-each`, `catch-all-tag-dispatch-to-catch-tag`, `catch-all-to-map-error`, `catch-if-tag-to-catch-tag`, `catch-refail-to-tap-error`, `catch-to-ignore`, `catch-to-or-else-succeed`, `catch-unfailable-effect`, `effect-fn-iife`, `effect-map-flatten`, `effect-map-void`, `effect-succeed-with-void`, `flat-map-ignored-param-to-and-then`, `flat-map-to-map`, `flat-map-to-tap`, `multiple-catch-tag`, `nested-effect-gen-yield`, `provide-layer-succeed-to-provide-service`, `race-first-with-sleep-to-timeout`, `redundant-map-error`, `redundant-or-die`, `sync-to-succeed`, `timeout-catch-tag-to-timeout-or-else`, `unnecessary-effect-gen`, `unnecessary-fail-yieldable-error`, `unnecessary-pipe`, `unnecessary-pipe-chain`.

### Complementary TypeScript & Clean-Code Rules

- `typescript/prefer-optional-chain`: `"error"` (prevents Sonar S6582)
- `typescript/require-array-sort-compare`: `"error"` (prevents Sonar S2871)
- `typescript/restrict-template-expressions`: `"error"`
- `typescript/unbound-method`: `"error"`
- `typescript/no-explicit-any`, `typescript/no-non-null-assertion`, `typescript/ban-ts-comment`, `typescript/switch-exhaustiveness-check`: `"error"`
- `eslint/curly`: `["error", "all"]`
- `oxc/no-async-await`: `"error"` (on `src/**/*.ts`)
- `eslint/no-restricted-globals` (`Promise`, `fetch`): `"error"` (on `src/**/*.ts`)

## Typed `oxfmt.config.ts` (from `alchemy-run/alchemy`)

```ts
import { defineConfig, type OxfmtConfig } from "oxfmt";

export default defineConfig({
  semi: true,
  singleQuote: false,
  tabWidth: 2,
  useTabs: false,
  printWidth: 80,
  endOfLine: "lf",
  trailingComma: "all",
  ternaries: true,
  sortPackageJson: true,
  insertFinalNewline: true,
  sortImports: {
    newlinesBetween: false,
  },
} satisfies OxfmtConfig);
```

## File Decomposition Pattern (Soft 500-Line Limit)

Follow Alchemy's capability-file discipline when breaking up a > 500-line module:

1. **Contracts & Schemas (`schemas.ts` / `errors.ts`):** Pure Effect Schemas, tagged errors, and domain types.
2. **Low-level Protocol / SQL / Theme Mechanics (`cdp.ts`, `schema-sql.ts`, `theme-tokens.ts`):** Isolated plumbing with zero business policy.
3. **Focused Domain Operations (`archive.ts`, `settings.ts`, `admin-memory.ts`, `admin-commands.ts`, `tool-groups.ts`, `mcp.ts`, `ticker.ts`):** Cohesive Effect functions, each with Cognitive Complexity <= 15 and nesting <= 3.
4. **Public Entrypoint (`store.ts`, `admin.ts`, `tools.ts`, `gateway.ts`):** Thin orchestration + `export ... from` re-exports preserving caller compatibility without barrel sprawl.
