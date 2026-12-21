from __future__ import annotations

import re
from dataclasses import asdict, dataclass
from uuid import uuid4


@dataclass
class Document:
    document_id: str
    file_name: str
    document_type: str
    fields: dict[str, str]
    confidence: float
    status: str


class DocumentService:
    def __init__(self) -> None:
        self._documents: dict[str, Document] = {}

    def process(self, file_name: str, content: str, document_type: str) -> dict[str, object]:
        fields: dict[str, str] = {}
        invoice = re.search(r"invoice\s+(\w+)", content, re.IGNORECASE)
        total = re.search(r"total:\s*\$?([0-9,.]+)", content, re.IGNORECASE)
        vendor = re.search(r"vendor:\s*([^\n]+)", content, re.IGNORECASE)
        if invoice:
            fields["invoice_number"] = invoice.group(1)
        if total:
            fields["total"] = total.group(1)
        if vendor:
            fields["vendor"] = vendor.group(1).strip()
        expected = 3 if document_type == "invoice" else 1
        confidence = min(0.99, len(fields) / expected)
        status = "completed" if confidence >= 0.8 else "needs_review"
        document = Document(str(uuid4()), file_name, document_type, fields, confidence, status)
        self._documents[document.document_id] = document
        return asdict(document)

    def review(self, document_id: str, fields: dict[str, str], reviewer: str) -> dict[str, object]:
        document = self._documents[document_id]
        document.fields = fields
        document.confidence = 1.0
        document.status = f"approved_by:{reviewer}"
        return asdict(document)
