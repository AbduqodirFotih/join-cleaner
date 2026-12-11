import logging
from telegram.error import TelegramError
from telegram.ext import MessageHandler, filters
from common import run

async def clean(update, context):
    try:
        await update.effective_message.delete()
    except TelegramError:
        logging.warning('Unable to delete service message', exc_info=True)

if __name__ == '__main__':
    run([MessageHandler(filters.ChatType.GROUPS & (filters.StatusUpdate.NEW_CHAT_MEMBERS | filters.StatusUpdate.LEFT_CHAT_MEMBER), clean)])
