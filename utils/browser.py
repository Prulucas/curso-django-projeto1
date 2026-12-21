from pathlib import Path
from time import sleep
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

# ROOT_DIR = Path(__file__) # trás o caminho todo  do arquivo
ROOT_PATH = Path(__file__).parent.parent  # trás o caminho todo  do arquivo
CHROMEDRIVER_NAME = 'chromedriver.exe'
CHROMEDRIVER_PATH = ROOT_PATH / 'bin' / 'chromedriver-win64' / CHROMEDRIVER_NAME


def make_chrome_browser(*options):
    chrome_options = webdriver.ChromeOptions()

    if options is not None:
        for option in options:
            chrome_options.add_argument(option)

    chrome_service = Service(executable_path=CHROMEDRIVER_PATH)
    browser = webdriver.Chrome(service=chrome_service, options=chrome_options)
    return browser


if __name__ == '__main__':
    # --headless executa mas não abre o navegador na tela
    browser = make_chrome_browser('--headless')
    browser.get('https://www.google.com.br/')
    sleep(5)
    browser.quit()
