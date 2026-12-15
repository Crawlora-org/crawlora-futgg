import os

from crawlora_futgg import FUTGGClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with FUTGGClient(api_key=api_key) as client:
    fc27_players = client.fc27_players(count=3)
    print('fc27_players', fc27_players)
    fc27_prices = client.fc27_prices(dataset='player-prices-ps5-dyn')
    print('fc27_prices', fc27_prices)
