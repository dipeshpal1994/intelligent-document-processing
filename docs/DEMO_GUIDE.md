# Interview Demo Guide: Intelligent Document Processing Platform

## Objective

Demonstrate a credible product and engineering story in 12–15 minutes: problem, architecture, working workflow, code quality, cloud deployment, safety, observability, scaling and trade-offs. Rehearse from a clean terminal and use synthetic data.

## Before the interview

1. Run `make test`, `make lint`, `make frontend-check`.
2. Run `docker compose up -d --build` and `python scripts/smoke_test.py`.
3. Open the UI, API docs, architecture guide and one key source file in separate tabs.
4. Reset demo state by restarting the backend.
5. Prepare a fallback screenshot or recorded response, but lead with the live system.
6. Verify no credentials, personal data, unrelated browser tabs or noisy notifications are visible.

## Suggested narrative

**Minute 0–2 — problem and requirements.** Explain extracting validated structured records from documents with confidence-based human review. State users, business outcome, trust boundary and one latency/availability/quality SLO.

**Minute 2–4 — architecture.** Trace browser → FastAPI → domain service → managed provider/data/queue boundary → telemetry. Explain why the local adapter is deterministic and how production uses S3, EventBridge or SQS, Step Functions, Textract, Bedrock, ECS or Lambda, DynamoDB or Aurora, KMS and CloudWatch or Blob Storage, Event Grid or Service Bus, Durable Functions, Azure AI Document Intelligence, Azure OpenAI, Container Apps, Cosmos DB or PostgreSQL and Monitor.

**Minute 4–8 — live workflow.** Run the curl sequence in `GETTING_STARTED.md` or perform the same steps in the UI. Explain validation, authentication, state transition and expected evidence. A readable invoice is completed with extracted fields; low-confidence content is marked `needs_review`, and review records the reviewer.

**Minute 8–10 — code and tests.** Show one Pydantic model, route, domain method and test. Explain separation of concerns and how you would add object-storage uploads, malware scanning, OCR adapters, schema registry, asynchronous workers, reviewer UI and golden-dataset evaluation.

**Minute 10–12 — production depth.** Discuss unsupported formats, OCR corruption, schema drift, malicious files, duplicate uploads, low-confidence extraction and review-queue saturation. Show the production checklist, one alert and rollback approach. Mention evaluation metrics: field precision/recall, exact match, normalized edit distance, confidence calibration, straight-through-processing rate and reviewer correction rate.

**Minute 12–15 — scale and trade-offs.** Discuss pages per minute, file size, OCR latency, extraction tokens, review backlog, document retention and batch concurrency. Compare AWS/Azure mapping, synchronous versus asynchronous processing, managed service versus portability, cost versus quality and consistency versus availability.

## Questions you should answer crisply

- What is real locally and what is a documented production boundary?
- Why FastAPI and Next.js? Where would they stop being sufficient?
- How are identity, tenant isolation, secrets and sensitive data handled?
- What makes retries safe? Where are idempotency keys stored?
- How do you measure software reliability separately from AI quality?
- How do you prevent a model from taking an unauthorized consequential action?
- Which dependency dominates latency and cost, and how do you control it?
- What happens during a provider outage or bad model release?
- How do you deploy, observe, canary and roll back?
- What would you build next with two more weeks?

## Honest positioning

Say: “The repository runs end to end using deterministic local adapters, which keeps the demonstration reproducible and the test suite reliable. The production architecture and provider boundaries are implemented as an engineering plan; a real launch would provision and validate organization-specific identity, networking, persistence, managed AI services, evaluation gates and operational ownership.”

Do not claim unmeasured latency, users, accuracy or savings. Convert suggested resume bullets into quantified claims only after running deployments and retaining evidence.

## Resume bullet template

“Designed and implemented a full-stack Intelligent Document Processing Platform using Python/FastAPI and Next.js, with automated tests, Docker/Kubernetes, AWS/Azure infrastructure foundations, AI evaluation, security controls, observability and rollback runbooks; demonstrated submit an invoice, extract schema-bound fields, route uncertain results to review, and save corrected values with reviewer provenance.”

Add verified scale, quality and outcome numbers when available.
