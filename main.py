from fastapi import FastAPI, HTTPException
from schemas import JobCreate
from data import jobs_db

app = FastAPI(title="Job Application Tracker API")


@app.post("/jobs")
def add_job(job: JobCreate):
    job_data = job.dict()
    job_data["id"] = len(jobs_db) + 1
    jobs_db.append(job_data)
    return {"message": "Job added successfully", "job": job_data}

@app.get("/jobs")
def get_jobs():
    return jobs_db

@app.put("/jobs/{job_id}")
def update_job_status(job_id: int, status: str):
    for job in jobs_db:
        if job["id"] == job_id:
            job["status"] = status
            return {"message": "Job status updated", "job": job}
    raise HTTPException(status_code=404, detail="Job not found")

@app.delete("/jobs/{job_id}")
def delete_job(job_id: int):
    for job in jobs_db:
        if job["id"] == job_id:
            jobs_db.remove(job)
            return {"message": "Job deleted successfully"}
    raise HTTPException(status_code=404, detail="Job not found")

@app.get("/jobs/status/{status}")
def filter_jobs(status: str):
    filtered_jobs = [job for job in jobs_db if job["status"] == status]
    return filtered_jobs



