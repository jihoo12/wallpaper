import requests
from bs4 import BeautifulSoup
import urllib.request
url = 'https://cn.bing.com/HPImageArchive.aspx?format=js&idx=0&n=1&nc=1618537156988&pid=hp&uhd=1&uhdwidth=2560&uhdheight=1440'
headers = {'User-Agent': 'Mozilla/5.0'}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, 'html.parser')
text = str(soup)
start = text.find("url")+6
end = start+117
result = text[start:end]
base ="https://www.bing.com/"
url1 = base+result
output = "today.jpg"
urllib.request.urlretrieve(url1, output)
