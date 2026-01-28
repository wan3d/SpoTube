import os
from dotenv import load_dotenv

load_dotenv()

clientID = os.getenv("SPOTIPY_CLIENT_ID")
clientSecret = os.getenv("SPOTIPY_CLIENT_SECRET")

clientSecretFile = os.getenv("CLIENT_SECRETS_FILE")
clientScope = os.getenv("SCOPES")
APIServiceName = os.getenv("API_SERVICE_NAME")
APIVersion = os.getenv("API_VERSION")


