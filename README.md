<p align="center">
  <img src="assets/banner.svg" alt="Damian Swiney: a cartoon seal balancing a ball under a dusk sky" width="100%">
</p>

<p align="center">
  <img src="assets/aizen.gif" alt="Aizen from Bleach" width="480">
</p>

<p align="center">
  <a href="https://xd-dbug.github.io"><img src="https://img.shields.io/badge/Portfolio-xd--dbug.github.io-ff8fb4?style=flat&logo=githubpages&logoColor=white" alt="Portfolio"></a>
  <a href="https://www.linkedin.com/in/damian-swiney-4251b0292/"><img src="https://img.shields.io/badge/LinkedIn-7b3f8c?style=flat&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
</p>

## Hai, I'm Damian

I'm a Software Engineering student at Neumont University! A lot of what I build is to prove that I can. That's how I ended up writing my own operating system! I like solving problems I run into in real life, and I like learning whatever it takes to solve them.

```text
seal> fetch

                   ___
                 //   \\       damian@github
                ||=====||      -------------
                 \\___//       OS         Arch Linux
                  ./O          Why        I want to build my stupid ideas someday
              ___/ //|\\       Uni        SWE @ Neumont
             / o    /}         Learning   cloud engineering, chess, PHP
            (       /          Loves      Pinnipeds, Anime, Electronics,
            \      /                      fixing problems I run into
            |     (            Anime      Bleach, Shangri-La Frontier, Overlord
            |      \           Uptime     still compiling...
            )       \
           /         \
         /            )
       /              |
     //             / /
   /       ___(    ,| \
 /       /    \     |  \
(      /  /   /\     \  \
\\   /___ _-_//'|     |  |
 \\_______-/     \     \  \
                  \-_-_-_-_-
```

### 🌸 right now

- ☁️ learning **cloud engineering** (AWS and Google Cloud)
- 🦭 teaching **SealOS** to run more than one program at a time
- 🧩 turning everyday annoyances into side projects (see: [Virtual Line](https://github.com/xd-dbug/virtual-line), because lines are too long)

---

## 🦭 featured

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

## 📦 more stuff I've built

| Project | What it does | Stack |
|---|---|---|
| [Conference Clash Resolver](https://github.com/xd-dbug/cnh-hackathon) | Hackathon build: finds conflicts among the KubeCon talks you star and suggests similar talks that don't conflict, using hybrid semantic search over 328 talks. Traced with OpenTelemetry. | React, Node, Elasticsearch, OpenTelemetry, Kubernetes |
| [Polticool](https://github.com/thenatespack/politicool) | Utah voter guide that grades candidates' promises against their voting records. Team project; I built the LiveView frontend: scorecard, compare, ballot, and live-research pages, plus the design system. | Elixir, Phoenix LiveView |
| [Recipe Sharing + AI Meal Planner](https://github.com/xd-dbug/PRO305) | Team cloud project, where I was the main contributor. Recipe CRUD and auth on Lambda, plus an async SQS → Claude meal-plan pipeline. | Python, AWS Lambda, SQS, RDS, React |
| [RetroGameAPI](https://github.com/xd-dbug/RetroGameAPI) | RESTful API for retro game data | Go |
| [Elden Ring Tracker](https://github.com/xd-dbug/elden-ring-tracker) | Mobile-friendly playthrough tracker that CI deploys to GitHub Pages | React, Vite, Vitest |
| [Notes App](https://github.com/xd-dbug/CSC360) | Desktop notes app built around the Strategy, Observer, and Singleton patterns | C#, GTK#, .NET |

---

## 🛠️ tools I reach for

<p align="center">
  <img src="https://skillicons.dev/icons?i=rust,go,cs,py,js,react,elixir,flutter&theme=dark" alt="Rust, Go, C#, Python, JavaScript, React, Elixir, Flutter"><br>
  <img src="https://skillicons.dev/icons?i=aws,docker,postgres,githubactions,linux,neovim&theme=dark" alt="AWS, Docker, PostgreSQL, GitHub Actions, Linux, Neovim">
</p>

---

<p align="center">🦭 thanks for stopping by! 🌸</p>
