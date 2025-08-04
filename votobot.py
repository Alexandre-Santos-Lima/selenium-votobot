from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Caminho do seu chromedriver
chrome_driver_path = "C:/Users/arcan/OneDrive/Documentos/chromedriver-win64/chromedriver.exe"

service = Service(executable_path=chrome_driver_path)
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

print("[DEBUG] Iniciando ChromeDriver...")
driver = webdriver.Chrome(service=service, options=options)
wait = WebDriverWait(driver, 10)

driver.get("https://www.eren.com.br/votar/57810")
print("[DEBUG] Página carregada!")


def try_click(xpath, timeout=10):
    try:
        elemento = WebDriverWait(driver, timeout).until(
            EC.element_to_be_clickable((By.XPATH, xpath))
        )
        driver.execute_script("arguments[0].scrollIntoView(true);", elemento)
        time.sleep(0.3)
        elemento.click()
        return True
    except Exception as e:
        print(f"[×] Falha ao clicar em: {xpath} - {e}")
        return False


def votar_em_yago():
    contador = 1

    while True:
        try:
            print(f"\n[#{contador}] Iniciando ciclo de voto...")

            # 1. Clicar no YAGO
            yago = wait.until(EC.element_to_be_clickable(
                (By.XPATH, '//img[@alt="TIAGO"]')))
            yago.click()
            print("[+] Clicou em TIAGO")

            # 2. Capturar palavra do captcha
            texto = wait.until(EC.visibility_of_element_located(
                (By.XPATH, '//p[contains(text(), "Selecione a imagem correspondente a")]'))).text
            palavra = texto.split(":")[1].strip().lower()
            print(f"[+] Palavra do captcha: {palavra}")

            # 3. Clicar na imagem correta
            imagens_captcha = wait.until(EC.presence_of_all_elements_located(
                (By.XPATH, '//div[@class="captcha-options"]//img')))
            clicou = False
            for img in imagens_captcha:
                alt = img.get_attribute("alt").strip().lower()
                if palavra == alt:
                    img.click()
                    clicou = True
                    print(f"[✓] Clicou na imagem correta: {alt}")
                    break

            if not clicou:
                print(f"[×] Nenhuma imagem corresponde ao captcha: {palavra}")
                break

            # 4. Clicar em "Votar Agora"
            votar = wait.until(EC.element_to_be_clickable(
                (By.XPATH, '//button[contains(text(), "Votar Agora")]')))
            votar.click()
            print("[✓] Voto enviado!")

            # 5. Tentar clicar em "Votar Novamente" com prioridade para o xpath absoluto
            sucesso = (
                try_click('/html/body/div/div[2]/a') or
                try_click('//a[contains(text(), "Votar Novamente")]') or
                try_click('//a[@class="btn btn-primary"]')
            )

            if not sucesso:
                driver.get("https://www.eren.com.br/votar/57810")
                time.sleep(2)
            else:
                print("[↻] Preparando para próximo voto...")

            contador += 1
            time.sleep(1)

        except Exception as e:
            print(f"[ERRO DURANTE VOTAÇÃO]: {e}")
            driver.get("https://www.eren.com.br/votar/57810")
            time.sleep(5)
            continue


votar_em_yago()
