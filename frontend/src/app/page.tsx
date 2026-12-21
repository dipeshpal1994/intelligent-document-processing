"use client";

import { FormEvent, useState } from "react";

const sample = `{"file_name":"invoice-1001.txt","content":"INVOICE 1001 Total: $245.50 Vendor: Acme Ltd","document_type":"invoice"}`;

export default function Home() {
  const [payload, setPayload] = useState(sample);
  const [result, setResult] = useState("Run a request to inspect the response.");
  const [loading, setLoading] = useState(false);

  async function submit(event: FormEvent) {
    event.preventDefault();
    setLoading(true);
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000"}/v1/documents`, {
        method: "POST",
        headers: { "content-type": "application/json", "x-api-key": "local-development-key" },
        body: payload,
      });
      const body = await response.json();
      setResult(JSON.stringify(body, null, 2));
    } catch (error) {
      setResult(JSON.stringify({ error: String(error) }, null, 2));
    } finally { setLoading(false); }
  }

  return <main>
    <header><span className="badge">AI PORTFOLIO</span><h1>Intelligent Document Processing Platform</h1><p>OCR, classification, structured extraction, confidence routing, human review, and searchable document operations.</p></header>
    <section className="grid">
      <form className="card" onSubmit={submit}>
        <h2>API Workbench</h2><label htmlFor="payload">JSON request</label>
        <textarea id="payload" value={payload} onChange={event => setPayload(event.target.value)} rows={15} />
        <button disabled={loading}>{loading ? "Running…" : "Process Document"}</button>
      </form>
      <article className="card"><h2>Result</h2><pre>{result}</pre></article>
    </section>
    <section className="card architecture"><h2>Production design</h2><p>FastAPI, Next.js, OCR, document classification, structured extraction, confidence thresholds, human review, workflow orchestration.</p><p><strong>AWS:</strong> S3, Textract, Comprehend, Lambda, Step Functions, SQS, DynamoDB, OpenSearch, KMS.</p><p><strong>Azure:</strong> Blob Storage, Azure AI Document Intelligence, Functions, Service Bus, Cosmos DB, AI Search, Key Vault.</p></section>
  </main>;
}
