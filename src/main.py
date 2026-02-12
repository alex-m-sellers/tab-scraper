from guitar import get_guitar_tab
from bass import get_bass_tab

def main():
    while True:
        print('Enter song title:')
        song = input().lower().strip()

        print('Enter artist:')
        artist = input().lower().strip()

        print('Guitar or bass?')
        instrument = input().lower().strip()

        if instrument == 'guitar':
            get_guitar_tab(song, artist)
        elif instrument == 'bass':
            get_bass_tab(song, artist)
        else:
            print('I only do 2 things...')
        
        print('Would you like to search for another? yes/no')
        another = input().lower().strip()
        if another != 'yes':
            break

main()