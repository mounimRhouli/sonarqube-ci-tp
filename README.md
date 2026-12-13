# sonarqube-ci-tp

Projet du TP5 — Analyse de la qualité du code avec SonarQube Cloud et GitHub Actions.

## Arborescence

```text
sonarqube-ci-tp/
├── src/
│   ├── __init__.py
│   └── calculator.py
├── tests/
│   └── test_calculator.py
├── requirements.txt
├── .gitignore
├── README.md
├── sonar-project.properties
└── .github/workflows/ci.yml
```

## Lancer les tests

```bash
python -m pip install -r requirements.txt
python -m pytest -v
python -m pytest --cov=src --cov-branch --cov-report=term-missing --cov-report=xml:coverage.xml
```
