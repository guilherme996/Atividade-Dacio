from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def setup_driver():
    """Configura e retorna uma nova instância do Chrome WebDriver."""
    return webdriver.Chrome()

def test_saucedemo_login_valido():
    """Testa um login válido no SauceDemo."""
    driver = setup_driver()
    print("--- Executando Teste: SauceDemo ---")
    driver.get("https://www.saucedemo.com")
    
    try:
        wait = WebDriverWait(driver, 10)
        
        # Espera e insere as credenciais válidas
        wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()
        
        # Verifica se o login foi bem-sucedido
        wait.until(EC.url_contains("inventory.html"))
        assert "inventory.html" in driver.current_url
        print("Teste SauceDemo Login Válido: Sucesso!")
        
    except Exception as e:
        print(f"Teste SauceDemo Login Válido: Falha - {e}")
        
    finally:
        driver.quit()
        print("-" * 30)

def test_theinternet_login_valido():
    """Testa um login válido no The Internet."""
    driver = setup_driver()
    print("--- Executando Teste: TheInternet ---")
    driver.get("https://the-internet.herokuapp.com/login")
    
    try:
        wait = WebDriverWait(driver, 10)
        
        # Espera e insere as credenciais válidas
        wait.until(EC.visibility_of_element_located((By.ID, "username"))).send_keys("tomsmith")
        driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
        driver.find_element(By.CSS_SELECTOR, "button.radius").click()
        
        # Verifica se o login foi bem-sucedido
        wait.until(EC.url_contains("secure"))
        assert "secure" in driver.current_url
        assert "You logged into a secure area!" in driver.find_element(By.ID, "flash").text
        print("Teste TheInternet Login Válido: Sucesso!")
        
    except Exception as e:
        print(f"Teste TheInternet Login Válido: Falha - {e}")
        
    finally:
        driver.quit()
        print("-" * 30)

def test_practicetestautomation_login_valido():
    """Testa um login válido no Practice TestAutomation."""
    driver = setup_driver()
    print("--- Executando Teste: Practice TestAutomation ---")
    driver.get("https://practicetestautomation.com/practice-test-login/")
    
    try:
        wait = WebDriverWait(driver, 10)
        
        # Espera e insere as credenciais válidas
        wait.until(EC.visibility_of_element_located((By.ID, "username"))).send_keys("student")
        driver.find_element(By.ID, "password").send_keys("Password123")
        driver.find_element(By.ID, "submit").click()
        
        # Verifica se o login foi bem-sucedido e a mensagem de sucesso está presente
        wait.until(EC.url_contains("logged-in-successfully"))
        assert "Logged In Successfully" in driver.find_element(By.TAG_NAME, "strong").text
        assert "practicetestautomation.com/logged-in-successfully/" in driver.current_url
        print("Teste Practice TestAutomation Login Válido: Sucesso!")
        
    except Exception as e:
        print(f"Teste Practice TestAutomation Login Válido: Falha - {e}")
        
    finally:
        driver.quit()
        print("-" * 30)

def test_orangehrm_login_valido():
    """Testa um login válido no OrangeHRM Demo."""
    driver = setup_driver()
    print("--- Executando Teste: OrangeHRM Demo ---")
    driver.get("https://opensource-demo.orangehrmlive.com/")
    
    try:
        wait = WebDriverWait(driver, 10)
        
        # Espera e insere as credenciais válidas
        username_field = wait.until(EC.visibility_of_element_located((By.NAME, "username")))
        username_field.send_keys("Admin")
        
        password_field = wait.until(EC.visibility_of_element_located((By.NAME, "password")))
        password_field.send_keys("admin123")
        
        login_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']")))
        login_button.click()
        
        # Espera o redirecionamento para o dashboard
        wait.until(EC.url_contains("dashboard"))
        
        # Verifica se o login foi bem-sucedido
        assert "dashboard" in driver.current_url
        print("Teste OrangeHRM Demo Login Válido: Sucesso!")
        
    except Exception as e:
        print(f"Teste OrangeHRM Demo Login Válido: Falha - {e}")
        
    finally:
        driver.quit()
        print("-" * 30)

if __name__ == "__main__":
    test_saucedemo_login_valido()
    test_theinternet_login_valido()
    test_practicetestautomation_login_valido()
    test_orangehrm_login_valido()