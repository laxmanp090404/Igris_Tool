import json
import os  # <-- THIS IS THE FIX
from fastapi import FastAPI, HTTPException
from .models import ScanRequest
from . import scanner

app = FastAPI(title="Stage 1 Security Analyzer")

@app.get("/")
def read_root():
    return {"message": "Security Analyzer API is running."}

@app.post("/analyze/stage1")
async def analyze_codebase(request: ScanRequest):
    repo_path = request.repo_path
    # The path is relative to the container's WORKDIR (/code)
    if not os.path.isdir(repo_path):
        raise HTTPException(status_code=400, detail=f"Invalid repository path inside container: {repo_path}")

    sca_results = scanner.run_sca_scan(repo_path)
    sast_results = scanner.run_sast_scan(repo_path)

    initial_sast_findings = sast_results.get("results", [])
    refined_sast_findings = scanner.reduce_false_positives(initial_sast_findings)

    final_report = {
        "sca_vulnerabilities": sca_results.get("Results", []),
        "sast_findings_refined": refined_sast_findings,
        "sast_findings_original_count": len(initial_sast_findings),
        "sast_findings_refined_count": len(refined_sast_findings)
    }

    # Save the report inside the container's reports directory
    report_path = os.path.join("reports", "stage1_report.json")
    with open(report_path, "w") as f:
        json.dump(final_report, f, indent=4)
    print(f"Report saved to {report_path}")

    return final_report
