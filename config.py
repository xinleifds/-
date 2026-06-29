import os
# #获取项目根目录
# PATH = os.path.dirname(__file__)
# # print(PATH)
# #app路径
# app_path = PATH + r"\app_package\woodbox_v(7.17.21-normal)_build20260114-release.apk"
# # print(app_path)
#app包名
package_name = "com.ss.android.ugc.aweme"
appActivity = "com.ss.android.ugc.aweme.splash.SplashActivity"

# 配置移动端设备信息
Android = {
    "platformName": "Android",
    "platformVersion": "15",  # API Level 15 对应 Android 4.0.4
    "deviceName": "mumu",
    "appPackage": package_name,
    "appActivity": appActivity,
    "noReset": True,  # 关键：不清除应用数据
    # "autoGrantPermissions": False,  # 避免请求运行时权限（旧系统不需要）
}