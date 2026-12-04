import os
from selenium import webdriver
from selenium.webdriver.common.by import By

opciones = webdriver.ChromeOptions()
opciones.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=opciones)
driver.maximize_window()
driver.implicitly_wait(10)
driver.get("https://fernandoalvarezdev.github.io/proyecto-final-selenium/")

driver.find_element(By.ID, "nombre").send_keys("Fernando")
driver.find_element(By.ID, "apellido").send_keys("Alvarez")
driver.find_element(By.ID, "correo").send_keys("fernando@correo.com")
driver.find_element(By.ID, "generoM").click()
driver.find_element(By.ID, "telefono").send_keys("3312345678")
driver.execute_script("document.getElementById('fechaNacimiento').value = '2004-05-15'")

driver.find_element(By.ID, "materias").send_keys("Prog")
driver.find_element(By.CSS_SELECTOR, "#listaMaterias div").click()

driver.find_element(By.ID, "hobbyDeportes").click()
driver.find_element(By.ID, "imagen").send_keys(os.path.abspath("foto.png"))
driver.find_element(By.ID, "direccion").send_keys("Av. Juarez 123, Centro")
driver.find_element(By.ID, "estado").send_keys("Jalisco")
driver.find_element(By.ID, "ciudad").send_keys("Guadalajara")
driver.find_element(By.ID, "btnEnviar").click()
