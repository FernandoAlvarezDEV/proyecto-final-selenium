# Proyecto Final - Programacion Web
# Llenado automatico de formulario con Python y Selenium

import os
import base64
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# pagina publicada en GitHub Pages
URL = "https://fernandoalvarezdev.github.io/proyecto-final-selenium/"

carpeta = os.path.dirname(os.path.abspath(__file__))
ruta_imagen = os.path.join(carpeta, "foto.png")

# si no existe la imagen creamos una pequeña para subirla
if not os.path.exists(ruta_imagen):
    png = ("iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAIAAACQkWg2AAAAHklEQVR4nGNgGAWjYBSM"
           "glEwCkbBKBgFo2AUUAkAAAhQAAGqf5QFAAAAAElFTkSuQmCC")
    with open(ruta_imagen, "wb") as f:
        f.write(base64.b64decode(png))

# abrimos Chrome (detach para que no se cierre al terminar)
opciones = webdriver.ChromeOptions()
opciones.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=opciones)
driver.maximize_window()
driver.get(URL)

espera = WebDriverWait(driver, 10)

# 1. Nombre (TextBox)
driver.find_element(By.ID, "nombre").send_keys("Fernando")

# 2. Apellido (TextBox)
driver.find_element(By.ID, "apellido").send_keys("Alvarez")

# 3. Correo (Email)
driver.find_element(By.ID, "correo").send_keys("fernando.alvarez@correo.com")

# 4. Genero (RadioButton)
driver.find_element(By.ID, "generoM").click()

# 5. Telefono (Number)
driver.find_element(By.ID, "telefono").send_keys("3312345678")

# 6. Fecha de nacimiento (DatePicker)
fecha = driver.find_element(By.ID, "fechaNacimiento")
driver.execute_script("arguments[0].value = '2004-05-15';", fecha)

# 7. Materias (AutoComplete) - escribimos y elegimos la sugerencia
for materia in ["Prog", "Mate", "Ingl"]:
    driver.find_element(By.ID, "materias").send_keys(materia)
    sugerencia = espera.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#listaMaterias .sugerencia")))
    sugerencia.click()

# 8. Hobby (CheckBox)
driver.find_element(By.ID, "hobbyDeportes").click()
driver.find_element(By.ID, "hobbyMusica").click()

# 9. Cargar imagen (Upload File)
driver.find_element(By.ID, "imagen").send_keys(ruta_imagen)

# 10. Direccion (TextArea)
driver.find_element(By.ID, "direccion").send_keys("Av. Juárez #123, Col. Centro")

# 11. Estado (DropDown)
Select(driver.find_element(By.ID, "estado")).select_by_visible_text("Jalisco")

# 12. Ciudad (DropDown) - esperamos a que se habilite
espera.until(EC.element_to_be_clickable((By.ID, "ciudad")))
Select(driver.find_element(By.ID, "ciudad")).select_by_visible_text("Guadalajara")

# 13. Boton Enviar (Button)
driver.find_element(By.ID, "btnEnviar").click()

espera.until(EC.visibility_of_element_located((By.ID, "resultado")))
print("Formulario llenado y enviado correctamente :)")
