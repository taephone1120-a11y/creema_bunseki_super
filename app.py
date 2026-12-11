# 商品ページに1回だけアクセスして確認するツール（再試行なし）
import re
import requests
import streamlit as st
from bs4 import BeautifulSoup

st.set_page_config(page_title="Creema 1件確認ツール", page_icon="💎")
st.title("💎 Creema 1件確認ツール")

url = st.text_input("商品ページのURL", value="https://www.creema.jp/item/21254459/detail")

HEADERS = {  # 元のコードと同じ設定
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "ja,en-US;q=0.9,en;q=0.8",
}

if st.button("1回だけアクセスする", type="primary"):
    m = re.match(r"https://www\.creema\.jp/item/(\d+)/detail", url.strip())
    if not m:
        st.error("https://www.creema.jp/item/数字/detail の形で入力してください。")
        st.stop()

    try:
        res = requests.get(m.group(0), headers=HEADERS, timeout=10)
    except requests.exceptions.RequestException as e:
        st.error(f"通信できませんでした: {type(e).__name__}")
        st.stop()

    st.write(f"HTTPステータス: {res.status_code} / 受信サイズ: {len(res.content)} bytes")

    if res.status_code != 200:
        st.error("取得できませんでした。繰り返しアクセスしないでください。")
        st.stop()

    soup = BeautifulSoup(res.content, "html.parser")

    def text(selector):
        tag = soup.select_one(selector)
        return tag.get_text(" ", strip=True) if tag else "見つかりません"

    price = re.search(r"[¥￥]\s*[\d,]+", soup.get_text(" ", strip=True))

    st.success("取得できました。")
    st.table({
        "内容": {
            "商品名": text("h1"),
            "価格（ページ内で最初の金額）": price.group(0) if price else "見つかりません",
            "作家の総評価数": text("#js-creator-rating-average .p-item-detail-creator__rating-count"),
            "購入者数の欄": text(".p-item-detail-info__item--left"),
        }
    })
    st.write("**作品紹介文**")
    st.text(text(".p-item-detail-description, .p-item-detail__description"))
