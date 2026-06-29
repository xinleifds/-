import time

from tools import app_driver


def app_shua(driver):
    time.sleep(2)
    for i in range(10):
        driver.swipe(start_x=500, start_y=1200, end_x=500, end_y=500)
        time.sleep(1)

if __name__ == '__main__':
    driver = app_driver()
    app_shua(driver)