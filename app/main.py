from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .database import SessionLocal, engine
from .models import Job, Base
from .scraper import fetch_jobs

Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/jobs")
def list_jobs(db: Session = Depends(get_db)):
    return db.query(Job).all()


@app.post("/scrape")
def scrape_jobs(db: Session = Depends(get_db)):
    jobs_data = fetch_jobs()

    for job_data in jobs_data:
        existing_job = db.query(Job).filter_by(url=job_data["url"]).first()
        if not existing_job:
            job = Job(**job_data)
            db.add(job)

    db.commit()
    return {"message": f"Scraped and stored {len(jobs_data)} jobs."}
