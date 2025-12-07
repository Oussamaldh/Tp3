import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

@pytest.fixture
def driver():
    """
    Fixture pour initialiser et configurer le WebDriver Chrome.
    Cette fonction s'exécute avant chaque test et nettoie après.
    """
   
    driver = webdriver.Chrome()
    driver.maximize_window()
    
    
    yield driver
    
    driver.quit()

def test_example_domain(driver):
    """
    Test pour vérifier que le site Example Domain s'ouvre correctement
    et contient le titre attendu.
    """
    
    driver.get("https://www.example.com")
    
   
    assert "Example Domain" in driver.title
    print(f" Test réussi! Titre de la page: {driver.title}")