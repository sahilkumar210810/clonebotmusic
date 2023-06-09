from TanisahMusic import tanisahdb
from TanisahMusic.Helpers import remove_active_chat


async def _clear_(chat_id):
    try:
        tanisahdb[chat_id] = []
        await remove_active_chat(chat_id)
    except:
        return
