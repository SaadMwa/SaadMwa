<div align="center">

<picture>
  <source media="(max-width: 600px)" srcset="assets/hero-mobile.svg">
  <img src="assets/hero.svg" width="100%" alt="Saad Tariq, Full-Stack Software Engineer. Building scalable applications, intelligent systems, and software that solves real problems.">
</picture>

**Full-Stack Software Engineer &nbsp;|&nbsp; Backend & AI Systems &nbsp;|&nbsp; Founder at Tariq & Co. Tech**

[**Portfolio**](https://saad-portfolio-sigma.vercel.app/) &nbsp;·&nbsp; [**LinkedIn**](https://www.linkedin.com/in/saad-tariq-ab7827336/) &nbsp;·&nbsp; [**Email**](mailto:saadtariq.dev@gmail.com) &nbsp;·&nbsp; [**Résumé**](https://saad-portfolio-sigma.vercel.app/Saad-Tariq-Resume.pdf)

</div>

I build complete products: the interface, the API, the data model and the background work behind them. My main stack is TypeScript, React / Next.js, Node / Express and MongoDB, and I am studying Computer Science alongside it.

**Jump to:** [Projects](#featured-engineering-projects) · [What I focus on](#what-i-focus-on) · [Toolbox](#toolbox) · [Activity](#github-activity) · [Contact](#lets-connect)

<img src="assets/divider.svg" width="100%" alt="">

## Featured engineering projects

### 1. Client Manager

<img src="assets/card-clientmanager.svg" width="100%" alt="Client Manager architecture: React, security layer, Express API, MongoDB">

**Problem:** freelancers lose track of clients, project hours, deadlines and what each project actually earns.

**What I built:** the whole application, a React front end and a TypeScript / Express API.

- JWT sessions in **HttpOnly cookies**, CSRF checks, CORS allow-list and rate limiting on authentication
- Clients, notes, projects and time logs modeled in MongoDB, with indexes on project queries
- Profit metrics per project and a revenue analytics view
- Unit tests for auth, CSRF and validation, plus a Playwright end-to-end suite

`TypeScript` `React` `TanStack Query` `Zod` `Express` `MongoDB` `Playwright`

**[Live demo](https://client-manager-frontend-vwyz.vercel.app)** · **[Frontend code](https://github.com/SaadMwa/ClientManager-frontend)** · **[Backend code](https://github.com/SaadMwa/ClientManager-Backend)**

<details><summary>Interface preview (demo data)</summary><br>
<img src="assets/preview-clientmanager.png" width="100%" alt="Client Manager dashboard showing demo data">
</details>

---

### 2. VidaAI, question paper generator

<img src="assets/card-vidaai.svg" width="100%" alt="VidaAI pipeline: Next.js, Express, BullMQ and Redis, LLM, Socket.IO">

**Problem:** writing structured question papers by hand is slow, and model calls are too slow and unreliable to run inside a web request.

**What I built:** the Next.js front end, the Express API, a separate queue worker and the LLM layer.

- Generation runs as a **BullMQ job**, with status kept in Redis and progress pushed over Socket.IO (Redis adapter)
- **Provider fallback** from OpenAI to Gemini, with timeouts and a prompt-hash response cache
- Model output is validated and normalized before it is saved
- Finished papers export to PDF

`Next.js` `TypeScript` `Express` `MongoDB` `Redis` `BullMQ` `Socket.IO` `Gemini API`

**[Source code](https://github.com/SaadMwa/Vida_AI-)**

<details><summary>Interface preview</summary><br>
<img src="assets/preview-vidaai.png" width="100%" alt="VidaAI assignments screen">
</details>

---

### 3. AI Business Management Platform

<img src="assets/card-business-ai.svg" width="100%" alt="Command flow: plain English, intent and plan, governor, executor, MongoDB">

**Problem:** small stores juggle products, customers, sales and tasks across screens. Here they can also be managed in plain English.

**What I built:** the React app, the Express API and the command pipeline between the model and the database.

- Commands pass through **intent detection, planning and a governance step** before anything runs
- Low-confidence requests are refused, and high-risk actions require confirmation
- JWT authentication, role checks and a dedicated rate limiter for AI requests
- Sales and customer analytics built with MongoDB aggregation pipelines

`TypeScript` `React` `Express` `MongoDB` `Gemini API`

**[Frontend code](https://github.com/SaadMwa/AI-SaaS-Business-Management-Frontend)** · **[Backend code](https://github.com/SaadMwa/AI-SaaS-Business-Management-Backend)**

<details><summary>Interface preview</summary><br>
<img src="assets/preview-business-ai.png" width="100%" alt="Business management dashboard">
</details>

---

### 4. SMTP Classifier

<img src="assets/card-smtp.svg" width="100%" alt="Mail flow: Haraka, classification plugin, local LLM, tagged header, upstream relay">

**Problem:** incoming business mail (quote requests, invoices, booking confirmations) needs sorting before it reaches the next system.

**What I built:** a Haraka SMTP plugin that classifies each message with a locally hosted model and adds a header before relaying it.

- **Circuit breaker**, timeouts, retries and a fallback model, so a slow model is contained
- Result caching, per-connection rate limiting and Prometheus metrics
- Docker Compose setup with integration, failure and performance test scripts

`Node.js` `Haraka` `Ollama` `Docker` `Prometheus`

**[Source code](https://github.com/SaadMwa/SMTP)**

<img src="assets/divider.svg" width="100%" alt="">

## What I focus on

| Capability | Where to see it |
|---|---|
| End-to-end web applications | [Client Manager](https://github.com/SaadMwa/ClientManager-Backend): UI, API, database, tests |
| API design and application structure | [Client Manager API](https://github.com/SaadMwa/ClientManager-Backend/tree/HEAD/src): routes, controllers, middleware, models |
| Authentication and authorization | Cookie sessions and CSRF in Client Manager, role checks in the Business Platform |
| Data modeling | Indexed per-user models and aggregation pipelines |
| Real-time communication | [Socket.IO progress updates](https://github.com/SaadMwa/Vida_AI-/tree/HEAD/backend/src/socket) in VidaAI |
| Background and asynchronous work | [BullMQ worker](https://github.com/SaadMwa/Vida_AI-/blob/HEAD/backend/src/queue/worker.ts) in VidaAI |
| Practical AI integration | [Governed agent pipeline](https://github.com/SaadMwa/AI-SaaS-Business-Management-Backend/tree/HEAD/src/agent-core), provider fallback, local LLMs |
| Deployment and infrastructure | Vercel deployments, Docker Compose and metrics in the SMTP Classifier |

<img src="assets/divider.svg" width="100%" alt="">

## Toolbox

<picture>
  <source media="(max-width: 600px)" srcset="assets/stack-mobile.svg">
  <img src="assets/stack.svg" width="100%" alt="Languages: JavaScript, TypeScript, Python. Frontend: React, Next.js, HTML, CSS, Tailwind CSS. Backend: Node.js, Express.js, REST APIs, JWT authentication, WebSockets. Data: MongoDB, PostgreSQL, Redis, BullMQ. Tools: Docker, Git. AI: Gemini API, LLM integration.">
</picture>

## Leadership

**Founder & CEO, [Tariq & Co. Tech](https://tariq-co-tech.vercel.app/)**. I lead a technology initiative focused on full-stack development, business applications, CRM and management systems, AI integration and workflow automation.

<img src="assets/divider.svg" width="100%" alt="">

## GitHub activity

<img src="assets/stats.svg" width="100%" alt="Public contributions over the last year and languages used in the featured projects">

<img src="https://raw.githubusercontent.com/SaadMwa/SaadMwa/output/snake.svg" width="100%" alt="Animation of a snake moving across the contribution graph">

## Let's connect

Interested in discussing engineering opportunities, software projects, or collaboration? Let's connect.

**[saadtariq.dev@gmail.com](mailto:saadtariq.dev@gmail.com)** &nbsp;·&nbsp; [LinkedIn](https://www.linkedin.com/in/saad-tariq-ab7827336/) &nbsp;·&nbsp; [Portfolio](https://saad-portfolio-sigma.vercel.app/) &nbsp;·&nbsp; [GitHub](https://github.com/SaadMwa)
