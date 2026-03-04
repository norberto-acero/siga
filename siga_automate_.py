#%%
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
import glob


# ---------------------------------------------------------
# FUNCIÓN: INICIAR DRIVER
# ---------------------------------------------------------
def iniciar_driver(headless=False, download_dir="C:\\DescargasSIGA"):
    options = webdriver.ChromeOptions()

    # --- Modo Headless opcional ---
    if headless:
        options.add_argument("--headless=new")

    options.add_argument("--start-maximized")

    # --- Ruta de descarga automática ---
    prefs = {
        "download.default_directory": download_dir,
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
        "safebrowsing.enabled": True
    }
    options.add_experimental_option("prefs", prefs)

    # Crear carpeta si no existe
    os.makedirs(download_dir, exist_ok=True)

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    return driver


# ---------------------------------------------------------
# FUNCIÓN: ESPERAR DESCARGA DEL ARCHIVO
# ---------------------------------------------------------
def esperar_descarga(download_dir, timeout=40):
    print("⏳ Esperando descarga del archivo Excel...")

    tiempo_inicial = time.time()
    archivo_descargado = None

    while time.time() - tiempo_inicial < timeout:

        # Archivos .crdownload (Chrome no ha terminado)
        incompletos = glob.glob(os.path.join(download_dir, "*.crdownload"))
        completos = glob.glob(os.path.join(download_dir, "*.xls")) + \
                    glob.glob(os.path.join(download_dir, "*.xlsx"))

        if completos:
            archivo_descargado = completos[0]
            break

        time.sleep(1)

    if archivo_descargado:
        print(f"✔ Archivo descargado correctamente: {archivo_descargado}")
    else:
        print("⚠ No se detectó una descarga completada en el tiempo esperado.")

    return archivo_descargado


# ---------------------------------------------------------
# FUNCIÓN PRINCIPAL
# ---------------------------------------------------------
def login_y_click_favoritos(url, selector_usuario, selector_contrasena, usuario, contrasena):

    download_dir = "C:\\DescargasSIGA"
    driver = iniciar_driver(download_dir=download_dir)
    driver.get(url)
    wait = WebDriverWait(driver, 20)

    # --- LOGIN ---
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, selector_usuario)))
    driver.find_element(By.CSS_SELECTOR, selector_usuario).send_keys(usuario)
    pwd = driver.find_element(By.CSS_SELECTOR, selector_contrasena)
    pwd.send_keys(contrasena)
    pwd.send_keys(Keys.ENTER)

    # --- CLICK FAVORITOS ---
    wait.until(EC.element_to_be_clickable((By.ID, "pthnavbca_MYFAVORITES"))).click()
    print("✔ Click en Favoritos")

    # --- SEGUNDO CLICK ---
    wait.until(EC.element_to_be_clickable((By.ID, "crefli_fav_EP_KK_INQ_LEDGER_GBL"))).click()
    print("✔ Click en Descr General de Presupuestos")

    time.sleep(1.2)

    # --- IDENTIFICAR FRAME ---
    driver.switch_to.default_content()
    frames = driver.find_elements(By.TAG_NAME, "iframe")

    for idx, f in enumerate(frames):
        try:
            driver.switch_to.frame(f)
            exists = driver.execute_script("return typeof submitAction_win0 !== 'undefined';")
            if exists:
                print(f"✔ Frame correcto encontrado ({idx})")
                break
            driver.switch_to.default_content()
        except:
            driver.switch_to.default_content()

    # --- PRIMERA BÚSQUEDA ---
    print("⚡ Ejecutando Buscar inicial...")
    driver.execute_script("submitAction_win0(document.win0, '#ICSearch');")
    print("✔ Acción Buscar ejecutada (primera)")

    time.sleep(1.5)

    # --- CAMPO DESDE/HASTA ---
    driver.switch_to.default_content()
    for f in driver.find_elements(By.TAG_NAME, "iframe"):
        try:
            driver.switch_to.frame(f)
            if driver.execute_script("return typeof submitAction_win0 !== 'undefined';"):
                break
            driver.switch_to.default_content()
        except:
            driver.switch_to.default_content()

    campo_desde = wait.until(EC.presence_of_element_located((By.ID, "KK_INQ_LD_CF_CHARTFIELD_VALUE$1")))
    campo_desde.clear()
    campo_desde.send_keys("4")

    campo_hasta = wait.until(EC.presence_of_element_located((By.ID, "KK_INQ_LD_CF_TO_VALUE$1")))
    campo_hasta.clear()
    campo_hasta.send_keys("4")

    print("✔ Campos llenados con 4")

    # --- BOTÓN BUSCAR ---
    print("✔ Ejecutando segunda búsqueda...")
    wait.until(EC.element_to_be_clickable((By.ID, "KK_INQ_WRK_PB_FETCH"))).click()
    print("✔ Búsqueda ejecutada correctamente")

    # --- DESCARGAR EXCEL ---
    print("✔ Intentando descargar Excel...")
    wait.until(EC.element_to_be_clickable((By.ID, "KK_INQ_LD_WS$hexcel$0"))).click()
    print("✔ Solicitud de Excel enviada")

    # 🔥 **Esperar a que el archivo se descargue**
    esperar_descarga(download_dir)

    # --- VOLVER A CRITERIOS ---
    print("✔ Intentando hacer clic en Volver a criterios...")
    wait.until(EC.element_to_be_clickable((By.ID, "KK_INQ_WRK_PB_RETURN"))).click()
    print("✔ Regresó correctamente a la pantalla de criterios")

    return driver



