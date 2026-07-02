from app.celery_app import celery_app
from app.database import SessionLocal
from app.models.document import Document
from app.services.pdf_extractor import extract_text_from_pdf
from app.services import ai_service
from app.services.email_service import send_completion_email
from app.logger import logger


@celery_app.task(name="app.tasks.process_document")
def process_document(document_id: int):
    db = SessionLocal()
    try:
        doc = db.query(Document).filter(Document.id == document_id).first()
        if not doc:
            logger.error(f"Document {document_id} not found")
            return

        # Step 1: Extract text
        logger.info(f"[{document_id}] Extracting text...")
        doc.status = "extracting_text"
        db.commit()

        extracted_text = extract_text_from_pdf(doc.filepath)
        doc.extracted_text = extracted_text

        if not extracted_text:
            doc.status = "failed"
            doc.error_message = "Could not extract text from PDF"
            db.commit()
            logger.warning(f"[{document_id}] No text extracted")
            return

        db.commit()

        # Step 2: Generate summary
        logger.info(f"[{document_id}] Generating summary...")
        doc.status = "generating_summary"
        db.commit()
        doc.summary = ai_service.generate_summary(extracted_text)
        db.commit()

        # Step 3: Generate all metadata in one call
        logger.info(f"[{document_id}] Generating key points and metadata...")
        doc.status = "generating_keypoints"
        db.commit()

        metadata = ai_service.generate_all_metadata(extracted_text)
        doc.key_points = metadata.get("key_points", [])
        doc.keywords = metadata.get("keywords", [])
        doc.important_dates = metadata.get("important_dates", [])
        doc.people_mentioned = metadata.get("people_mentioned", [])
        db.commit()

        # Step 4: Mark completed
        doc.status = "completed"
        db.commit()
        logger.info(f"[{document_id}] Processing completed successfully")

        # Step 5: Send email notification
        try:
            send_completion_email(doc)
        except Exception as e:
            logger.warning(f"[{document_id}] Email failed: {e}")

    except Exception as e:
        logger.error(f"[{document_id}] Processing failed: {e}")
        doc.status = "failed"
        doc.error_message = str(e)
        db.commit()
    finally:
        db.close()