# import time
# from selenium import webdriver
# import ssl
# ssl._create_default_https_context = ssl._create_unverified_context
# driver = webdriver.Edge()
# driver.get("http://www.baidu.com")
# time.sleep(2)

import time
from selenium import webdriver
from selenium.webdriver.edge.options import Options

# 创建 Edge 浏览器配置
edge_options = Options()
edge_options.add_argument("--ignore-certificate-errors")  # 忽略 SSL 证书错误
edge_options.add_argument("--allow-insecure-localhost")  # 允许访问不安全的 localhost
edge_options.add_argument("--log-level=3")  # 只显示严重错误，避免无关日志
# 启动浏览器
driver = webdriver.Edge(options=edge_options)
driver.get("https://www.baidu.com")


# 等待页面加载
time.sleep(2)

# 关闭浏览器
driver.quit()
