"""Background worker: processes the transactional outbox and refreshes warehouse aggregates.

Run with: python -m app.worker
The API also processes the outbox in-process for local dev, so this worker is
for Compose and cloud deployments where async work runs separately.
"""

import time

from . import models  # noqa: F401  (register tables)
from .db import Base, SessionLocal, engine
from .services import process_outbox, refresh_warehouse


def run_once() -> dict:
    db = SessionLocal()
    try:
        processed = process_outbox(db)
        refresh_warehouse(db)
        db.commit()
        return {"processed_events": processed}
    finally:
        db.close()


def main(poll_seconds: int = 10) -> None:
    Base.metadata.create_all(bind=engine)
    print("InsureAI worker started, polling outbox", flush=True)
    while True:
        try:
            result = run_once()
            if result["processed_events"]:
                print(f"Processed {result['processed_events']} outbox events", flush=True)
        except Exception as exc:  # keep the worker alive, surface the error in logs
            print(f"Worker error: {exc}", flush=True)
        time.sleep(poll_seconds)


if __name__ == "__main__":
    main()
