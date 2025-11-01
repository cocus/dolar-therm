from lxml import etree
from escpos import *
from datetime import datetime
import time
import urllib.request

headers = {
    'Host': "www.cronista.com",
    'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:144.0) Gecko/20100101 Firefox/144.0",
    'Accept': "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    'Accept-Language': "es-AR,es;q=0.8,en-US;q=0.5,en;q=0.3",
    'Referer': "https://www.google.com/",
    'Sec-GPC': "1",
    'Connection': "keep-alive",
    'Upgrade-Insecure-Requests': "1",
    'Sec-Fetch-Dest': "document",
    'Sec-Fetch-Mode': "navigate",
    'Sec-Fetch-Site': "cross-site",
    'Priority': "u=4"
}

url = "https://www.cronista.com/MercadosOnline/dolar.html"

xp = "/html/body/div/main/div[1]/div/div[3]/div[1]/div[1]/div[1]/section/table/tr[{currency}]/td[{sellbuy}]/a/div/div[2]/span"

p = printer.Serial("/dev/ttyUSB0")

while True:

    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req) as req:
        response = req.read()

    tree = etree.HTML(response)

    bna_buy = tree.xpath(xp.format(currency=1, sellbuy=2))[0].tail.replace('.', '')
    bna_sell = tree.xpath(xp.format(currency=1, sellbuy=3))[0].tail.replace('.', '')

    blue_buy = tree.xpath(xp.format(currency=2, sellbuy=2))[0].tail.replace('.', '')
    blue_sell = tree.xpath(xp.format(currency=2, sellbuy=3))[0].tail.replace('.', '')
    blue_update = tree.xpath('/html/body/div/main/div[1]/div/div[3]/div[1]/div[1]/div[1]/section/table/tr[2]/td[6]/a[2]')[0].text.strip()

    mep_buy = tree.xpath(xp.format(currency=3, sellbuy=2))[0].tail.replace('.', '')
    mep_sell = tree.xpath(xp.format(currency=3, sellbuy=3))[0].tail.replace('.', '')


    now = datetime.now()
    formatted = "Cronista " + now.strftime('%d/%m/%y %H:%M') # + f" - ({blue_update})"
    formatted = formatted.center(24, ' ')
    subtitle = f"Actualizado {blue_update}"
    subtitle = subtitle.center(24, ' ')

    print(formatted)
    print(subtitle)
    print(f"BLUE Compra {blue_buy}, Venta {blue_sell}")
    print(f"BNA Compra {bna_buy}, Venta {bna_sell}")
    print(f"MEP Compra {mep_buy}, Venta {mep_sell}")

    p.textln("------------------------")
    p.textln(formatted)
    p.textln(subtitle)
    p.text("      Compra  - Venta\n")
    p.text(f"BNA   {bna_buy} - {bna_sell}\n")
    p.text(f"BLUE  {blue_buy} - {blue_sell}\n")
    p.text(f"MEP   {mep_buy} - {mep_sell}\n")
    p.textln("------------------------\n\n")

    time.sleep(60*10)
