import requests
from lxml import html

def check_availability(url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.7204.184 Safari/537.36',
        'Accept-Language': 'en-US,en;q=0.9'
    }

    try:
        print("\n🌐 Fetching product page...\n")
        response = requests.get(url, headers=headers)

        if response.status_code != 200:
            print(f"❌ Failed to fetch page (status code: {response.status_code})")
            return

        doc = html.fromstring(response.content)

        xpath_expr = '//div[contains(@id,"availability")]//span//text()'
        raw_text = doc.xpath(xpath_expr)
        availability = ''.join(raw_text).strip()

        if availability:
            print(f"📦 Product Availability: {availability}")
        else:
            print("⚠️ Could not determine availability. It might be out of stock or blocked.")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    print("=== Amazon Product Availability Checker ===")
    product_url = input("🔗 Enter the full Amazon product URL:\n> ").strip()
    check_availability(product_url)
