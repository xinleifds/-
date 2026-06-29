import time
import config
from appium.options.android import UiAutomator2Options
from appium import webdriver

def app_driver(des_caps=config.Android):

    # 初始化设备配置信息
    option = UiAutomator2Options().load_capabilities(des_caps)
    # 创建驱动对象
    driver = webdriver.Remote("http://127.0.0.1:4723/wd/hub", options=option)
    return  driver


def app_quit(driver):
    driver.quit()

if __name__ == '__main__':
    driver = app_driver()