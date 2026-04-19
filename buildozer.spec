[app]

title = ATSC钱包
package.name = atscwallet
package.domain = org.atsc.wallet
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0.0
requirements = python3,kivy==2.2.1,requests,websocket-client,https://mirrors.aliyun.com/pypi/packages/0e/0c/60e5c2c6b84d0ef34531e1bcd4856d4eb1a0a9a17e7d8e117999fff8dbbc/Pillow-10.0.0-cp311-cp311-manylinux_2_28_x86_64.whl
orientation = portrait
fullscreen = 1
android.permissions = INTERNET,ACCESS_NETWORK_STATE
android.api = 33
android.minapi = 21
android.ndk = 25b
android.sdk = 33
android.archs = arm64-v8a, armeabi-v7a
android.allow_background = 1
android.orientation = portrait
android.fullscreen = 1
android.logcat_filters = *:S python:D
android.add_src = 
android.add_java = 
android.meta_data = 
android.activities = 
android.services = 
android.receivers = 
android.include_libs = 
android.exclude_libs = 
android.res_dirs = 
android.add_dirs = 
android.add_jars = 
android.add_aars = 
android.add_urls = 
android.clean_build = 1
android.keep_build = 0
android.debug = 1
android.release = 0
android.sdk_url = https://mirrors.tuna.tsinghua.edu.cn/android/repository/commandlinetools-linux-11076708_latest.zip
# 使用清华大学的 PyPI 镜像，用于下载 Python 依赖包
pypi_index = https://pypi.tuna.tsinghua.edu.cn/simple

# 为 GitHub 项目（如 Kivy 自身）设置代理加速下载
github_proxy = https://ghproxy.com/

builddir = .buildozer
dist_name = atscwallet
dist_target = android
dist_dir = dist

[buildozer]

log_level = 2
warn_on_root = 1
