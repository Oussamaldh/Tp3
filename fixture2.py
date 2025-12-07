import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

@pytest.fixture
def driver():
    """
    Fixture pour initialiser et configurer le WebDriver Chrome.
    """
    # Setup: Initialiser le driver
    driver = webdriver.Chrome()
    driver.maximize_window()
    
    # Yield: Fournir le driver au test
    yield driver
    
    # Teardown: Fermer le navigateur après le test
    driver.quit()

def test_todo_app(driver):
    """
    Test pour vérifier les fonctionnalités de l'application Todo:
    - Sélectionner les deux premiers checkboxes
    - Ajouter un nouveau todo 'LambdaTest'
    - Vérifier que le texte a été ajouté
    """
    # Aller à l'URL de l'application Todo
    driver.get("https://lambdatest.github.io/sample-todo-app/")
    
    # Attendre que la page se charge
    time.sleep(1)
    
    # Sélectionner les deux premiers checkboxes
    # Premier checkbox
    first_checkbox = driver.find_element(By.NAME, "li1")
    if not first_checkbox.is_selected():
        first_checkbox.click()
    print(" Premier checkbox sélectionné")
    
    # Deuxième checkbox
    second_checkbox = driver.find_element(By.NAME, "li2")
    if not second_checkbox.is_selected():
        second_checkbox.click()
    print(" Deuxième checkbox sélectionné")
    
    # Vérifier que les checkboxes sont bien sélectionnés
    assert first_checkbox.is_selected(), "Le premier checkbox n'est pas sélectionné"
    assert second_checkbox.is_selected(), "Le deuxième checkbox n'est pas sélectionné"
    
    time.sleep(1)
    
    # Écrire 'LambdaTest' dans la zone de texte
    text_input = driver.find_element(By.ID, "sampletodotext")
    text_input.clear()  # Nettoyer le champ au cas où
    text_input.send_keys("LambdaTest")
    print(" Texte 'LambdaTest' saisi dans la zone de texte")
    
    time.sleep(1)
    
    # Cliquer sur le bouton Add
    add_button = driver.find_element(By.ID, "addbutton")
    add_button.click()
    print(" Bouton 'Add' cliqué")
    
    time.sleep(1)
    
    # Vérifier si le texte a été ajouté dans la liste
    # Le nouveau todo devrait être dans un élément <li> avec le texte 'LambdaTest'
    try:
        # Rechercher tous les éléments de la liste
        todo_items = driver.find_elements(By.XPATH, "//ul[@class='list-unstyled']/li/span")
        
        # Vérifier si 'LambdaTest' est dans la liste
        todo_texts = [item.text for item in todo_items]
        print(f"Todos actuels dans la liste: {todo_texts}")
        
        assert "LambdaTest" in todo_texts, "Le texte 'LambdaTest' n'a pas été ajouté à la liste"
        print(" TEST RÉUSSI: Le texte 'LambdaTest' a bien été ajouté à la liste!")
        
    except AssertionError as e:
        print(f" ÉCHEC DU TEST: {e}")
        raise
    except Exception as e:
        print(f" ERREUR lors de la vérification: {e}")
        raise
    
    time.sleep(2)