# 商品ページを1回だけ取得できるか確認する（再試行なし）
import re
import requests
from bs4 import BeautifulSoup

URL = "https://www.creema.jp/item/21254459/detail"
HEADERS = {  # Creema.py と同じ設定
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "ja,en-US;q=0.9,en;q=0.8",
}

res = requests.get(URL, headers=HEADERS, timeout=10)
print("HTTPステータス:", res.status_code)
print("受信サイズ:", len(res.content), "bytes")

if res.status_code != 200:
    print("→ 取得できませんでした。繰り返し実行しないでください。")
else:
    soup = BeautifulSoup(res.content, "html.parser")

    def text(selector):
        tag = soup.select_one(selector)
        return tag.get_text(" ", strip=True) if tag else "見つかりません"

    price = re.search(r"[¥￥]\s*[\d,]+", soup.get_text(" ", strip=True))
    print("→ 取得できました。")
    print("商品名:", text("h1"))
    print("価格(ページ内で最初の金額):", price.group(0) if price else "見つかりません")
    print("作家の総評価数:", text("#js-creator-rating-average .p-item-detail-creator__rating-count"))
    print("購入者数の欄:", text(".p-item-detail-info__item--left"))
