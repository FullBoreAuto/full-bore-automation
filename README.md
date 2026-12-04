# Full Bore Automation — Hybrid Local-GPU Agentic Infrastructure

**Carrier-grade systems engineering applied to autonomous AI: sub-$1 cloud spend (77 / 1,500 monthly credits used across 12+ hours; ~95% cloud token cost reduction overage), 100% cold-session memory hydration, and deterministic multi-barrier guardrails on standard 8GB workstation GPUs.**

> **Notice:** Core orchestration engines (AutoEngine), TDMA context schedulers, and proprietary Brain Center schemas are closed-source commercial IP owned by **Full Bore Automation** (Gillette, WY). This repository serves as a public architecture overview, telemetry showcase, and benchmark reference.

---

## Executive Summary & Verified Benchmarks

Most enterprise and developer AI pipelines fail in production due to three bottlenecks: **runaway cloud token bills**, **context rot across long-running sessions**, and **unpredictable LLM hallucinations** when left unattended.

By applying carrier telecommunications principles—**GPON-style TDMA timeslot scheduling, strict state isolation, and hardware-level circuit breakers**—Full Bore Automation runs fault-tolerant, multi-agent workflows locally on consumer workstation hardware (**NVIDIA RTX 2070, 8GB VRAM**) paired with lightweight cloud supervision.

| Metric | Verified Production Benchmark |
| :--- | :--- |
| **Cloud Credit Efficiency** | **Sub-$1 cloud spend** (`77 / 1,500` monthly credits consumed across **12+ hours** of continuous multi-agent development; `1,423` credits preserved; `**~95% savings** (77 / 1,500 cloud AI credits consumed across **12+ hours** of continuous multi-agent development; $0 overage)` overage) |
| **Unattended Autonomy** | **100 minutes zero-babysitting execution** (back-to-back 59-min and 41-min autonomous runs producing compiled, verified code) |
| **Local Hardware Footprint** | **8.0 GB Dedicated VRAM** (45°C steady thermal profile, 1% host CPU overhead) running stock 3B–8B open-weight models |
| **Cold-Session State Hydration** | **100% deterministic memory recovery** across model swaps and session resets with zero vector-database overhead |
| **Safety & Execution Reliability** | **Multi-barrier deterministic circuit breakers** (100% block rate on threshold breaches and malformed tool calls prior to execution) |

---

## System Architecture

```mermaid
flowchart TD
    A[High-Level Engineering Goal] --> B[Cloud Supervisor: Decomposition & Audit]
    B --> C[TDMA Context & Token Budgeter]
    C --> D[Local GPU Worker Pool: 3B-8B Models @ 8GB VRAM]
    D --> E[Live Tool Bridge: MCP / CLI / Build Environment]
    E --> F{Deterministic Verification Gate}
    F -- Pass --> G[Atomic State Checkpoint & Commit]
    F -- Fail --> H[Attempt Memory Circuit-Breaker & Auto-Rollback]
    H -->|Retry <= 3| D
    H -->|3-Strike Escalation| B
```

---

## Core Engineering Pillars

### 1. Hybrid Supervisor–Worker Routing (AutoEngine)
Heavy multi-turn code generation, scene/CAD manipulation, and test loops are offloaded to locally hosted 3B–8B models pinned in VRAM, while low-latency cloud supervision handles high-level task decomposition and final quality auditing.

### 2. GPON-Style TDMA Context & VRAM Scheduling
Instead of allowing unconstrained context growth or thrashing model weights in and out of system RAM, workloads are sliced into deterministic, fixed-budget token frames. Models execute in scheduled compute bursts, keeping VRAM residency flatlined and eliminating out-of-memory stalls.

### 3. Cold-Session Memory Hydration (Brain Center Standard)
Stateless session resets normally force agents to re-read noisy logs and repeat past mistakes. Our filesystem-native hydration protocol separates **Creative**, **Directive**, **Logical**, and **Distilled Master Memory** layers—allowing any cold local or cloud model to bootstrap full architectural state in a single read pass.

