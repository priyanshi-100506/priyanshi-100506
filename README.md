```html
<picture>
  <source media="(max-width: 600px)" srcset="assets/boot-mobile.svg">
  <img src="assets/boot.svg" width="100%" alt="PRIYANSHI_OS boot screen. Priyanshi Shah, Computer Science and Business Systems at PDEU, class of 2028. AI systems, backend, distributed systems, developer tooling and open source.">
</picture>

I'm Priyanshi. I build backend and AI systems, and tools that help developers see what their code (or their agent) is doing.

### `$ ls ~/projects`

<details open>
<summary><code>calypso/</code> distributed key-value store · Go</summary>

A Raft-backed store with a write-ahead log, leader election and a chaos harness that partitions a three-node cluster and checks linearizability.

```text
client ──▶ leader ──▶ WAL ──▶ store
             ├──▶ follower
             └──▶ follower
```

[Source](https://github.com/priyanshi-100506/calypso) · [Design decisions](https://github.com/priyanshi-100506/calypso/blob/HEAD/ADR.md) · [Learning log](https://github.com/priyanshi-100506/calypso/blob/HEAD/learning_log.md)
</details>

<details>
<summary><code>sisyphus/</code> diagnostics for AI agents · FastAPI, Next.js</summary>

Ingests agent execution traces, detects tool loops, retry storms and state cycling, estimates the waste, and uses Gemini to explain the root cause. Because some agents will happily push the same boulder forever.

```text
agent trace
 └─▶ detectors
      └─▶ waste estimate
           └─▶ explanation
```

[Source](https://github.com/priyanshi-100506/SISYPHUS)
</details>

<details>
<summary><code>metis/</code> automated research pipeline · Python, React</summary>

Pulls AI papers from arXiv, removes duplicates, has Gemini score and summarise them, validates the output, and streams results to a dashboard.

```text
arXiv ─▶ dedupe ─▶ Gemini
 └─▶ validate
      ├─▶ PostgreSQL
      └─▶ live feed (SSE)
```

[Source](https://github.com/priyanshi-100506/metis) · [Live dashboard](https://metis-ashen-seven.vercel.app)
</details>

<details>
<summary><code>athena/</code> AI-assisted codebase analysis · Python</summary>

Reads a codebase through Python ASTs and dependency graphs.

```text
source ─▶ AST ─▶ dependency graph
                  └─▶ analysis
```

`permission denied:` no public repository yet.
</details>

### `$ git log --author=priyanshi --upstream`

**Merged**

- **murmury** [#186](https://github.com/GianlucaBave/murmury/pull/186): RTF support for material loading
- **RelaySMS-Publisher** [#270](https://github.com/smswithoutborders/RelaySMS-Publisher/pull/270): stop database errors leaking through APIs
- **stratum** [#271](https://github.com/stratum-org/stratum-open/pull/271): report omitted findings in non-quiet summaries
- **stratum** [#272](https://github.com/stratum-org/stratum-open/pull/272): fix an invalid track record repository and ref

**In review** (as of 24 December 2026)

- **mypy** [#22619](https://github.com/python/mypy/pull/22619): `assert_never` argument errors in unreachable code
- **mypy** [#22722](https://github.com/python/mypy/pull/22722): prevent TypedDict keys from incorrectly matching `*args` parameters
- **pip** [#14503](https://github.com/pypa/pip/pull/14503): reject candidates with invalid `Requires-Python` metadata
- **murmury** [#232](https://github.com/GianlucaBave/murmury/pull/232): deterministic precision evaluation framework
- **wpa** [#115](https://github.com/cadentdev/wpa/pull/115): handle unexpected delete responses

### `$ cat /etc/stack`

```text
lang   Python, C++, Go, SQL
       TypeScript, JavaScript
apps   FastAPI, React, Next.js
ai     Gemini API
data   PostgreSQL, Redis
ops    Docker, GitHub Actions
test   Pytest
```

### `$ ./telemetry`

<p align="center">
  <img src="assets/telemetry.svg" width="420" alt="Primary languages across my public repositories, plus contribution totals and streaks once the refresh workflow has run.">
</p>

---

```console
$ sudo shutdown -h now
shutdown cancelled:
PRs still waiting for review.
```
```
