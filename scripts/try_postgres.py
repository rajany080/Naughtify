from CoreLogic.core import Naughtify
import asyncio

try:
    n = Naughtify(db_type='postgres', db_url='postgresql://postgres:test@localhost:5433/postgres', service_config={})
    print('Naughtify created, now attempting connect...')
    conn = asyncio.run(n.connect_to_db())
    print('Connected:', conn)
except Exception as e:
    print('ERROR:', type(e).__name__, e)
