from pathlib import Path
import zipfile
import subprocess


def extract_zip(zip_path, extract_to):
    """
    ZIP dosyasını belirtilen klasöre çıkarır.
    """
    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall(extract_to)

    return extract_to


def find_python_files(project_path):
    """
    Proje klasörü içindeki tüm Python dosyalarını bulur.
    """
    python_files = []

    for file in Path(project_path).rglob("*.py"):
        python_files.append(str(file))

    return python_files


def run_pylint(file_path):
    result = subprocess.run(
        ["pylint", file_path],
        capture_output=True,
        text=True
    )

    return result.stdout


def run_bandit(file_path):
    result = subprocess.run(
        ["bandit", "-r", file_path],
        capture_output=True,
        text=True
    )

    return result.stdout


def run_radon(file_path):
    """
    Radon ile Cyclomatic Complexity analizi yapar.
    """
    result = subprocess.run(
        ["radon", "cc", file_path],
        capture_output=True,
        text=True
    )

    return result.stdout