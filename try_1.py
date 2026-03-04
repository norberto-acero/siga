import time
import os
import glob
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# ---------------------------------------------------------
# FUNCIÓN: INICIAR DRIVER
# ---------------------------------------------------------
def iniciar_driver(headless=False, download_dir="C:\\DescargasSIGA"):
    options = webdriver.ChromeOptions()

    if headless:
        options.add_argument("--headless=new")

    options.add_argument("--start-maximized")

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
# FUNCIÓN OPTIMIZADA: ESPERAR DESCARGA DEL ARCHIVO
# ---------------------------------------------------------
def esperar_descarga(download_dir, timeout=40):
    print("⏳ Esperando descarga acelerada del archivo...")

    tiempo_inicial = time.time()
    archivo_descargado = None
    ultimo_tamano = -1

    while time.time() - tiempo_inicial < timeout:
        incompletos = glob.glob(os.path.join(download_dir, "*.crdownload"))

        # Si hay archivo .crdownload (en proceso)
        if incompletos:
            archivo_temp = incompletos[0]
            tam_actual = os.path.getsize(archivo_temp)

            # Si cambia de tamaño → sigue descargando
            if tam_actual != ultimo_tamano:
                ultimo_tamano = tam_actual

            time.sleep(0.3)
            continue

        # Si NO hay crdownload → buscar Excel finalizado
        completos = glob.glob(os.path.join(download_dir, "*.xls")) + \
                    glob.glob(os.path.join(download_dir, "*.xlsx"))

        if completos:
            archivo_descargado = max(completos, key=os.path.getctime)
            print(f"✔ Descarga finalizada: {archivo_descargado}")
            return archivo_descargado

        time.sleep(0.3)

    print("⚠ Tiempo agotado. No se detectó la descarga.")
    return None


# ---------------------------------------------------------
# FUNCIÓN PRINCIPAL
# ---------------------------------------------------------
def login_y_click_favoritos(url, selector_usuario, selector_contrasena, usuario, contrasena):

    download_dir = "C:\\DescargasSIGA"
    driver = iniciar_driver(download_dir=download_dir)
    driver.get(url)
    wait = WebDriverWait(driver, 20)

    # LOGIN
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, selector_usuario)))
    driver.find_element(By.CSS_SELECTOR, selector_usuario).send_keys(usuario)
    pwd = driver.find_element(By.CSS_SELECTOR, selector_contrasena)
    pwd.send_keys(contrasena)
    pwd.send_keys(Keys.ENTER)

    # CLICK FAVORITOS
    wait.until(EC.element_to_be_clickable((By.ID, "pthnavbca_MYFAVORITES"))).click()
    print("✔ Click en Favoritos")

    wait.until(EC.element_to_be_clickable((By.ID, "crefli_fav_EP_KK_INQ_LEDGER_GBL"))).click()
    print("✔ Click en Descr General de Presupuestos")

    time.sleep(1.2)

    # IDENTIFICAR FRAME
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

    # PRIMERA BÚSQUEDA
    print("⚡ Ejecutando Buscar inicial...")
    driver.execute_script("submitAction_win0(document.win0, '#ICSearch');")
    print("✔ Acción Buscar ejecutada")

    time.sleep(1.5)

    # VALORES A ITERAR
    valores = [4, 5, 6, 7]

    for valor in valores:

        print(f"\n==============================")
        print(f"🔥 Iteración con valor: {valor}")
        print(f"==============================\n")

        driver.switch_to.default_content()

        for f in driver.find_elements(By.TAG_NAME, "iframe"):
            try:
                driver.switch_to.frame(f)
                if driver.execute_script("return typeof submitAction_win0 !== 'undefined';"):
                    break
                driver.switch_to.default_content()
            except:
                driver.switch_to.default_content()

        # CAMPOS
        campo_desde = wait.until(EC.presence_of_element_located((By.ID, "KK_INQ_LD_CF_CHARTFIELD_VALUE$1")))
        campo_desde.clear()
        campo_desde.send_keys(str(valor))

        campo_hasta = wait.until(EC.presence_of_element_located((By.ID, "KK_INQ_LD_CF_TO_VALUE$1")))
        campo_hasta.clear()
        campo_hasta.send_keys(str(valor))

        print(f"✔ Campos llenados con {valor}")

        # BOTÓN BUSCAR
        wait.until(EC.element_to_be_clickable((By.ID, "KK_INQ_WRK_PB_FETCH"))).click()
        print("✔ Búsqueda ejecutada correctamente")

        # DESCARGAR EXCEL
        wait.until(EC.element_to_be_clickable((By.ID, "KK_INQ_LD_WS$hexcel$0"))).click()
        print("✔ Solicitud de Excel enviada")

        # Esperar descarga optimizada
        esperar_descarga(download_dir)

        # VOLVER A CRITERIOS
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

    print("=== SIGA Extractor ===\n")
    usuario = input("Ingrese su usuario: ")
    contrasena = input("Ingrese su contraseña: ")

    login_y_click_favoritos(
        url,
        sel