### 4. Closed-Loop Self-Healing & Deterministic Safety Barriers
Every autonomous execution step is wrapped in atomic state checkpoints, real-time compiler/runtime log parsing, and hard-coded deterministic risk thresholds. Failed attempts are logged to persistent attempt memory so sub-agents never repeat a broken fix, automatically rolling back and escalating after three failed attempts.

---

## Visual Telemetry & Proof

### Cloud Cost Efficiency (77 / 1,500 Credits Across 12+ Hours)
![Cloud Credit Efficiency](assets/token%20usage%20after%2012%20hour%20run.jpg)
*Only 77 out of 1,500 monthly cloud AI credits consumed (*Only 77 out of 1,500 cloud AI credits consumed (~95% cost reduction, $0 overage) across 12+ hours of continuous multi-agent development.* overage, 1,423 credits preserved) across 12+ hours of continuous multi-agent development.*

### Real-Time Hardware Telemetry & TDMA VRAM Residency
![RTX 2070 VRAM Residency & TDMA Bursts](assets/stock%20bots%20a%20open%20bell.jpg)
*Flatlined 8.0 GB dedicated VRAM residency at 45°C on an NVIDIA RTX 2070 with rhythmic TDMA compute bursts and deterministic pre-filtering.*

### Full Stock Market Session Automated Run (5.6 Hrs Telemetry / 6.5-Hr Session)
![Full Stock Market Session Automated Run](assets/Full-Market-Run.jpg)
*Full 6.5-hour live stock market session executed autonomously from opening bell to close (5 hours 37 minutes of continuous 90%–100% GPU compute telemetry captured from 08:23–14:00 MST after delayed graph launch, dropping cleanly to 0.3% idle at market close)—demonstrating sustained 8GB VRAM stability, zero context rot, and uninterrupted multi-agent orchestration.*

### Bounded Auto-Heal & Verification Architecture
![Bounded Auto-Heal Flow](assets/Bounded-Auto-Heal-Flow.jpg)
*Color-coded execution state machine enforcing pre-flight config audits, bounded 3-attempt auto-heal loops, and automated test gates before commit.*

### Autonomous Self-Healing Test Loop
![Autonomous Self-Healing Test Loop](assets/Custome-Automated-Self-Healing-Self-LearningCoding-Engine.jpg)
*Closed-loop worker diagnosing a missing package init, patching it autonomously, and re-running unit tests to green.*

### Live MCP Tool Bridge & High-Volume Execution Stream
![Live MCP Tool Bridge](assets/Live-MCP-Unity-Server.jpg)
*StreamableHTTP MCP server handling live multi-agent tool calls against the Unity Editor.*

![MCP Session Execution Stream](assets/MCP-Session-Automated.jpg)
*High-volume autonomous MCP execution stream across an unattended build session.*

---

## Sanitized Reference Patterns (`examples/`)

To demonstrate the deterministic guardrails behind this architecture without exposing proprietary orchestration or trading IP, runnable standalone reference modules are included in [`examples/`](examples/):

- **[`examples/tdma_frame_budgeter.py`](examples/tdma_frame_budgeter.py)** — Fixed-budget TDMA context frame slicer that enforces strict system/output token reservations so 3B–8B local workers never overflow 8GB VRAM.
- **[`examples/deterministic_circuit_breaker.py`](examples/deterministic_circuit_breaker.py)** — SHA-256 attempt-fingerprinting circuit breaker that immediately blocks duplicate failed patches and escalates after three strikes.

---

## Work With Full Bore Automation

**Full Bore Automation** helps software teams, engineering firms, and industrial/telecom operators deploy private, low-cost AI infrastructure without leaking proprietary data to third-party clouds or paying runaway API bills.

- **Private Hybrid-AI Deployments:** On-premise / workstation local-GPU agent pipelines for automated code/QA, CAD/network engineering, quoting, permitting, and operational workflows.
- **AI Cost-Reduction & Memory Audits:** Refactoring high-spend cloud agent setups into deterministic, local-first hybrid architectures (**85%–95% token spend reduction**).
- **Fractional AI Systems Architecture:** Available for select remote infrastructure and agentic tooling engagements.

**Connect:** [Nate Coffee on LinkedIn](https://linkedin.com) | Gillette, Wyoming




