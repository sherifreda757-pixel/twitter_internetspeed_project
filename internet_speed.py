import time
from seleniumbase import Driver
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By

class InternetSpeedTester():
    def __init__(self):
        self.driver = Driver(uc=True)
        self.actions = ActionChains(self.driver)
        self.wait = WebDriverWait(self.driver, 500)
        self.driver.set_page_load_timeout(500)
        self.download_speed = None
        self.upload_speed = None
        self.service_provider = None
        self.speed = None


    def get_internet_speed_from_web(self):
        def open_website(self):
            self.driver.uc_open_with_reconnect('https://www.speedtest.net/', reconnect_time=7)
        def test_internet_speed(self):
            def dealing_with_probable_errors(self):
                try:
                    close_error_button = WebDriverWait(self.driver, 150).until(
                        EC.element_to_be_clickable((By.CSS_SELECTOR, '.notification-dismiss.close-btn'))
                    )
                    self.actions.move_to_element(close_error_button).pause(0.3).click().perform()
                    test_internet_speed(self)
                except:
                    return
                
            go = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, '//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[2]/div/div[2]/a'))
            )
            go.click()
            dealing_with_probable_errors(self)
            self.wait.until(
                EC.element_to_be_clickable((By.XPATH, '//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[2]/div/div[2]/a'))
            )
            self.download_speed = self.wait.until(
                EC.visibility_of_element_located((By.XPATH, '//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[2]/div/div[4]/div/div[3]/div/div/div[2]/div[1]/div[1]/div/div[2]/span'))
            ).text
            self.download_speed = float(self.download_speed)
            self.upload_speed = self.wait.until(
                EC.visibility_of_element_located((By.XPATH, '//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[2]/div/div[4]/div/div[3]/div/div/div[2]/div[1]/div[2]/div/div[2]/span'))
            ).text
            self.upload_speed = float(self.upload_speed)
            self.service_provider = WebDriverWait(self.driver, 20).until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, '#container > div.pre-fold.mobile-test-complete > div.main-content > div > div > div > div.pure-u-custom-speedtest > div.speedtest-view > div > div.main-view > div > div.result-area.result-area-test > div > div > div.result-container-speed.result-container-speed-active > div:nth-child(4) > div > div > div.pure-u-1-2.u-c.eot-info-test > div:nth-child(3) > div.result-label.js-data-isp'))
            ).text
            time.sleep(3)
            self.driver.quit()
            self.speed = {'download_speed' : self.download_speed, 'upload_speed' : self.upload_speed, 'service_provider' : self.service_provider}

        open_website(self)
        test_internet_speed(self)
        return self.speed
    
    
    def get_internet_speed(self):
        speed = self.speed if self.speed != None else self.get_internet_speed_from_web()
        return speed

    def get_download_speed(self):
        download_speed = self.download_speed if self.download_speed != None else self.get_internet_speed_from_web()['download_speed']
        return download_speed
    
    def get_upload_speed(self):
        upload_speed = self.upload_speed if self.upload_speed != None else self.get_internet_speed_from_web()['upload_speed']
        return upload_speed

# if __name__ == '__main__':
#     a = InternetSpeedTester()
#     speed = a.get_internet_speed()
#     print(f'my download speed is {speed['download_speed']} and the upload is {speed['upload_speed']} by company {speed['service_provider']}')

'''<a href="/" class="notification-dismiss close-btn" title="Dismiss" role="button">
      <svg class="svg-icon"><use xlink:href="#ic_close"></use></svg>
    </a>'''