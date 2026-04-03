import re

import markdownify
import requests
from bs4 import BeautifulSoup


def scrape_page_to_md(url, output_file, headers=None):
    """
    爬取单个网页内容并追加到Markdown文件，使用页面标题作为二级标题
    Args:
        url (str): 要爬取的网页URL
        output_file (str): 输出的Markdown文件名
        headers (dict): 可选的请求头
    """
    try:
        # 获取网页内容
        response = requests.get(url, headers=headers or {})
        response.raise_for_status()
        # 解析HTML
        soup = BeautifulSoup(response.text, 'html.parser')
        # 获取页面标题
        page_title = soup.title.string if soup.title else "无标题"
        # 找到主要内容区域（根据实际网页结构调整选择器）
        content_div = soup.find('div', class_='lia-message-body-wrapper lia-component-message-view-widget-body')
        if not content_div:
            print(f"警告: 未找到主要内容区域，URL: {url}")
            return
        # 转换为Markdown
        markdown_content = markdownify.markdownify(str(content_div), heading_style="ATX")
        # 追加到文件
        with open(output_file, 'a', encoding='utf-8') as f:
            f.write(f"\n\n# {extract_main_title(page_title)}\n\n")  # 添加二级标题
            f.write(f"*来源: [{url}]({url})*\n\n")  # 添加来源链接
            f.write(markdown_content)
        print(f"成功爬取: {extract_main_title(page_title)}")
    except Exception as e:
        print(f"爬取失败 {url}: {str(e)}")


def batch_scrape_to_md(url_list, output_file, headers=None, delay=1):
    """
    批量爬取多个网页到同一个Markdown文件
    Args:
        url_list (list): 要爬取的URL列表
        output_file (str): 输出的Markdown文件名
        headers (dict): 可选的请求头
        delay (int): 请求间隔(秒)，避免被封
    """
    import time
    # 清空或创建文件
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("# 网页内容汇总\n\n")
    # 遍历URL列表
    for i, url in enumerate(url_list, 1):
        print(f"正在处理 ({i}/{len(url_list)}): {url}")
        scrape_page_to_md(url, output_file, headers)
        if i < len(url_list):  # 最后一个URL不需要等待
            time.sleep(delay)
    print(f"\n所有内容已保存到: {output_file}")


def extract_main_title(title):
    # 去掉开头标签
    title = re.sub(r'^【.*?】', '', title)
    # 以第一个连字符 - 为界（允许前面是中文句号、空格、英文标点等）
    split_parts = re.split(r'\s*-\s*', title, maxsplit=1)
    main_title = split_parts[0].strip()
    return "✅" + main_title


def get_urls(category):
    url = "https://h30471.www3.hp.com/plugins/custom/hp/hpcn/gz-hp.custom-filter"

    headers = {
        "Accept": "*/*",
        "Accept-Language": "zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7",
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
        "Origin": "https://h30471.www3.hp.com",
        "Referer": "https://h30471.www3.hp.com/t5/da-yin-ji-zhi-shi-ku/tkb-p/printers-knowledge-base",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0",
        "X-Requested-With": "XMLHttpRequest",
        # 其余的 headers（如 sec-ch-ua、sec-fetch-*）通常不是必需的
    }

    # 请求体参数（form 表单）
    data = {
        # "boardID": "printers-knowledge-base",
        "boardID": category,
        "sortlist": "recentarticles",
        "offset": 0,
        "limit": 300,
        "pageName": "TkbPage",
        "label": ""
    }

    # 可选：添加 Cookie（如未登录或服务器无验证机制可省略）
    cookies = {
        # 示例：最少提供有用的 cookie，比如登录态、必要识别码，避免携带过多垃圾 cookie
        # "s_internal": "1",
        # "_ga": "GA1.1.771469356.1743561871",
    }

    response = requests.post(url, headers=headers, data=data, cookies=cookies)

    soup = BeautifulSoup(response.text, 'html.parser')

    base_url = "https://h30471.www3.hp.com"

    # 获取所有 li 中的 a 标签 href
    links = []
    for li in soup.select('li.article-list-item'):
        a_tag = li.select_one('h3.article-head a[href]')
        if a_tag:
            href = a_tag['href']
            full_url = base_url + href
            links.append(full_url)

    # 输出结果
    print(category, "url获取完成，共：", len(links))
    return links


def get_all_urls():
    categorys = ["notebooks-knowledge-base", "printers-knowledge-base", "gaming-knowledge-base",
                 "desktop-knowledge-base"]
    all_urls = []
    for category in categorys:
        urls = get_urls(category)
        all_urls.extend(urls)
        print("all_urls 共：", len(all_urls))
    return all_urls


if __name__ == "__main__":
    # 自定义请求头
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    # 1. 获取所有文章URL
    article_urls = get_all_urls()
    print(f"找到 {len(article_urls)} 篇文章")
    # 2. 批量爬取并保存到Markdown
    batch_scrape_to_md(
        url_list=article_urls,
        output_file="docs/Q&A Knowledge base.md",
        headers=headers,
        delay=1
    )
