
import requests
from bs4 import BeautifulSoup

def main():


    """
    url = "https://naver.com"
    response = requests.get(url)
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')
        title = soup.title.string if soup.title else 'No title found'
        print(f"Page Title: {title}")
    else:
        print(f"Failed to retrieve page. Status code: {response.status_code}")
"""

    html = """
<nav class="menu-box-1" id="menu-box">
<ul>
    <li>
    <a class="naver" href="https://www.naver.com">네이버로 이동</a>
    <div class="box-1" id="div_box">div 박스</di>
    </li>
    <li>
    <a class="google" href="https://www.google.com">구글로 이동</a>
    </li>
    <li>
    <a class="daum" href="https://www.daum.net">다음으로 이동</a>
    </li>
</ul>
</nav>
    """
    soup = BeautifulSoup(html, 'html.parser')
    #print(soup)
    a_tags=soup.find_all('a') 


    for i, a in enumerate(a_tags):
        a_text = a.get_text(strip=True)
        print(f"Link {i}: Text: {a_text}, URL: {a['href']}")
    print('#'*100)
    print(soup.select_one('li > a'))   #li의 자식인 a엘리먼트 중에 첫 번째 a를 찾아서 반환
    print('$'*100)
    print(soup.select_one('.box-1'))   #class가 box-1인 첫 번째 요소를 찾아서 반환
    print('%'*100)
    print(soup.select_one('#div_box'))   #id가 div_box인 요소를 찾아서 반환


if __name__ == "__main__":
    main()
