"""Tests d'interface. Chaque test cite la user story qu'il vérifie (docs/user_stories.md)."""

from playwright.sync_api import Page, expect

# Le tableau de Streamlit est dessiné dans un "canvas" : on clique à une position,
# puis on le pilote au clavier. Il expose aussi un tableau invisible (role="grid")
# qui permet de vérifier son contenu.
HAUTEUR_LIGNE = 35  # en pixels, en-tête comprise
ENTREPRISE, POSTE, STATUT = 0, 1, 2


def compteur(page: Page, statut: str):
    return page.get_by_test_id("stMetric").filter(has_text=statut).get_by_test_id("stMetricValue")


def cellule(page: Page, colonne: int, ligne: int):
    # La colonne 0 du tableau sert à cocher les lignes, d'où le + 1.
    return page.get_by_test_id(f"glide-cell-{colonne + 1}-{ligne}")


def ouvrir(page: Page, url: str):
    page.goto(url)
    # le tableau se charge après le reste de la page : on lui laisse plus de temps
    expect(cellule(page, ENTREPRISE, 0)).to_have_text("Atlas Conseil", timeout=30_000)


def selectionner(page: Page, colonne: int, ligne: int):
    """Clique sur la première colonne de la ligne, puis se déplace avec les flèches."""
    tableau = page.get_by_test_id("stDataFrame")
    tableau.click(position={"x": 80, "y": HAUTEUR_LIGNE * (ligne + 1) + HAUTEUR_LIGNE // 2})
    # on attend chaque sélection : sur une machine lente, les touches partiraient trop tôt
    expect(cellule(page, 0, ligne)).to_have_attribute("aria-selected", "true")
    for suivante in range(1, colonne + 1):
        page.keyboard.press("ArrowRight")
        expect(cellule(page, suivante, ligne)).to_have_attribute("aria-selected", "true")


def choisir_statut(page: Page, ligne: int, statut: str):
    selectionner(page, STATUT, ligne)
    page.keyboard.press("Enter")
    page.get_by_role("option", name=statut, exact=True).click()
    expect(cellule(page, STATUT, ligne)).to_have_text(statut)


def enregistrer(page: Page):
    page.get_by_role("button", name="Enregistrer").click()
    expect(page.get_by_text("Enregistré.")).to_be_visible()


def lignes(csv):
    return csv.read_text(encoding="utf-8").splitlines()


def test_us1_compteurs_par_statut(page: Page, url_app):
    ouvrir(page, url_app)
    expect(compteur(page, "Envoyée")).to_have_text("2")
    expect(compteur(page, "Refusée")).to_have_text("1")


def test_us2_retrouver_une_modification_apres_rechargement(page: Page, url_app):
    ouvrir(page, url_app)
    choisir_statut(page, 0, "Envoyée")
    enregistrer(page)

    page.reload()

    expect(cellule(page, STATUT, 0)).to_have_text("Envoyée", timeout=30_000)
    expect(compteur(page, "Envoyée")).to_have_text("3")


def test_us3_ajouter_une_candidature(page: Page, url_app, csv_test):
    ouvrir(page, url_app)
    expect(compteur(page, "À envoyer")).to_have_text("1")

    selectionner(page, ENTREPRISE, 5)  # la ligne vide sous les 5 candidatures
    expect(cellule(page, STATUT, 5)).to_have_text("À envoyer")  # la ligne est créée
    editeur = page.locator("#portal textarea")  # ouvert par le clic sur la ligne vide
    editeur.fill("Delta Conseil")
    editeur.press("Enter")

    expect(cellule(page, ENTREPRISE, 5)).to_have_text("Delta Conseil")
    expect(cellule(page, STATUT, 5)).to_have_text("À envoyer")
    expect(compteur(page, "À envoyer")).to_have_text("2")
    enregistrer(page)
    assert len(lignes(csv_test)) == 7  # en-tête + 6 candidatures
    assert lignes(csv_test)[-1].startswith("Delta Conseil,,À envoyer")


def test_us4_changer_le_statut(page: Page, url_app):
    ouvrir(page, url_app)
    expect(compteur(page, "Envoyée")).to_have_text("2")

    choisir_statut(page, 0, "Envoyée")

    expect(compteur(page, "Envoyée")).to_have_text("3")
    expect(compteur(page, "À envoyer")).to_have_text("0")


def test_us5_entreprise_obligatoire(page: Page, url_app, csv_test):
    ouvrir(page, url_app)
    selectionner(page, ENTREPRISE, 5)  # ajoute une ligne sans saisir d'entreprise
    # le statut par défaut prouve que la ligne a bien été ajoutée à l'écran
    expect(cellule(page, STATUT, 5)).to_have_text("À envoyer")
    enregistrer(page)

    expect(compteur(page, "À envoyer")).to_have_text("1")
    assert len(lignes(csv_test)) == 6  # en-tête + 5 candidatures
