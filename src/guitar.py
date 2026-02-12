import stealth_requests as requests
from bs4 import BeautifulSoup
import json

def get_guitar_tab(song, artist):

    response = requests.get(f'https://www.ultimate-guitar.com/search.php?search_type=title&value={song}%20{artist}')

    soup = BeautifulSoup(response.text, 'html.parser')
    songs = json.loads(soup.find('div', class_="js-store").get('data-content'))['store']['page']['data']['results']

    tab_url = ''

    for song in songs:
        if 'type' in song and song['type'] == 'Tabs' and song['artist_name'].lower() == artist:
            tab_url = song['tab_url']
            break
    
    if tab_url == '':
        print('No songs found')
        return
    
    response = requests.get(tab_url)

    soup = BeautifulSoup(response.text, 'html.parser')

    song = soup.find('div', class_="js-store").get('data-content')

    tabs = json.loads(song)

    tabs = tabs['store']['page']['data']['tab_view']['wiki_tab']['content']
    replace_dict = {'[ch]': '', '[/ch]': '', '[tab]': '', '[/tab]': '', '&amp;': '&'}
    for i, j in replace_dict.items():
        tabs = tabs.replace(i, j)
        
    print(tabs)

    with open('guitar-tabs.txt', 'w', encoding='utf-8') as file: 
        file.write(tabs)