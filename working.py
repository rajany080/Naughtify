from CoreLogic.core import Naughtify
import asyncio

async def instantiate_naughtify():
    naughtify_instance = Naughtify(db_type="postgres", db_url="postgres://postgres:test@localhost:5433/postgres", service_config={"key": "value"})
    return naughtify_instance

async def send_notification():
    naughtify_instance = await instantiate_naughtify()
    await naughtify_instance.connect_to_db()
    print("Notification sent!")
    

if __name__ == "__main__":

    asyncio.run(send_notification())