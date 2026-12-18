# Damian Swiney

Third-year Software Engineering student at Neumont University. Most of my work is systems and backend: a Rust kernel, Go microservices, and serverless AWS apps. I also ship the frontends that sit on top of them.

[![Portfolio](https://img.shields.io/badge/Portfolio-xd--dbug.github.io-222222?style=flat&logo=githubpages&logoColor=white)](https://xd-dbug.github.io)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/damian-swiney-4251b0292/)

---

## Featured

### [SealOS](https://github.com/xd-dbug/SealOS): an x86_64 kernel in Rust
My capstone. A hobby kernel that boots via UEFI into its own shell, built one layer at a time.

- Higher-half kernel with paging, a physical frame allocator, and a kernel heap
- Preemptive round-robin scheduler on a naked-asm context switch
- Ring 3 user programs: an ELF loader that treats binaries as untrusted input and enforces W^X, plus `syscall`/`sysret` entry with every user pointer validated
- A supervised `seal>` shell (`ps`, `kill`, `fetch`, even hangman) that restarts itself after a crash
- 146 tests that boot real kernel images in QEMU, plus a five-minute stress run that checks for leaks

**Next:** per-process address spaces, so the shell can launch other programs.

`Rust` `QEMU` `UEFI`

### [Virtual Line](https://github.com/xd-dbug/virtual-line): a live queue you open with a QR code
For office hours, the printer, or advising. The owner opens a line and shows a QR code. People scan it, join, and watch their place update live. Built for the Neumont Coding Jam. **[Live demo](https://d2gx1u52db8j16.cloudfront.net)**

- Fully serverless: 14 Lambdas and a single-table DynamoDB design, all defined in one AWS SAM template
- Live updates over a WebSocket API, and Web Push alerts that arrive even when the phone is locked
- Wait-time estimates from a rolling average of recent handoffs; no accounts, just per-device tokens

`Node.js` `AWS Lambda` `DynamoDB` `API Gateway` `CloudFront`

### [Food Ordering System](https://github.com/xd-dbug/RestaurntService): Go microservices
Five services behind an Nginx gateway, each with its own datastore.

- `order.created` events go out over RabbitMQ to a notification service
- Eureka service discovery and JWT auth
- Docker Compose brings everything up in order, gated on health checks

`Go` `Gin` `PostgreSQL` `Redis` `RabbitMQ` `Docker`

---

## More projects

| Project | What it does | Stack |
|---|---|---|
| [Conference Clash Resolver](https://github.com/xd-dbug/cnh-hackathon) | Hackathon build: finds conflicts among the KubeCon talks you star and suggests similar talks that don't conflict, using hybrid semantic search over 328 talks. Traced with OpenTelemetry. | React, Node, Elasticsearch, OpenTelemetry, Kubernetes |
| [Polticool](https://github.com/thenatespack/politicool) | Utah voter guide that grades candidates' promises against their voting records. Team project; I built the LiveView frontend: scorecard, compare, ballot, and live-research pages, plus the design system. | Elixir, Phoenix LiveView |
| [Recipe Sharing + AI Meal Planner](https://github.com/xd-dbug/PRO305) | Team cloud project, where I was the main contributor. Recipe CRUD and auth on Lambda, plus an async SQS → Claude meal-plan pipeline. | Python, AWS Lambda, SQS, RDS, React |
| [RetroGameAPI](https://github.com/xd-dbug/RetroGameAPI) | RESTful API for retro game data | Go |
| [Elden Ring Tracker](https://github.com/xd-dbug/elden-ring-tracker) | Mobile-friendly playthrough tracker that CI deploys to GitHub Pages | React, Vite, Vitest |
| [Notes App](https://github.com/xd-dbug/CSC360) | Desktop notes app built around the Strategy, Observer, and Singleton patterns | C#, GTK#, .NET |

---

## Tech

**Primary:** Rust · Go · C# · Python

**Also:** JavaScript/React · Java · Elixir · SQL · C++

**Infra & tools:** AWS (Lambda, DynamoDB, SQS, SAM) · Docker · PostgreSQL · Redis · RabbitMQ · QEMU · GitHub Actions
