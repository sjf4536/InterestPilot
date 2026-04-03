import requests
from bs4 import BeautifulSoup
import re
import time


# 获取总页数
def get_total_pages(response_text):
    soup = BeautifulSoup(response_text, "html.parser")
    last_page = soup.find("a", {"title": "尾页"})
    if not last_page:
        return 1
    last_page_link = last_page["href"]
    match = re.search(r"p=(\d+)", last_page_link)
    return int(match.group(1)) if match else 1


# 确定产品类型
def determine_product_type(url):
    if "laptops" in url:
        return "笔记本电脑"
    elif "desktops" in url:
        return "台式机"
    elif "printers" in url:
        return "打印机"
    elif "monitors" in url:
        return "显示器"
    return "其他"


# 解析单个产品信息
def parse_single_product(product_element):
    title_tag = product_element.select_one("strong.product.name a h2")
    title = title_tag.get_text(strip=True) if title_tag else ""

    link_tag = product_element.select_one("strong.product.name a")
    link = link_tag["href"] if link_tag else ""

    img_tag = product_element.select_one("img.product-image-photo")
    img_url = ""
    if img_tag:
        img_url = img_tag.get("data-src") or img_tag.get("src", "")

    price_tag = product_element.select_one("span.price-wrapper .price")
    price = price_tag.get_text(strip=True) if price_tag else ""

    features_list = []
    features_ul = product_element.select_one("div.product-desc-features ul")
    if features_ul:
        feature_items = features_ul.select("li")
        for item in feature_items:
            features_list.append(item.get_text(strip=True))

    product_tags = ";".join(features_list) if features_list else ""

    return {
        "title": title,
        "link": link,
        "img_url": img_url,
        "price": price,
        "tags": product_tags
    }


# 写入单个产品到 Markdown 文件
def write_product_to_markdown(product, product_type, file_handle):
    file_handle.write(f"## ✅产品名称：{product['title']}\n\n")
    file_handle.write(f"- **官方链接**: [{product['link']}]({product['link']})\n")
    if product["img_url"]:
        file_handle.write(f"- **产品图片**: ![产品图片]({product['img_url']})\n\n")
    else:
        file_handle.write("- **图片链接**: 无\n\n")
    file_handle.write(f"- **产品价格**: {product['price']}\n")
    file_handle.write(f"- **产品类型**: {product_type}\n")
    file_handle.write(f"- **Tag**: {product['tags']}\n\n")


# 爬取产品数据
def scrape_product_data(url, file_handle):
    headers = {
        "Accept": "*/*",
        "Accept-Language": "zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7",
        "Connection": "keep-alive",
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-origin",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36 Edg/139.0.0.0",
        "sec-ch-ua": '"Not;A=Brand";v="99", "Microsoft Edge";v="139", "Chromium";v="139"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"'
    }

    cookies = {
        "_ga_C76REMCJ8T": "GS1.1.1745746103.2.0.1745746103.0.0.0",
        "_ga": "GA1.1.771469356.1743561871",
    }

    product_type = determine_product_type(url)

    try:
        response = requests.get(url, headers=headers, cookies=cookies, timeout=500)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"请求失败 {url}: {e}")
        return

    total_pages = get_total_pages(response.text)
    print(f"总页数: {total_pages}")

    for page in range(1, total_pages + 1):
        page_url = re.sub(r"p=\d+", f"p={page}", url)
        print(f"  正在爬取第 {page} 页: {page_url}")

        try:
            resp = requests.get(page_url, headers=headers, timeout=500)
            resp.raise_for_status()
        except requests.RequestException as e:
            print(f"请求第{page}页失败: {e}")
            continue

        soup = BeautifulSoup(resp.text, "html.parser")
        products = soup.select("li.item.product.product-item")

        for p in products:
            product = parse_single_product(p)
            write_product_to_markdown(product, product_type, file_handle)
            print(f"提取产品：{product['title']} 成功")

        time.sleep(2)


# 示例用法
if __name__ == "__main__":
    urls = [
        "https://www.hpstore.cn/laptops-tablets.html?p=1&product_list_limit=30",
        "https://www.hpstore.cn/desktops.html?p=1&product_list_limit=30",
        "https://www.hpstore.cn/printers.html?p=1&product_list_limit=30",
        "https://www.hpstore.cn/monitors.html?p=1&product_list_limit=30"
    ]

    with open("docs/hp_products.md", "w", newline="", encoding="utf-8-sig") as f:
        for product_url in urls:
            print(f"\n正在处理 {product_url}")
            try:
                scrape_product_data(product_url, f)
            except Exception as e:
                print(f"处理URL {product_url} 时出错: {e}")
                continue

    print("\n✅ 数据已保存到 hp_products.md")
