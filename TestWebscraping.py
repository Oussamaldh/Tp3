from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
   
    driver.get("https://books.toscrape.com/")
    
    print("=" * 80)
    print("EXTRACTION DES INFORMATIONS DES LIVRES")
    print("=" * 80)
    
   
    books = driver.find_elements(By.XPATH, "//article[@class='product_pod']")
    
    print(f"\nNombre total de livres trouvés: {len(books)}")
    
    
    assert len(books) > 0, "Aucun livre n'a été trouvé sur la page"
    print(" Assertion réussie: Des livres sont présents sur la page\n")
    
    for index, book in enumerate(books, 1):
        print(f"\n--- Livre {index} ---")
        
        
        try:
            title = book.find_element(By.XPATH, ".//h3/a").get_attribute("title")
            print(f"Titre: {title}")
            assert title is not None and title != "", "Le titre est vide"
        except Exception as e:
            print(f"Erreur lors de l'extraction du titre: {e}")
            title = None
        
        
        try:
            price = book.find_element(By.XPATH, ".//p[@class='price_color']").text
            print(f"Prix: {price}")
            assert price is not None and price != "", "Le prix est vide"
            assert "£" in price, "Le format du prix est incorrect"
        except Exception as e:
            print(f"Erreur lors de l'extraction du prix: {e}")
            price = None
        
        
        try:
            availability = book.find_element(By.XPATH, ".//p[@class='instock availability']").text.strip()
            print(f"Disponibilité: {availability}")
            assert availability is not None and availability != "", "La disponibilité est vide"
        except Exception as e:
            print(f"Erreur lors de l'extraction de la disponibilité: {e}")
            availability = None
        
        
        try:
            star_rating = book.find_element(By.XPATH, ".//p[contains(@class, 'star-rating')]")
            rating_class = star_rating.get_attribute("class")
            
            rating = rating_class.replace("star-rating", "").strip()
            print(f"Évaluation: {rating}")
            assert rating in ["One", "Two", "Three", "Four", "Five"], "L'évaluation est invalide"
        except Exception as e:
            print(f"Erreur lors de l'extraction de l'évaluation: {e}")
            rating = None
        
       
        assert all([title, price, availability, rating]), \
            f"Le livre {index} n'a pas toutes les informations requises"
        
        print(f" Toutes les informations du livre {index} sont valides")
    
    print("\n" + "=" * 80)
    print(f" TEST RÉUSSI: {len(books)} livres extraits et validés avec succès!")
    print("=" * 80)
    
    time.sleep(3)
    
except AssertionError as e:
    print(f"\n ÉCHEC DU TEST: {e}")
except Exception as e:
    print(f"\n ERREUR: {e}")
    
finally:
    
    driver.quit()
    print("\nNavigateur fermé")