# ---------------------------------------------------------
# EJECUCIÓN PRINCIPAL
# ---------------------------------------------------------
if __name__ == "__main__":

    url = "https://sigafinanciero.unisabana.edu.co/psp/ERP92PRO/?&cmd=login&languageCd=ESP&"
    selector_usuario = "#userid"
    selector_contrasena = "#pwd"

    usuario = input("Ingrese su usuario: ")
    contrasena = input("Ingrese su contraseña: ")

    driver = login_y_click_favoritos(
        url,
        selector_usuario,
        selector_contrasena,
        usuario,
        contrasena
    )
#?--------------------------------------------------------------------------------------
#TODO iteración entre valores de la lista
#%%
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
import glob


# ---------------------------------------------------------
# FUNCIÓN: INICIAR DRIVER
# ---------------------------------------------------------
def iniciar_driver(headless=False, download_dir="C:\\DescargasSIGA"):
    options = webdriver.ChromeOptions()

    # --- Modo Headless opcional ---
    if headless:
        options.add_argument("--headless=new")

    options.add_argument("--start-maximized")

    # --- Ruta de descarga automática ---
    prefs = {
        "download.default_directory": download_dir,
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
        "safebrowsing.enabled": True
    }
    options.add_experimental_option("prefs", prefs)

    # Crear carpeta si no existe
    os.makedirs(download_dir, exist_ok=True)

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    return driver


# ---------------------------------------------------------
# FUNCIÓN: ESPERAR DESCARGA DEL ARCHIVO
# ---------------------------------------------------------
def esperar_descarga(download_dir, timeout=40):
    print("⏳ Esperando descarga del archivo Excel...")

    tiempo_inicial = time.time()
    archivo_descargado = None

    while time.time() - tiempo_inicial < timeout:

        # Archivos .crdownload (Chrome no ha terminado)
        incompletos = glob.glob(os.path.join(download_dir, "*.crdownload"))
        completos = glob.glob(os.path.join(download_dir, "*.xls")) + \
                    glob.glob(os.path.join(download_dir, "*.xlsx"))

        if completos:
            archivo_descargado = completos[0]
            break

        time.sleep(1)

    if archivo_descargado:
        print(f"✔ Archivo descargado correctamente: {archivo_descargado}")
    else:
        print("⚠ No se detectó una descarga completada en el tiempo esperado.")

    return archivo_descargado


