from os import getenv

from dotenv import load_dotenv

load_dotenv()


API_ID = int(getenv("13556294"))
API_HASH = getenv("bb829d80eebf4614fc678b26a6591324")

BOT_TOKEN = getenv("7222892451:AAErG_-HaW603DY2nDKwCEPxhCbYfJTTnjE", None)
DURATION_LIMIT = int(getenv("120", "120"))

OWNER_ID = int(getenv("5374210828"))

PING_IMG = getenv("PING_IMG", "https://telegra.ph/file/d94282b2b384e5484f07e.jpg")
START_IMG = getenv("START_IMG", "https://telegra.ph/file/c767851dd771ae6b0de75.jpg")
BOT_USERNAME = getenv("TANISAHMUSICBOT","")
SESSION = getenv("BQCn6J4AYHwxxyCNz88uglmevafTXTxDl-DWVmeGi7De6OcZfdGMmLUEl4fQ3pMYRcXVq9QY_1SXxhGsUZQjDYF7GKtx_TnIZLu3l93om-eNLZIa4o91XDSP1iIx1j5PoksbbLRe8quZ2JVudFe3YGltzHItVa2Uud71XWOtcw2YoaHkAqJHP-01uEkTruatzvuHxPgFkZ8ZOwT07bRYiC9lph0i7itANFOTBX7tBQHOTB75CzzxOsF3PwfytMwsDak24lo-LeXAH8dwWL1p0NpLJRYWyvhxJ4Gs7ZxYqYmECJ17yJwJn04-Po2I6h_T5AL7cXtMamGlTE9S9Psq7C8Bj0SswAAAAAF40PxbAA 
", None)

SUPPORT_CHAT = getenv("SUPPORT_CHAT","https://t.me/bot_bot_0821")
SUPPORT_CHANNEL = getenv("SUPPORT_CHANNEL", "https://t.me/himu_ka_world")

SUDO_USERS = list(map(int, getenv("6426953195", "").split()))


FAILED = "https://telegra.ph/file/d94282b2b384e5484f07e.jpg"
