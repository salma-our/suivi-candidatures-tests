# Suivi de candidatures : du besoin aux tests automatisés

User stories, plan de test et tests d'interface (Python, pytest, Playwright) sur une application Streamlit.
Les données sont fictives.

## Lancer

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
pytest --html=rapport.html --self-contained-html
```

Pour voir le navigateur pendant les tests : `pytest --headed --slowmo 500`

## Documents
- [User stories](docs/user_stories.md)
- [Plan de test](docs/plan_de_test.md)