# ---------------------------------------------------------
# FUNCIÓN PRINCIPAL
# ---------------------------------------------------------
def login_y_click_favoritos(url, selector_usuario, selector_contrasena, usuario, contrasena):

    download_dir = "C:\\DescargasSIGA"
    driver = iniciar_driver(download_dir=download_dir)
    driver.get(url)
    wait = WebDriverWait(driver, 20)

    # --- LOGIN ---
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, selector_usuario)))
    driver.find_element(By.CSS_SELECTOR, selector_usuario).send_keys(usuario)
    pwd = driver.find_element(By.CSS_SELECTOR, selector_contrasena)
    pwd.send_keys(contrasena)
    pwd.send_keys(Keys.ENTER)

    # --- CLICK FAVORITOS ---
    wait.until(EC.element_to_be_clickable((By.ID, "pthnavbca_MYFAVORITES"))).click()
    print("✔ Click en Favoritos")

    # --- SEGUNDO CLICK ---
    wait.until(EC.element_to_be_clickable((By.ID, "crefli_fav_EP_KK_INQ_LEDGER_GBL"))).click()
    print("✔ Click en Descr General de Presupuestos")

    time.sleep(1.2)

    # --- IDENTIFICAR FRAME ---
    driver.switch_to.default_content()
    frames = driver.find_elements(By.TAG_NAME, "iframe")

    for idx, f in enumerate(frames):
        try:
            driver.switch_to.frame(f)
            exists = driver.execute_script("return typeof submitAction_win0 !== 'undefined';")
            if exists:
                print(f"✔ Frame correcto encontrado ({idx})")
                break
            driver.switch_to.default_content()
        except:
            driver.switch_to.default_content()

    # --- PRIMERA BÚSQUEDA ---
    print("⚡ Ejecutando Buscar inicial...")
    driver.execute_script("submitAction_win0(document.win0, '#ICSearch');")
    print("✔ Acción Buscar ejecutada (primera)")

    time.sleep(1.5)

    # --- LISTA DE VALORES A ITERAR ---
    valores = [4, 5, 6, 7]

    for valor in valores:

        print(f"\n==============================")
        print(f"🔥 Iteración con valor: {valor}")
        print(f"==============================\n")

        # --- UBICAR FRAME NUEVAMENTE ---
        driver.switch_to.default_content()
        for f in driver.find_elements(By.TAG_NAME, "iframe"):
            try:
                driver.switch_to.frame(f)
                if driver.execute_script("return typeof submitAction_win0 !== 'undefined';"):
                    break
                driver.switch_to.default_content()
            except:
                driver.switch_to.default_content()

        # --- CAMPO DESDE/HASTA ---
        campo_desde = wait.until(EC.presence_of_element_located((By.ID, "KK_INQ_LD_CF_CHARTFIELD_VALUE$1")))
        campo_desde.clear()
        campo_desde.send_keys(str(valor))

        campo_hasta = wait.until(EC.presence_of_element_located((By.ID, "KK_INQ_LD_CF_TO_VALUE$1")))
        campo_hasta.clear()
        campo_hasta.send_keys(str(valor))

        print(f"✔ Campos llenados con {valor}")

        # --- BOTÓN BUSCAR ---
        print("✔ Ejecutando búsqueda...")
        wait.until(EC.element_to_be_clickable((By.ID, "KK_INQ_WRK_PB_FETCH"))).click()
        print("✔ Búsqueda ejecutada correctamente")

        # --- DESCARGAR EXCEL ---
        print("✔ Intentando descargar Excel...")
        wait.until(EC.element_to_be_clickable((By.ID, "KK_INQ_LD_WS$hexcel$0"))).click()
        print("✔ Solicitud de Excel enviada")

        # Esperar descarga
        esperar_descarga(download_dir)

        # --- VOLVER A CRITERIOS ---
        print("✔ Intentando hacer clic en Volver a criterios...")
        wait.until(EC.element_to_be_clickable((By.ID, "KK_INQ_WRK_PB_RETURN"))).click()
        print("✔ Regresó correctamente a criterios")

        time.sleep(1.2)

    return driver


# ---------------------------------------------------------
# EJECUCIÓN PRINCIPAL
# ---------------------------------------------------------
if __name__ == "__main__":

    url = "https://sigafinanciero.unisabana.edu.co/psp/ERP92PRO/?&cmd=login&languageCd=ESP&"
    selector_usuario = "#userid"
    selector_contrasena = "#pwd"

    usuario = input("Ingrese su usuario: ")
    contrasena = input("Ingrese su contraseña: ")

    driver = login_y_click_favoritos(
        url,
        selector_usuario,
        selector_contrasena,
        usuario,
        contrasena
    )

#%% #TODO ---------------------------EN SEGUNDA INSTANCIA---------------------------------------------
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
import glob


# ---------------------------------------------------------
# FUNCIÓN: INICIAR DRIVER (HEADLESS TOTAL)
# ---------------------------------------------------------
def iniciar_driver(download_dir="C:\\DescargasSIGA"):

    options = webdriver.ChromeOptions()

    # --- Ejecutar COMPLETAMENTE en segundo plano ---
    options.add_argument("--headless=new")         # modo oculto
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-infobars")
    options.add_argument("--remote-debugging-port=0")
    options.add_argument("--disable-browser-side-navigation")
    options.add_argument("--disable-software-rasterizer")

    # Si Chrome llegara a intentar abrir una ventana, la mueve fuera de pantalla
    options.add_argument("--window-position=-32000,-32000")

    # --- Configuración de descargas ---
    prefs = {
        "download.default_directory": download_dir,
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
        "safebrowsing.enabled": True
    }
    options.add_experimental_option("prefs", prefs)

    os.makedirs(download_dir, exist_ok=True)

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    return driver


# ---------------------------------------------------------
# FUNCIÓN: ESPERAR DESCARGA DEL ARCHIVO
# ---------------------------------------------------------
def esperar_descarga(download_dir, timeout=40):
    print("⏳ Esperando descarga del archivo Excel...")

    tiempo_inicial = time.time()
    archivo_descargado = None

    while time.time() - tiempo_inicial < timeout:

        incompletos = glob.glob(os.path.join(download_dir, "*.crdownload"))
        completos = glob.glob(os.path.join(download_dir, "*.xls")) + \
                    glob.glob(os.path.join(download_dir, "*.xlsx"))

        if completos:
            archivo_descargado = completos[0]
            break

        time.sleep(1)

    if archivo_descargado:
        print(f"✔ Archivo descargado correctamente: {archivo_descargado}")
    else:
        print("⚠ No se detectó una descarga completada en el tiempo esperado.")

    return archivo_descargado


