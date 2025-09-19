# app/models.py
from pydantic import BaseModel

class ScanRequest(BaseModel):
    # The path inside the container where the repo is mounted
    repo_path: str