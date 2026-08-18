import random, time, string
from seleniumbase import Driver
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


STOCK = string.punctuation + string.ascii_lowercase + string.digits
USER_NAME = 'ahmed113640'



class TwitterBot():
    def __init__(self):
        self.driver = Driver(uc=True)
        self.actions = ActionChains(self.driver)
        self.wait = WebDriverWait(self.driver, 500)
        self.driver.set_page_load_timeout(500)
        self.retry_tries = 0


    def human_click(self, element):
        rect = element.rect
        x_error = random.randint(-rect['width']//2, rect['width']//2)
        y_error = random.randint(-rect['height']//2, rect['height']//2)
        self.go_to_random_position()
        time.sleep(self.time_pause())
        self.actions.move_to_element(element).perform()
        if random.random() < 0.5:
            self.move_random_small_offset()
        time.sleep(self.time_pause())
        if random.random() < 0.5:
            self.go_to_random_position()
            time.sleep(self.time_pause())
        self.actions.move_to_element(element).perform()
        time.sleep(self.time_pause()-0.2)
        self.actions.move_by_offset(x_error, y_error).pause(self.time_pause()).click().perform()


    def go_to_random_position(self):
        x = random.randint(0, self.driver.execute_script('return window.innerWidth;')//2)
        y = random.randint(0, self.driver.execute_script('return window.innerHeight;')//2)
        self.driver.execute_script(f"window.scrollTo({x}, {y});")



    def move_random_small_offset(self):
        offset_x = random.randint(-30, 30)
        offset_y = random.randint(-15, 15)
        self.actions.move_by_offset(offset_x, offset_y).perform()


    def time_pause(self):
        return random.uniform(0.3, 0.7)

    def human_wait(self):
        time.sleep(random.uniform(1.5, 2.5))

    def long_human_wait(self, length):
        for i in range(length):
            self.human_wait()


    def human_scroll(self, steps):
        for i in range(steps):
            self.actions.scroll_by_amount(random.randint(2, 7), random.randint(200, 400)).perform()
            if random.random() <0.8:
                time.sleep(random.uniform(0.05, 0.15))
                self.actions.scroll_by_amount(random.randint(0, 3), random.randint(12, 16)).perform()
            time.sleep(random.uniform(0.3, 1.2)) 


    def human_write(self, element, text, tweet=False):
        def make_typo(self, element, tweet):
            wrong_chars_num = random.randint(1,3)
            wrong_chars = random.choices(STOCK, k = wrong_chars_num)
            for char in wrong_chars:
                if tweet:
                    self.actions.send_keys(char).perform()
                else:
                    element.send_keys(char)
                time.sleep(self.time_pause()-0.2)
            self.human_wait()
            for char in wrong_chars:
                element.send_keys(Keys.BACKSPACE)
                time.sleep(random.uniform(0.15, 0.42))
            self.human_wait()
        mistake_chance = random.uniform(0.1, 0.18)
        for char in text:
            if tweet:
                self.actions.send_keys(char).perform()
            else:
                element.send_keys(char)
            time.sleep(self.time_pause())
            if random.random() < mistake_chance:
                make_typo(self, element, tweet)


    def human_insert_in_lab(self, lab, text, tweet=False):
        self.human_click(lab)
        self.human_wait()
        self.human_write(lab, text, tweet)
        self.human_wait()

            
    def login(self,email,password,username):
        def close_retry_window(self):
            try:
                retry_button = WebDriverWait(self.driver, 30).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, '#react-root > div > div > div > main > div > div > div > button'))
                )
                print('retry button found!')
                self.long_human_wait(2)
                self.actions.move_to_element(retry_button).pause(0.3).click().perform()
                self.retry_tries += 1
                print('retryed successefully')
                if self.retry_tries >5 :
                    raise Exception('he asked me to retry and I failed')
                self.human_wait()
                self.close_retry_window()
            except :
                print (f'retryed {self.retry_tries} times')
                return
            
        def verify_its_me(self, username):
            try:
                user_name_lab = WebDriverWait(self.driver, 30).until(
                    EC.visibility_of_element_located((By.NAME, 'text'))
                )
                print('window detected')
                self.human_insert_in_lab(user_name_lab, username)
                self.human_wait()
                user_name_lab.send_keys(Keys.ENTER)
                self.human_wait()
            except TimeoutError:
                print('window not detected')
        self.driver.uc_open_with_reconnect('https://x.com/home', reconnect_time = 7)
        self.human_wait()
        self.driver.maximize_window()
        self.long_human_wait(2)
        self.human_scroll(3)
        self.human_wait()
        sign_in = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, '//*[@id="react-root"]/div/div/div/main/div/div/div[1]/div/div/div[3]/div[4]/a'))
        )
        self.human_wait()
        self.human_click(sign_in)
        close_retry_window(self)
        email_lab = self.wait.until(
            EC.visibility_of_element_located((By.NAME, 'text'))
        )
        self.human_wait()
        self.human_insert_in_lab(email_lab, email)
        email_lab.send_keys(Keys.ENTER)
        verify_its_me(self, username)
        self.human_wait()
        password_lab = self.wait.until(
            EC.visibility_of_element_located((By.NAME, 'password'))
        )
        self.human_wait()
        self.human_insert_in_lab(password_lab, password)
        self.human_wait()
        try:
            login = self.driver.find_element(By.XPATH, '//*[@id="react-root"]/div/div/div/main/div/div/div/div[2]/div[2]/div[2]/div/div/div[1]/div/div/button')
            self.human_click(login)
            print('login found')
        except:
            password_lab.send_keys(Keys.ENTER)
            print('login was not found or clicked')
        self.human_wait()
        print('Done logging-in')


    def post_a_tweet(self, message):
        tweet_lab = self.wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "div[contenteditable='true'][role='textbox']"))
        )
        self.long_human_wait(3)
        self.human_insert_in_lab(tweet_lab, message,True)
        try:
            post = WebDriverWait(self.driver, 15).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, '#react-root > div > div > div.css-175oi2r.r-1f2l425.r-13qz1uu.r-417010.r-18u37iz > main > div > div > div > div > div > div.css-175oi2r.r-14lw9ot.r-184en5c > div > div.css-175oi2r.r-1h8ys4a > div:nth-child(1) > div > div > div > div.css-175oi2r.r-1iusvr4.r-16y2uox.r-1777fci.r-1h8ys4a.r-1bylmt5.r-13tjlyg.r-7qyjyx.r-1ftll1t > div.css-175oi2r.r-14lw9ot.r-jumn1c.r-xd6kpl.r-gtdqiz.r-ipm5af.r-184en5c > div:nth-child(2) > div > div > div > div.css-175oi2r.r-1cwvpvk.r-o2ur7x.r-1i6wzkk.r-1ftll1t.r-6dt33c > button'))
            )
            self.human_wait()
            self.human_click(post)
            print('GO TO HELL Elon-Mask!')
        except TimeoutError:
            print('can not find post button')

    def close_twitter(self):
        self.driver.quit()

        

if __name__ =='__main__':
    g = TwitterBot()
    g.login('ahmed2562006abd@gmail.com','2562006abc','ahmed113640')
    # g.post_a_tweet('Iran will win')
    input('Hit enter')




