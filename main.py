import spotipy
from spotipy.oauth2 import SpotifyOAuth
from credentials import clientID, clientSecret
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow

# Authenticate
scope = "user-follow-read"
redirect_url = "http://127.0.0.1:8080"
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=clientID,
    client_secret=clientSecret,
    redirect_uri=redirect_url,
    scope=scope
))

# Spotify
# playlist_id = "#"
s_playlist_id = "#" # Jesús

# Gets a dictionary that has within dicionaries
# of every song details
results = sp.playlist_items(playlist_id=s_playlist_id)
songsDict = {}

fileSongs = open("songs.txt", "a")

while results['next']:
    results = sp.next(results)

    for item in results['items']:
        conc = ""
        track = item['track']

        if track:
            track_name = track['name'] 
            fileSongs.write(track_name)

            for artist in track['artists']:
                conc = conc + str(artist['name']) + " "

            fileSongs.write(f" {conc}\n")

            songsDict[track_name] = conc



# ----------------------------------------------------------------------------------

import google_auth_oauthlib.flow
import googleapiclient.discovery
from credentials import clientSecretFile, APIVersion, APIServiceName

# Authentication flow
clientScope = ["https://www.googleapis.com/auth/youtube"]

flow = google_auth_oauthlib.flow.InstalledAppFlow.from_client_secrets_file(
    clientSecretFile, clientScope
)
credentials = flow.run_local_server(port=0)

youtube = googleapiclient.discovery.build(APIServiceName, APIVersion, credentials=credentials)

# Create playlist
'''try: 
    request = youtube.playlists().insert(
        part="snippet, status",
        body={
            "snippet":
            {
                "title": "Songs",
                "Description": "Testing"
            },
            "status":
            {
                "privacyStatus": "public"
            }
        }
        )
    response = request.execute()
    print("Playlist created!")

except googleapiclient.errors.HttpError as e:
    print(f"An HTTP error has occured...")'''

# YouTube
# yt_playlist_id = "#"
yt_playlist_id = "#"
nextPageToken = None
videosList = []

while True:
    playlist = youtube.playlistItems().list(
        part="snippet",
        playlistId=yt_playlist_id,
        maxResults =50,
        pageToken=nextPageToken
    ).execute()

    for item in playlist['items']:
        videosList.append(item['snippet']['resourceId']['videoId'])

    nextPageToken = playlist.get('nextPageToken')

    if not nextPageToken:
        break

for x, y in songsDict.items():
    # Search for songs
    request = youtube.search().list(
        q=f"{x} {y}",
        type="video",
        part="id,snippet",
        maxResults=3
    )
    response = request.execute()

    items = response['items']
    first_result = items[0]
    video_id = first_result['id']['videoId']

    try:
        if video_id not in videosList:
            response = youtube.playlistItems().insert(
                part="snippet",
                body={
                    "snippet":{
                        "playlistId": yt_playlist_id,
                        "resourceId":{
                            "kind": "youtube#video",
                            "videoId": video_id
                        }
                    }
                }
            ).execute()
        else:
            print(f"ID {video_id} is currently in the list")

    except Exception as e:
        print("An error has occurred!")



