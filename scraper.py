import requests
from bs4 import BeautifulSoup

url = "https://www.amazon.in/Apple-MacBook-13-inch-10-core-Unified/dp/B0DZDDV7GC/ref=sr_1_1_sspa?adgrpid=59689511955&dib=eyJ2IjoiMSJ9.cxg64j71asHtIpoHuVSkMwkYx4HHZa4NLKCqARgQ3r3FORjLM9-fWiW1P61op2LgWodnGEwXm5lxySLJrVuf67-YAy-MFqwAOYX_aFAWimaqVZTvU0TrIxf-tA1I3St2yttty4LKkthE_AVs0IJySSZKkIJldqsK5ESF4x-JwANyET57xzT7hX-tV1Gp11rfDUPp1e-qVzCl_J_4Fdv67YhA6n_oNrhb-wXGsF0iKc0.ZXL_oF0832hVk1y4NH4_E7oXYbPiYBhJp1TWO7dxFw8&dib_tag=se&ext_vrnc=hi&hvadid=398124767717&hvdev=c&hvlocphy=9149631&hvnetw=g&hvqmt=e&hvrand=6319919634092595740&hvtargid=kwd-1229046887165&hydadcr=26949_2178297&keywords=macbook%2Bair%2Bm4&mcid=d8ed1bb2af423fa3824046888bd1f414&qid=1764613107&sr=8-1-spons&aref=45oHvhQI9F&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY&th=1"

response = requests.get(url)

soup = BeautifulSoup(response.content, "html.parser")

price_text = soup.find(class_="a-price-whole").get_text()
clean_price = price_text.replace(",", "").replace(".", "")
price = int(clean_price)

print("Product:", soup.find(id="productTitle").get_text().strip())
print("Current Price:", price)

if price < 95000:
    print("DEAL ALERT! Buy it now!")
else:
    print("Wait for a price drop.")
