# import spotipy
# from spotipy.oauth2 import SpotifyClientCredentials

# # 1. Apni Details yahan likhein
# # Client ID aapki screenshot se mene le li hai
# CLIENT_ID = '7c394da70ac44d339fdc38fb0cbc148d'
# # Secret aapne Dashboard se "View Secret" karke nikaalna hai
# CLIENT_SECRET = '----' 

# # 2. Spotify se connection banayein
# auth_manager = SpotifyClientCredentials(client_id=CLIENT_ID, client_secret=CLIENT_SECRET)
# sp = spotipy.Spotify(auth_manager=auth_manager)

# # 3. Data mangwaein (Misal ke taur par Atif Aslam ke gane)
# print("--- Spotify se Data aa raha hai... ---")
# results = sp.search(q='Atif Aslam', limit=5, type='track')

# # 4. Results ko screen par dikhaein
# for track in results['tracks']['items']:
#     name = track['name']
#     popularity = track['popularity']
#     print(f"Gana: {name} | Popularity: {popularity}")
import requests
import pandas as pd
from sqlalchemy import create_engine

# 1. Extraction (Wahi purana code)
ARTIST = 'Atif Aslam'
url = f"https://itunes.apple.com/search?term={ARTIST}&limit=10&entity=song"

try:
    response = requests.get(url)
    data = response.json()
    results = data['results']
    
    track_list = []
    for track in results:
        track_list.append({
            'song_name': track.get('trackName'),
            'album_name': track.get('collectionName'),
            'release_date': track.get('releaseDate')[:10]
        })

    df = pd.DataFrame(track_list)
    print("--- Data Table ready hai ---")
    print(df)

    # 2. Loading (MySQL mein bhejnah)
    # Yaad rahe: 'root:APNA_PASSWORD@localhost/music_db'
    engine = create_engine('mysql+pymysql://root:---@localhost/music_db') # 'admin123' ki jagah apna password likhein
    
    df.to_sql('atif_songs', con=engine, if_exists='append', index=False)
    print("\n--- Mubarak ho! Data MySQL mein save ho gaya! ---")

except Exception as e:
    print(f"Error: {e}")