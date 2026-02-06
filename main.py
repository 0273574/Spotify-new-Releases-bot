import requests
import json
import time
import datetime
import schedule

keys = open("keys.txt", 'r')
discord_webhook_url = keys.readline().strip()  
spotify_token = keys.readline().strip()
keys.close()

BASE_URL = 'https://api.spotify.com/v1/'

published = {}


def get_spotify_headers():
    return {
        'Authorization': f'Bearer {spotify_token}',
        'Content-Type': 'application/json'
    }


def get_new_releases():
    spotify_endpoint = f'{BASE_URL}browse/new-releases?limit=20'
    print(f"Pobieranie nowych wydań: {spotify_endpoint}")
    
    try:
        response = requests.get(spotify_endpoint, headers=get_spotify_headers())
        if response.ok:
            return response.json()
        else:
            print(f"Błąd API: {response.status_code}")
            return None
    except Exception as e:
        print(f"Błąd podczas pobierania danych: {e}")
        return None


def format_album_embed(album):
    """Formatuje embed dla Discord webhook (podobnie jak w old.py)"""
    main_artist = album['artists'][0]['name']
    
    feats = [artist['name'] for artist in album['artists'][1:]]
    
    if len(feats) > 0:
        description = f"**{main_artist}** ft. {', '.join(feats)} - {album['name']} właśnie wyszło!"
    else:
        description = f"**{main_artist}** - {album['name']} właśnie wyszło!"
    
    embed = {
        "title": f"🎵 {album['name']}",
        "description": description,
        "url": album['external_urls']['spotify'],
        "color": 1947988,  
        "fields": [
            {
                "name": "Typ",
                "value": album['album_type'].upper(),
                "inline": True
            },
            {
                "name": "Data wydania",
                "value": album['release_date'],
                "inline": True
            },
            {
                "name": "Artyści",
                "value": ', '.join([artist['name'] for artist in album['artists']]),
                "inline": False
            }
        ],
        "thumbnail": {
            "url": album['images'][0]['url'] if album['images'] else None
        },
        "footer": {
            "text": "Spotify New Releases"
        },
        "timestamp": datetime.datetime.utcnow().isoformat()
    }
    
    return embed


def send_webhook_message(album):
    album_id = album['id']
    
    if album_id in published:
        return False
    
    try:
        embed = format_album_embed(album)
        
        payload = {
            "embeds": [embed]
        }
        
        response = requests.post(
            discord_webhook_url,
            json=payload,
            headers={'Content-Type': 'application/json'}
        )
        
        if response.status_code == 204:
            published[album_id] = True
            print(f"✓ Wysłano: {album['name']} by {album['artists'][0]['name']}")
            return True
        else:
            print(f"Błąd webhook: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"Błąd podczas wysyłania wiadomości: {e}")
        return False


def check_new_releases():
    """Sprawdza nowe wydania (podobnie jak check_every_item w old.py)"""
    print(f"\n[{datetime.datetime.now()}] Sprawdzam nowe wydania...")
    
    data = get_new_releases()
    if not data or 'albums' not in data:
        print("Brak danych z API")
        return
    
    albums = data['albums']['items']
    new_count = 0
    
    for album in albums:
        if send_webhook_message(album):
            new_count += 1
            time.sleep(2)  
    
    print(f"[{datetime.datetime.now()}] Sprawdzanie zakończone. Nowych wydań: {new_count}")


if __name__ == "__main__":
    print("=" * 50)
    print("Bot Spotify -> Discord")
    print("=" * 50)
    print("Bot Launched")  
    
    check_new_releases()
    
    schedule.every().hour.at(":01").do(check_new_releases)
    
    print(f"\n✓ Bot uruchomiony!")
    print(f"✓ Sprawdzanie nowych wydań co godzinę o :01")
    print("=" * 50)
    
    while True:
        schedule.run_pending()
        time.sleep(1) 
