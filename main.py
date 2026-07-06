import asyncio
from desktop_notifier import DesktopNotifier

notifier = DesktopNotifier()

async def main():
    await notifier.send(title = "Merhaba",message = "Merhaba python")

asyncio.run(main())