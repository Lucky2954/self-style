from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time
import re

url = "http://www.boxofficecn.com/the-red-box-office"


# 用浏览器打开网页
def open_page(url: str):
    # 设置Chrome选项
    chrome_options = Options()
    executable_path = r'C:\Users\zjh\Downloads\chromedriver-win64\chromedriver-win64\chromedriver.exe'
    # 启动浏览器
    service = Service(executable_path=executable_path)
    driver = webdriver.Chrome(service=service, options=chrome_options)
    # 打开网页
    driver.get(url)
    time.sleep(2)
    return driver


# 获取当前页的内容，并获取到对应的国家信息
def catch_info(driver: str):
    movie_data = []
    elements = driver.find_elements(By.XPATH, "//*[@id='tablepress-4']/tbody/tr")
    for element in elements:
        # 年份
        year = element.find_element(By.XPATH, ".//td[1]").text

        # 国家
        nation_img = element.find_element(By.XPATH, ".//td[1]//img")
        nation = nation_img.get_attribute("src")
        if nation == "https://s.w.org/images/core/emoji/12.0.0-1/svg/1f1e8-1f1f3.svg":
            nation_CN = "中国"
        if nation == "https://s.w.org/images/core/emoji/12.0.0-1/svg/1f1fa-1f1f8.svg":
            nation_CN = "美国"
        if nation == "https://s.w.org/images/core/emoji/12.0.0-1/svg/1f1ef-1f1f5.svg":
            nation_CN = "日本"

        # 电影名
        NameandScore = element.find_element(By.XPATH, ".//td[2]").text
        if NameandScore:
            name = NameandScore.split('（')[0]
        else:
            name = '-'

        # 评分
        score = re.search(r'（(\d+\.+\d+)）', NameandScore)
        if score:
            score = score.group(1)
        else:
            score = '-'
        # 导演
        director = element.find_element(By.XPATH, ".//td[3]").text

        # 票房
        number_text = element.find_element(By.XPATH, ".//td[4]").text
        number = re.match(r'\d+', number_text)
        if number:
            number = number.group()
        else:
            number = '-'

        # 保存信息
        movie_data.append({
            'name': name,
            'year': year,
            'nation_CN': nation_CN,
            'score': score,
            'director': director,
            'number': number,
            'submit': '小微',
        })

    # print(movie_data)
    return movie_data


# 进入下一页
def click_page(driver: str):
    try:
        next_button = driver.find_element(By.XPATH, "//a[@class='paginate_button next']")
        next_button.click()
        time.sleep(2)
        return True
    except:
        return None


# 获取所有网页信息
def scrape_all_pages(driver: str):
    all_data = []
    page_number = 1
    while True:
        # 获取当页数据
        print(f"当前正在抓取第{page_number}页数据....")
        page_content = catch_info(driver)
        if not page_content:
            print('当前页面内容为空.....抓取结束')
        all_data.extend(page_content)

        # 进入下一页
        result = click_page(driver)
        page_number += 1
        print(result)
        if not result:
            print("没有下一页数据了，抓取结束。")
            break
    return all_data


def main(args):
    pass