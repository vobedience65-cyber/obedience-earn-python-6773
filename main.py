import asyncio
import requests

# List of targets to monitor (e.g., product URLs or API endpoints)
TARGETS = ["https://api.example.com/price1", "https://api.example.com/price2"]
THRESHOLD = 100.0

async def check_price(url):
    try:
        # Using requests in a thread to avoid blocking asyncio loop
        loop = asyncio.get_event_loop()
        response = await loop.run_in_executor(None, requests.get, url)
        data = response.json()
        price = data.get('price', float('inf'))
        
        if price < THRESHOLD:
            print(f"[PROFIT OPPORTUNITY] {url} is now {price}!")
            # Add logic here to trigger a buy order or send a notification
    except Exception as e:
        print(f"Error checking {url}: {e}")

async def main():
    print("Monitoring targets for profit opportunities...")
    while True:
        tasks = [check_price(url) for url in TARGETS]
        await asyncio.gather(*tasks)
        await asyncio.sleep(60)  # Check every minute

if __name__ == "__main__":
    asyncio.run(main())