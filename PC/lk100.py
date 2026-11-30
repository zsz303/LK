'''
https://leetcode.cn/studyplan/top-100-liked/
'''

import os
import requests
from bs4 import BeautifulSoup

print(os.getcwd())
os.chdir("data/lk100")
print(os.getcwd())

url = "https://leetcode.cn/studyplan/top-100-liked/"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36 Edg/156.0.0.0'
}                   
for start_num in range(0,250,25):
    response = requests.get(f'{url}',headers=headers)
    response.encoding = 'utf-8'
    html = response.text  #获取响应内容
    soup = BeautifulSoup(html, 'html.parser') #解析html
    all_titles = soup.find_all("div",attrs={'class':'w-full overflow-hidden rounded-lg border-[1.5px] border-lc-fill-02 dark:border-dark-lc-fill-02'})
    

    for item in all_titles:
        slug = item["data-e2e-slug"]
        status = item.get("data-e2e-status", "")

        title = item.select_one(".truncate").get_text(strip=True)
        difficulty = item.select_one("p").get_text(strip=True)

        # 圆角标签：第 1 个是题号(#1)，后面是标签
        badges = [s.get_text(strip=True) for s in item.select("span.rounded-full")]
        number = badges[0] if badges else ""
        tags = badges[1:] if len(badges) > 1 else []
        print(number,title,difficulty,status,slug)

    
