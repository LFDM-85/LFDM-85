<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
  <img src="./assets/hero-dark.svg" width="100%" alt="Luís Melo. Infrastructure that runs itself, watches itself and explains itself. AI agents that answer to humans. Systems Administrator → DevOps → AI-assisted operations. A live terminal shows AI agents planning, being reviewed, passing a human approval gate and shipping to the homelab." />
</picture>

<p align="center">
  <a href="https://www.linkedin.com/in/luisfdmelo/"><b>LinkedIn</b></a>
  &nbsp;·&nbsp;
  <a href="#currently-building"><b>Currently building</b></a>
  &nbsp;·&nbsp;
  <a href="#public-work"><b>Public work</b></a>
  &nbsp;·&nbsp;
  <a href="#the-homelab"><b>Homelab</b></a>
</p>

---

### TL;DR

I'm a **systems administrator moving into DevOps and AI-assisted operations**, based in Aveiro, Portugal.
I build the boring, reliable layer underneath, then the AI tooling on top of it, with **guardrails, audit trails and a human approval step** built in from day one.

- 🛠️ **Ops background.** Linux, Proxmox, Docker and networking. I run a semi-professional homelab as my production-like environment.
- 📈 **Observability first.** Prometheus, Grafana, Loki, Alloy and the Elastic Stack. If I can't see it, I don't ship it.
- 🤖 **AI that's accountable.** Multi-agent tooling where every action is scoped, logged, reviewed and, when it matters, approved by a person.

---

## Currently building

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/ai-stack-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/ai-stack-light.svg" />
  <img src="./assets/ai-stack-dark.svg" width="100%" alt="Layered architecture: a human owns priorities and approvals; AIOpsBoard is the source of truth for work; Harmony and Herdr coordinate several AI engines; the engines are Claude, Codex, Gemini, Grok and local models; everything runs on observed Proxmox, Linux and Docker infrastructure." />
</picture>

A personal platform for running AI coding agents **the way you'd run production infrastructure**: with work queues, limits, permissions, logs and review. These repositories are private while in active development; I'm happy to walk through them on a call.

| Project | What it is | Stack |
| :--- | :--- | :--- |
| **AIOpsBoard** | Self-hosted Kanban that AI agents operate over MCP, with WIP limits, policies, approval gates and a full audit trail. Ships as one static binary with a terminal UI and a web UI. | `Go` `SQLite` `MCP` |
| **Harmony** | Hierarchical coordinator for several AI engines (planner → builder → blind reviewers), with shared budgets, write locks, cancellation and read-only sandboxes per engine. | `Python` `SQLite` |
| **Herdr Swarm Cockpit** | One workspace per project with an orchestrator, agent swarm and a pre-push gate (secrets scan, tests, review). Routes work between models based on quota. | `Bash` `Python` `systemd` |
| **Dobby One** | A Linux terminal and voice assistant that drives the AI CLIs you already use and asks before it acts. Shared long-term memory in a Markdown vault. | `Python` |

> **Design principles:** the board records work, it doesn't execute it · no agent approves its own output · autonomy is raised only by the project owner · every change is small, reversible and logged.

---

## Public work

<table>
<tr>
<td width="50%" valign="top">

**[Observability Stack ↗](https://github.com/LFDM-85/observability-stack)**<br/>
Docker-based monitoring for Proxmox VE: Prometheus, Grafana, Loki, Tempo, Alloy and Alertmanager, with ready-made dashboards for hosts, VMs, LXCs and containers.<br/>
<sub>`METRICS` `LOGS` `TRACES` `ALERTING`</sub>

</td>
<td width="50%" valign="top">

**[DevOps Lab ↗](https://github.com/LFDM-85/devops-lab)**<br/>
A hands-on lab for Ansible automation, Docker services, Kubernetes experiments and CI/CD pipelines.<br/>
<sub>`ANSIBLE` `DOCKER` `KUBERNETES` `CI/CD`</sub>

</td>
</tr>
<tr>
<td valign="top">

**[ELK Stack ↗](https://github.com/LFDM-85/ELK)**<br/>
Elasticsearch, Logstash and Kibana on Docker Compose, adapted from docker-elk for log collection and search experiments.<br/>
<sub>`ELASTIC` `LOG PIPELINES`</sub>

</td>
<td valign="top">

**[Claude Mods ↗](https://github.com/LFDM-85/claude-mods)**<br/>
Claude Code plugins: per-request token and cache-hit telemetry, a per-turn flow diagram, and live sub-step progress for long tasks.<br/>
<sub>`TYPESCRIPT` `AI TOOLING` `OBSERVABILITY`</sub>

</td>
</tr>
<tr>
<td valign="top">

**[Omarchy Sync Mesh ↗](https://github.com/LFDM-85/omarchy-sync-mesh)**<br/>
A desktop bar widget that keeps Linux configuration (themes, shortcuts, shell, hooks) in sync across machines through a private Git repository.<br/>
<sub>`LINUX` `GIT` `QML`</sub>

</td>
<td valign="top">

**[Vox Portrait ↗](https://github.com/LFDM-85/omarchy-vox-portrait)**<br/>
A theme-aware desktop plugin that visualises live microphone input and reveals speech-to-text as it is transcribed.<br/>
<sub>`QML` `VOICE` `UI`</sub>

</td>
</tr>
</table>

---

## The homelab

<p align="center">
  <img src="./assets/homelab-map.svg" width="100%" alt="Homelab practice areas: Proxmox virtualisation, Linux and Docker services, security practices, monitoring and backups; Kubernetes, OpenShift and AIOps are learning directions." />
</p>

**Proxmox VE, Linux VMs, LXC and Docker services**, behind a dedicated firewall, with monitoring, alerting and backups. It's where I practise the full lifecycle: deploy, secure, observe, break, fix and write it down. It is also where my AI agents do their work, so they're held to the same standards as any other service.

<sub>The diagram shows areas of practice, not a live topology. Kubernetes and OpenShift are learning directions.</sub>

---

## Toolbox

| Area | Tools |
| :--- | :--- |
| **Systems** | Linux (Arch, Debian, Ubuntu) · Proxmox VE · LXC · systemd · Bash |
| **Containers & automation** | Docker · Compose · Ansible · Kubernetes *(growing)* · CI/CD |
| **Networking & security** | OPNsense · firewalling · access control · secrets hygiene · OpenSSL |
| **Observability** | Prometheus · Grafana · Loki · Tempo · Alloy · Alertmanager · Elastic Stack |
| **Code** | Python · Go · TypeScript · QML · SQL |
| **AI engineering** | MCP servers · multi-agent orchestration · Claude Code · Codex · Gemini · local models · evaluation loops |

---

## How I work

1. **Understand the whole system** before touching one part of it.
2. **Make it observable**: metrics, logs and an audit trail are part of the feature, not an afterthought.
3. **Automate the repeatable, gate the risky.** Humans approve anything destructive or irreversible.
4. **Verify, don't trust**, whether the change came from a colleague, a script or a model.

<p align="center">
  <b>Working on platform, DevOps or AI-operations problems? <a href="https://www.linkedin.com/in/luisfdmelo/">Let's talk →</a></b>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg" />
  <img src="./assets/footer-dark.svg" width="100%" alt="Secure. Automate. Observe. Verify." />
</picture>
