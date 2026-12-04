import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

opciones = webdriver.ChromeOptions()
opciones.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=opciones)
driver.maximize_window()
driver.get("https://fernandoalvarezdev.github.io/proyecto-final-selenium/")
espera = WebDriverWait(driver, 10)

driver.find_element(By.ID, "nombre").send_keys("Fernando")
driver.find_element(By.ID, "apellido").send_keys("Alvarez")
driver.find_element(By.ID, "correo").send_keys("fernando@correo.com")
driver.find_element(By.ID, "generoM").click()
driver.find_element(By.ID, "telefono").send_keys("3312345678")
driver.execute_script("document.getElementById('fechaNacimiento').value = '2004-05-15'")

driver.find_element(By.ID, "materias").send_keys("Prog")
espera.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#listaMaterias div"))).click()

driver.find_element(By.ID, "hobbyDeportes").click()
driver.find_element(By.ID, "imagen").send_keys(os.path.abspath("foto.png"))
driver.find_element(By.ID, "direccion").send_keys("Av. Juarez 123, Centro")
Select(driver.find_element(By.ID, "estado")).select_by_visible_text("Jalisco")
Select(driver.find_element(By.ID, "ciudad")).select_by_visible_text("Guadalajara")
driver.find_element(By.ID, "btnEnviar").click()
