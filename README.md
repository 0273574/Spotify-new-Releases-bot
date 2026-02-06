# Spotify New Releases Discord Bot

Bot automatycznie monitorujący nowe wydania muzyczne na Spotify i wysyłający powiadomienia na kanał Discord.

## Wymagania

```bash
pip install requests schedule
```

## Konfiguracja

Utwórz plik `keys.txt` z:
1. URL webhooka Discord (pierwsza linia)
2. Token Spotify API (druga linia)

```
https://discord.com/api/webhooks/YOUR_WEBHOOK_URL
YOUR_SPOTIFY_TOKEN
```

### Jak uzyskać webhook Discord?
1. Ustawienia kanału → Integracje → Webhooki
2. Utwórz nowy webhook i skopiuj URL

### Jak uzyskać token Spotify?
1. Przejdź do [Spotify for Developers](https://developer.spotify.com/dashboard)
2. Utwórz aplikację i pobierz client_secret i client_id
3. Później musisz wykonać requesta na podstawie tej dokumentacji gdzie otrzymasz swój TOKEN [Dokumentacja Spotify](https://developer.spotify.com/documentation/web-api/tutorials/client-credentials-flow)

## Uruchomienie

```bash
python main.py
```

Bot będzie sprawdzał nowe wydania co godzinę o :01 i wysyłał powiadomienia na Discord.

