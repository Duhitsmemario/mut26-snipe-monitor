import os
import requests
import time
from datetime import datetime

DISCORD_WEBHOOK = os.environ.get("DISCORD_WEBHOOK")

# Cards with fixed price alerts
TARGET_CARDS = {
    "Steve Atwater Gold Rush": 3000000,
    "Ken Houston Eternals": 3000000,
}

# Placeholder until MUT.gg data source is confirmed
def get_mut_data():
    """
    This function will pull Xbox MUT 26 auction data.
    We will connect it to the MUT.gg source after testing the endpoint.
    """
    return []


def send_discord(message):
    if not DISCORD_WEBHOOK:
        print("Missing Discord webhook")
        return

    requests.post(
        DISCORD_WEBHOOK,
        json={"content": message},
        timeout=10
    )


def check_cards():
    cards = get_mut_data()

    for card in cards:
        name = card["name"]
        price = card["price"]
        market_price = card["market_price"]

        # Fixed card alerts
        if name in TARGET_CARDS:
            if price <= TARGET_CARDS[name]:
                send_discord(
                    f"🚨 MUT 26 SNIPE FOUND 🚨\n"
                    f"{name}\n"
                    f"Price: {price:,} coins"
                )

        # 50% discount alerts
        if card.get("program") in ["Eternals", "Red Zone Royale"]:
            if card.get("overall") == 99:
                if price <= market_price * 0.5:
                    send_discord(
                        f"🚨 50% OFF MUT SNIPE 🚨\n"
                        f"{name}\n"
                        f"Listed: {price:,}\n"
                        f"MUT.GG Value: {market_price:,}"
                    )


while True:
    try:
        check_cards()
    except Exception as e:
        print(e)

    time.sleep(60)
