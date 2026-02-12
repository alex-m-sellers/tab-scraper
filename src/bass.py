import stealth_requests as requests
from bs4 import BeautifulSoup
import re
import html2text

def get_bass_tab(song, artist):

    response = requests.get(f'https://www.bigbasstabs.com/search.html?search={song}&type=songs')

    soup = BeautifulSoup(response.text, 'html.parser')

    song_list = soup.find('ul', class_='song-list')

    if song_list is None:
        print('No songs found')
        return
    
    curr_max_rating = 0
    curr_href = ''

    for li in song_list.find_all("li"):
        rating = int(re.search(r'\d+', li.find('div', class_='fullstars').get('style')).group())
        if artist in li.text.lower() and rating >= curr_max_rating:
            curr_max_rating = rating
            curr_href = li.find('a').get('href')

    response = requests.get(f'https://www.bigbasstabs.com{curr_href}') 

    soup = BeautifulSoup(response.text, 'html.parser')

    tabs = soup.find('pre', class_='song')

    print(html2text.html2text(tabs.prettify()))

    with open('bass-tabs.txt', 'w', encoding='utf-8') as file: 
        file.write(tabs.prettify())
    