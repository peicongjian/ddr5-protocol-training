#!/usr/bin/env python3
import requests
from bs4 import BeautifulSoup
import re

def get_baidu_news(url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.encoding = 'utf-8'
        soup = BeautifulSoup(response.text, 'html.parser')
        
        news_list = []
        # 查找搜索结果中的新闻条目
        for result in soup.find_all('div', class_='result'):
            # 提取标题
            title_tag = result.find('h3')
            if not title_tag:
                continue
                
            title = title_tag.text.strip()
            
            # 提取链接
            link_tag = title_tag.find('a')
            if not link_tag or 'href' not in link_tag.attrs:
                continue
                
            link = link_tag['href']
            
            # 不过滤链接类型，直接收集
            news_list.append({'title': title, 'url': link})
            
            if len(news_list) >= 3:
                break
                
        return news_list
    except Exception as e:
        print(f"Error: {e}")
        return []

if __name__ == '__main__':
    url = 'https://www.baidu.com/s?wd=2026年2月12日 SSD 新闻'
    news_list = get_baidu_news(url)
    
    if news_list:
        for i, news in enumerate(news_list, 1):
            print(f"{i}. {news['title']}")
            print(f"   {news['url']}")
            print()
    else:
        print("未找到符合条件的新闻")
