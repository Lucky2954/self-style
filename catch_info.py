import requests
import logging
from bs4 import BeautifulSoup
from pathlib import Path



#配置
main_url = "http://www.people.com.cn/"
headers = {
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36",
    "Accept":"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language":"zh-CN,zh;q=0.9,en;q=0.8",
    "Accept-Encoding":"gzip, deflate",
    "Connection":"keep-alive",
}
Output_PATH = Path.home() / "Desktop" / "文本.txt"
TIMEOUT = 10

#进入主页面，获取子页面链接
def fetch_page(main_url:str):
    try:
        response = requests.get(main_url, headers=headers, timeout=10)   #对目标网页发送一个GET请求
        response.raise_for_status()  #检查HTTP是否响应错误
        response.encoding = response.apparent_encoding  #自动检测编码，防止编译错误
        return response.text
    except requests.RequestException as e:
        logging.warning(f"请求出错：{e}")
        return None

def extract_first_news_link(html:str):
    soup = BeautifulSoup(html, 'html.parser')
    container = soup.find('ul', class_='cf blist1 blist2')
    if container is None:
        logging.error('未找到主页面的新闻列表容器')
        return None
    first_link = container.find('a')
    if not first_link or not first_link.get('href'):
        logging.error('未找到有效的新闻链接')
        return None
    return first_link['href']

def extract_article_content(html:str):
    detail_soup = BeautifulSoup(html, 'html.parser')
    content_div = detail_soup.find('div', class_='rm_txt_con cf')
    if not content_div:
        logging.error("未找到文章内容容器")
        return None
    first_p = content_div.find('p', recursive=False)
    return first_p.get_text(strip=True) if first_p else None
    # logging.info(first_p.text)

def save_to_file(content:str,path:Path):
    try:
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(content,encoding='utf-8')
        logging.info(f"内容已保存至: {path}")
    except IOError as e:
        logging.error(f"写入文件失败: {e}")

def main():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H-%M-%S',
        encoding='utf-8'
    )
    #1、获取主页
    main_html = fetch_page(main_url)
    if not main_html:
        return

    #2、提取子页面链接
    detail_url = extract_first_news_link(main_html)
    if not detail_url:
        return
    logging.info(f"子网页 URL: {detail_url}")

    #3、获取详情页
    detail_html = fetch_page(detail_url)
    if not detail_html:
        return

    #4、提取内容
    content = extract_article_content(detail_html)
    if not content:
        logging.error("未能提取文章内容")
        return
    logging.info(f"文章内容预览: {content[:100]}...")

    #5、保存
    save_to_file(content,Output_PATH)

if __name__ =="__main__":
    main()

"""
try:
    response = requests.get(main_url,headers=headers,timeout=10)
    response.raise_for_status()
    response.encoding = response.apparent_encoding

    soup = BeautifulSoup(response.text,'html.parser')
    container = soup.find('ul',class_='cf blist1 blist2')
    if container is None:
        logging.error('未找到主页面的新闻列表容器')

    title = container.find('a')
    if not title or not title.get('href'):
        logging.error('未找到有效的新闻链接')
    logging.info(f"子网页url:{title['href']}")

except requests.RequestException as e:
    logging.warning(f"请求出错：{e}")
except Exception as e:
    logging.error(f"解析或处理失败:{e}")

#进入子页面，获取子页面中的文章内容
try:
    detail_response = requests.get(title['href'],headers=headers)
    detail_response.raise_for_status()
    detail_response.encoding = detail_response.apparent_encoding

    detail_soup = BeautifulSoup(detail_response.text,'html.parser')
    detail_container = detail_soup.find('div',class_='rm_txt_con cf')
    detail_text = detail_container.find('p',recursive=False)
    logging.info(detail_text.text)

except requests.RequestException as e:
    logging.warning(f"请求出错:{e}")
except Exception as e:
    logging.error(f"解析或处理失败：{e}")

#将内容存入文本txt中
with open('C:/Users/zjh/Desktop/文本.txt',"w",encoding='utf-8') as f:
    f.write(detail_text.text)
"""