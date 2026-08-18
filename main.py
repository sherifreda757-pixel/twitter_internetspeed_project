import time
from internet_speed import InternetSpeedTester
from twitter import TwitterBot


purchased_download_speed = 30
purchased_upload_speed = 15
EMAIL = 'Put your emain here'
PASSWORD = 'Put your password here'
USERNAME = 'Put your username here'

def create_complain_message(company, downlowd_speed, upload_speed):
    message = f'Hey {company} the worst communication company in the world!\nWhy is my internet download speed is{downlowd_speed} Mpbs while I subscribed in {purchased_download_speed} Mpbs!\nAnd why is my upload speed is {upload_speed} Mpbs while it should be {purchased_upload_speed} Mpbs! This is a shame!'
    return message
internet_speed_tester = InternetSpeedTester()
speed = internet_speed_tester.get_internet_speed()
print(speed)

if speed['download_speed'] < purchased_download_speed or speed['upload_speed'] < purchased_upload_speed:
    twitter = TwitterBot()
    time.sleep(7)
    twitter.login(EMAIL, PASSWORD, USERNAME)
    complain_message = create_complain_message(speed['service_provider'], speed['download_speed'], speed['upload_speed'])
    twitter.post_a_tweet(complain_message)
    time.sleep(120)
    twitter.close_twitter()
else:
    print("Internet speed is good")