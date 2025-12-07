from selenium import webdriver
import time

driver = webdriver.Chrome()

try:
    
    driver.get("https://www.all4test.fr/")
    
    
    print("Le site Web a été ouvert avec succès!")
    
   
    time.sleep(5)
    
finally:
   
    driver.quit()
    print("Navigateur fermé")