from telethon import TelegramClient
import asyncio

# Your API credentials
api_id = 25111234
api_hash = "19e82b91d17687d4d36f6ad793837db5"

# Define each group with its own message + interval
groups = [
    {
        "id": -1001219085941,  # Group 1 (every 30s, shorter msg)
        "message": """Tired Of Creating Groups for future ❓
I can do it for you 😊
For 50 Groups 0.5$ only
Message + Group Name ✔️ (0.01$ per)
Method also available""",
        "interval": 30
    },
    {
        "id": -100121908594,  # Group 2 (every 2 min, full msg)
        "message": """Tired Of Creating Groups for future ❓
I can do it for you 😊
For 50 Groups 0.5$ only
Message + Group Name ✔️ (0.01$ per)
Method also available

This is an automated msg I did with program""",
        "interval": 120
    },
    {
        "id": -1002870635857,  # Group 3
        "message": """Tired Of Creating Groups for future ❓
I can do it for you 😊
For 50 Groups 0.5$ only
Message + Group Name ✔️ (0.01$ per)
Method also available

This is an automated msg I did with program""",
        "interval": 120
    },
    {
        "id": -1001582008463,  # Group 4
        "message": """Tired Of Creating Groups for future ❓
I can do it for you 😊
For 50 Groups 0.5$ only
Message + Group Name ✔️ (0.01$ per)
Method also available

This is an automated msg I did with program""",
        "interval": 120
    },
    {
        "id": -1002637525871,  # Group 5
        "message": """Tired Of Creating Groups for future ❓
I can do it for you 😊
For 50 Groups 0.5$ only
Message + Group Name ✔️ (0.01$ per)
Method also available

This is an automated msg I did with program""",
        "interval": 120
    }
]

async def send_to_group(client, group):
    while True:
        try:
            await client.send_message(group["id"], group["message"])
            print(f"Sent to {group['id']}")
        except Exception as e:
            print(f"Error sending to {group['id']}: {e}")
        await asyncio.sleep(group["interval"])

async def main():
    client = TelegramClient("mysession", api_id, api_hash)
    await client.start()

    tasks = [asyncio.create_task(send_to_group(client, g)) for g in groups]
    await asyncio.gather(*tasks)

asyncio.run(main())
