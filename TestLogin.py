from selenium import webdriver
from selenium.webdriver.common.by import By
import time


driver = webdriver.Chrome()

try:
    
    driver.get("https://www.saucedemo.com/")
    
    
    username_field = driver.find_element(By.ID, "user-name")
    username_field.send_keys("standard_user")
    
    
    password_field = driver.find_element(By.ID, "password")
    password_field.send_keys("secret_sauce")
    
   
    login_button = driver.find_element(By.ID, "login-button")
    login_button.click()
    
    
    time.sleep(2)
    
   
    try:
        products_title = driver.find_element(By.CLASS_NAME, "title")
        assert products_title.text == "Products", "La connexion a échoué"
        print(" L'authentification a réussi - Le test a réussi!")
        
       
        assert "inventory.html" in driver.current_url, "L'URL ne correspond pas à la page d'inventaire"
        print(" URL correcte - Redirection réussie!")
        
    except AssertionError as e:
        print(f" Erreur de vérification: {e}")
    except Exception as e:
        print(f" Erreur lors de la localisation des éléments: {e}")
    
    time.sleep(3)
    
finally:
    
    driver.quit()
    print("Navigateur fermé")