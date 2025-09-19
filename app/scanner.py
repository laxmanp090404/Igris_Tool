# app/scanner.py
import json
import subprocess
import os
import google.generativeai as genai

# Configure the Gemini model from environment variables
try:
    genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
    gemini_model = genai.GenerativeModel('gemini-1.5-flash')
except Exception:
    gemini_model = None

def run_sca_scan(path: str) -> dict:
    """Runs Trivy SCA scan on a given directory."""
    print(f"Running SCA scan on {path}...")
    command = ["trivy", "fs", "--format", "json", "--quiet", path]
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode == 0 and result.stdout:
        return json.loads(result.stdout)
    print(f"Trivy Error: {result.stderr}")
    return {"error": "SCA scan failed", "details": result.stderr}

def run_sast_scan(path: str) -> dict:
    """Runs Semgrep SAST scan on a given directory."""
    print(f"Running SAST scan on {path}...")
    config = "p/ci"
    command = ["semgrep", "scan", f"--config={config}", "--json", path]
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode in [0, 1] and result.stdout: # Semgrep exits 1 on findings
        return json.loads(result.stdout)
    print(f"Semgrep Error: {result.stderr}")
    return {"error": "SAST scan failed", "details": result.stderr}

def reduce_false_positives(sast_findings: list) -> list:
    """Uses Gemini to filter likely false positives from SAST findings."""
    if not gemini_model:
        print("Warning: Gemini model not configured. Skipping false positive reduction.")
        return sast_findings
    if not sast_findings:
        return []

    print("Sending SAST findings to Gemini for false positive reduction...")
    prompt = f"""
    You are a senior security engineer reviewing a Semgrep SAST scan JSON output.
    Identify and remove likely false positives (e.g., findings in test files, example code, or low-impact issues).
    Return ONLY the valid JSON array of the findings that are likely true positives. Do not add explanations or any text outside the JSON array.

    Original Findings:
    {json.dumps(sast_findings, indent=2)}
    """
    try:
        response = gemini_model.generate_content(prompt)
        cleaned_response = response.text.strip().replace("```json", "").replace("```", "")
        return json.loads(cleaned_response)
    except (json.JSONDecodeError, Exception) as e:
        print(f"Error processing Gemini response: {e}. Returning original findings.")
        return sast_findings