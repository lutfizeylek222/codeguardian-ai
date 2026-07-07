from pathlib import Path
import subprocess
import zipfile
import requests
import re
 
from git import Repo
 
 
def extract_zip(zip_path, extract_to):
    """
    ZIP dosyasını belirtilen klasöre çıkarır.
    """
    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall(extract_to)
 
    return extract_to
 
 
def clone_repository(github_url, clone_to):
    """
    GitHub repository'sini belirtilen klasöre klonlar.
    """
    Repo.clone_from(
        github_url,
        clone_to
    )
 
    return clone_to
 
 
def find_python_files(project_path):
    """
    Proje klasörü içindeki tüm Python dosyalarını bulur.
    """
    python_files = []
 
    for file in Path(project_path).rglob("*.py"):
        python_files.append(str(file))
 
    return python_files
 
 
def run_pylint(file_path):
    """
    Verilen Python dosyasında Pylint analizi çalıştırır.
    """
    result = subprocess.run(
        ["pylint", file_path],
        capture_output=True,
        text=True
    )
 
    return result.stdout
 
 
def run_bandit(file_path):
    """
    Verilen Python dosyasında Bandit güvenlik analizi çalıştırır.
    """
    result = subprocess.run(
        ["bandit", "-r", file_path],
        capture_output=True,
        text=True
    )
 
    return result.stdout
 
 
def run_radon(file_path):
    """
    Verilen Python dosyasında Radon Cyclomatic Complexity analizi çalıştırır.
    """
    result = subprocess.run(
        ["radon", "cc", file_path],
        capture_output=True,
        text=True
    )
 
    return result.stdout
 
 
def analyze_project(project_path):
    """
    Projedeki tüm Python dosyalarını analiz eder.
    """
 
    files = find_python_files(project_path)
 
    pylint_result = ""
    bandit_result = ""
    radon_result = ""
 
    for file in files:
 
        pylint_result += f"\n===== {file} =====\n"
        pylint_result += run_pylint(file)
 
        bandit_result += f"\n===== {file} =====\n"
        bandit_result += run_bandit(file)
 
        radon_result += f"\n===== {file} =====\n"
        radon_result += run_radon(file)
 
    return {
        "pylint": pylint_result,
        "bandit": bandit_result,
        "radon": radon_result,
    }
 
 
def run_ai_analysis(
    pylint_report,
    bandit_report,
    radon_report,
    language="en",
):
    """
    Ollama HTTP API kullanarak AI analizi yapar.
    Desteklenen diller:
    - en : English
    - tr : Türkçe
    - ru : Русский
    """

    language_prompts = {
        "en": "Write the entire report in English.",
        "tr": "Raporun tamamını Türkçe yaz.",
        "ru": "Напиши весь отчёт на русском языке.",
    }

    language_instruction = language_prompts.get(
        language,
        language_prompts["en"]
    )

    prompt = f"""
You are a senior Python software engineer.

Analyze the following reports.

Pylint:
{pylint_report}

Bandit:
{bandit_report}

Radon:
{radon_report}

{language_instruction}

The report must include:

1. Code Quality
2. Security
3. Complexity
4. Suggestions for Improvement
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "codellama",
            "prompt": prompt,
            "stream": False,
        },
        timeout=300,
    )

    response.raise_for_status()

    ai_text = response.json()["response"]

    ansi_escape = re.compile(
        r"\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])"
    )

    ai_text = ansi_escape.sub("", ai_text)

    return ai_text.strip()
 
 
# ==========================================================
# SCORING
# ==========================================================
 
def _extract_pylint_score(pylint_report):
    """
    Pylint raporundaki "rated at X.XX/10" ifadesinden puanı çeker.
    Birden fazla dosya varsa ortalamasını alır.
    """
    matches = re.findall(
        r"rated at (-?\d+\.\d+)/10",
        pylint_report
    )
 
    if not matches:
        return 0.0
 
    scores = [float(m) for m in matches]
 
    return round(sum(scores) / len(scores), 2)
 
 
def _extract_bandit_score(bandit_report):
    """
    Bandit raporundaki Severity: High/Medium/Low sayılarına göre
    ağırlıklı bir güvenlik puanı (10 üzerinden) hesaplar.
    Bulgu sayısı arttıkça puan düşer, High bulgular puanı daha çok düşürür.
    """
    high = len(re.findall(r"Severity:\s*High", bandit_report))
    medium = len(re.findall(r"Severity:\s*Medium", bandit_report))
    low = len(re.findall(r"Severity:\s*Low", bandit_report))
 
    penalty = (high * 3) + (medium * 1.5) + (low * 0.5)
 
    score = 10 - penalty
 
    return round(max(score, 0.0), 2)
 
 
def _extract_radon_score(radon_report):
    """
    Radon raporundaki (A), (B), (C), (D), (E), (F) harf notlarını
    sayısal karşılıklara çevirip ortalamasını alır.
    """
    grade_map = {
        "A": 10,
        "B": 8,
        "C": 6,
        "D": 4,
        "E": 2,
        "F": 0,
    }
 
    grades = re.findall(r"\(([A-F])\)", radon_report)
 
    if not grades:
        return 10.0
 
    values = [grade_map[g] for g in grades]
 
    return round(sum(values) / len(values), 2)
 
 
def calculate_scores(pylint_report, bandit_report, radon_report):
    """
    Pylint, Bandit ve Radon raporlarından puanları hesaplar
    ve genel bir ortalama (overall_score) döner.
    """

    pylint_score = _extract_pylint_score(pylint_report)
    bandit_score = _extract_bandit_score(bandit_report)
    radon_score = _extract_radon_score(radon_report)

    overall_score = round(
        (pylint_score + bandit_score + radon_score) / 3,
        2
    )

    return {
        "pylint_score": pylint_score,
        "bandit_score": bandit_score,
        "radon_score": radon_score,
        "overall_score": overall_score,
    }