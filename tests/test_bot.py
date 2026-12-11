import unittest
from unittest.mock import AsyncMock, MagicMock
from telegram.error import BadRequest
import bot

class CleanerTests(unittest.IsolatedAsyncioTestCase):
    async def test_service_message_deleted(self):
        update=MagicMock(); update.effective_message.delete=AsyncMock()
        await bot.clean(update,None)
        update.effective_message.delete.assert_awaited_once()
    async def test_failed_delete_is_handled(self):
        update=MagicMock(); update.effective_message.delete=AsyncMock(side_effect=BadRequest('forbidden'))
        with self.assertLogs(level='WARNING'): await bot.clean(update,None)