# ---------------------------------------------------------
# FUNCIÓN PRINCIPAL
# ---------------------------------------------------------
def login_y_click_favoritos(url, selector_usuario, selector_contrasena, usuario, contrasena):

    download_dir = "C:\\DescargasSIGA"
    driver = iniciar_driver(download_dir=download_dir)
    driver.get(url)
    wait = WebDriverWait(driver, 20)

    # --- LOGIN ---
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, selector_usuario)))
    driver.find_element(By.CSS_SELECTOR, selector_usuario).send_keys(usuario)
    pwd = driver.find_element(By.CSS_SELECTOR, selector_contrasena)
    pwd.send_keys(contrasena)
    pwd.send_keys(Keys.ENTER)

    # --- CLICK FAVORITOS ---
    wait.until(EC.element_to_be_clickable((By.ID, "pthnavbca_MYFAVORITES"))).click()
    print("✔ Click en Favoritos")

    # --- SEGUNDO CLICK ---
    wait.until(EC.element_to_be_clickable((By.ID, "crefli_fav_EP_KK_INQ_LEDGER_GBL"))).click()
    print("✔ Click en Descr General de Presupuestos")

    time.sleep(1.2)

    # --- IDENTIFICAR FRAME ---
    driver.switch_to.default_content()
    frames = driver.find_elements(By.TAG_NAME, "iframe")

    for idx, f in enumerate(frames):
        try:
            driver.switch_to.frame(f)
            exists = driver.execute_script("return typeof submitAction_win0 !== 'undefined';")
            if exists:
                break
            driver.switch_to.default_content()
        except:
            driver.switch_to.default_content()

    # --- PRIMERA BÚSQUEDA ---
    driver.execute_script("submitAction_win0(document.win0, '#ICSearch');")
    print("✔ Acción Buscar ejecutada (primera)")

    #time.sleep(1.5)

    # --- LISTA DE VALORES A ITERAR ---
    valores = [4, 5, 6, 7]

    for valor in valores:

        print(f"\n==============================")
        print(f"🔥 Iteración con valor: {valor}")
        print(f"==============================\n")

        # --- UBICAR FRAME NUEVAMENTE ---
        driver.switch_to.default_content()
        for f in driver.find_elements(By.TAG_NAME, "iframe"):
            try:
                driver.switch_to.frame(f)
                if driver.execute_script("return typeof submitAction_win0 !== 'undefined';"):
                    break
                driver.switch_to.default_content()
            except:
                driver.switch_to.default_content()

        # --- CAMPOS DESDE/HASTA ---
        campo_desde = wait.until(EC.presence_of_element_located((By.ID, "KK_INQ_LD_CF_CHARTFIELD_VALUE$1")))
        campo_desde.clear()
        campo_desde.send_keys(str(valor))

        campo_hasta = wait.until(EC.presence_of_element_located((By.ID, "KK_INQ_LD_CF_TO_VALUE$1")))
        campo_hasta.clear()
        campo_hasta.send_keys(str(valor))

        print(f"✔ Campos llenados con {valor}")

        # --- BOTÓN BUSCAR ---
        wait.until(EC.element_to_be_clickable((By.ID, "KK_INQ_WRK_PB_FETCH"))).click()
        print("✔ Búsqueda ejecutada correctamente")

        # --- DESCARGAR EXCEL ---
        wait.until(EC.element_to_be_clickable((By.ID, "KK_INQ_LD_WS$hexcel$0"))).click()
        print("✔ Solicitud de Excel enviada")

        # Esperar descarga
        esperar_descarga(download_dir)

        # --- VOLVER A CRITERIOS ---
        wait.until(EC.element_to_be_clickable((By.ID, "KK_INQ_WRK_PB_RETURN"))).click()
        print("✔ Regresó correctamente a criterios")

        time.sleep(1.2)

    return driver


# ---------------------------------------------------------
# EJECUCIÓN PRINCIPAL
# ---------------------------------------------------------
if __name__ == "__main__":

    url = "https://sigafinanciero.unisabana.edu.co/psp/ERP92PRO/?&cmd=login&languageCd=ESP&"
    selector_usuario = "#userid"
    selector_contrasena = "#pwd"

    usuario = input("Ingrese su usuario: ")
    contrasena = input("Ingrese su contraseña: ")

    driver = login_y_click_favoritos(
        url,
        selector_usuario,
        selector_contrasena,
        usuario,
        contrasena
    )
