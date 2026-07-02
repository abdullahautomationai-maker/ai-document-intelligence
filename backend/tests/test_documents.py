import io
import pytest
from fastapi.testclient import TestClient


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "AI Document Intelligence Platform is running!"


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_list_documents_empty(client):
    response = client.get("/documents/")
    assert response.status_code == 200
    assert response.json() == []


def test_upload_non_pdf(client):
    fake_file = io.BytesIO(b"this is not a pdf")
    response = client.post(
        "/documents/upload",
        files={"file": ("test.txt", fake_file, "text/plain")}
    )
    assert response.status_code == 400
    assert "Only PDF files are allowed" in response.json()["detail"]


def test_upload_pdf(client):
    # Minimal valid PDF content
    fake_pdf = io.BytesIO(b"%PDF-1.4 fake pdf content")
    response = client.post(
        "/documents/upload",
        files={"file": ("test.pdf", fake_pdf, "application/pdf")}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "queued"
    assert "document_id" in data


def test_get_document(client):
    fake_pdf = io.BytesIO(b"%PDF-1.4 fake pdf content")
    upload = client.post(
        "/documents/upload",
        files={"file": ("test.pdf", fake_pdf, "application/pdf")}
    )
    doc_id = upload.json()["document_id"]

    response = client.get(f"/documents/{doc_id}")
    assert response.status_code == 200
    assert response.json()["id"] == doc_id


def test_get_document_not_found(client):
    response = client.get("/documents/99999")
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()


def test_search_documents(client):
    fake_pdf = io.BytesIO(b"%PDF-1.4 fake pdf content")
    client.post(
        "/documents/upload",
        files={"file": ("myreport.pdf", fake_pdf, "application/pdf")}
    )

    response = client.get("/documents/?search=myreport")
    assert response.status_code == 200
    assert len(response.json()) >= 1
    assert "myreport" in response.json()[0]["filename"]


def test_search_no_results(client):
    response = client.get("/documents/?search=nonexistentfile123")
    assert response.status_code == 200
    assert response.json() == []


def test_delete_document(client):
    fake_pdf = io.BytesIO(b"%PDF-1.4 fake pdf content")
    upload = client.post(
        "/documents/upload",
        files={"file": ("todelete.pdf", fake_pdf, "application/pdf")}
    )
    doc_id = upload.json()["document_id"]

    response = client.delete(f"/documents/{doc_id}")
    assert response.status_code == 200
    assert "deleted" in response.json()["message"].lower()


def test_delete_document_not_found(client):
    response = client.delete("/documents/99999")
    assert response.status_code == 404


def test_ask_question_not_completed(client):
    fake_pdf = io.BytesIO(b"%PDF-1.4 fake pdf content")
    upload = client.post(
        "/documents/upload",
        files={"file": ("test.pdf", fake_pdf, "application/pdf")}
    )
    doc_id = upload.json()["document_id"]

    response = client.post(
        f"/documents/{doc_id}/ask",
        json={"question": "What is this about?"}
    )
    assert response.status_code == 400