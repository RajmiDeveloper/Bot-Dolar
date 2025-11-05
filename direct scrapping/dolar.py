import requests
from bs4 import BeautifulSoup

def get_dolar(label):
    url = "https://dolarhoy.com/"
    response = requests.get(url)

    if response.status_code == 200:
        soup = BeautifulSoup(response.content, 'html.parser')
        dolar = soup.find_all('div', class_='tile is-child')
        
        for dolar in dolar:
            title = dolar.find('a', class_="titleText")

            if title.get("aria-label") == label:
                mep = dolar
                break
            
    mep = mep.find('div', class_='values')
    venta = mep.find('div', class_='venta').find('div', class_='val')
    venta = float(venta.text[1:].replace(",","."))
    compra = mep.find('div', class_='compra').find('div', class_='val')
    compra = float(compra.text[1:].replace(",","."))
    dolar = {"venta": venta, "compra": compra}
    return dolar

def difference(mep, oficial):
    ofmep = f"{(oficial['compra']*0.99 - mep['venta']*1.01):.2f}"
    mepof = f"{(mep['compra']*0.99 - oficial['venta']*1.01):.2f}"
    return {"ofmep": ofmep, "mepof": mepof}

if __name__ == "__main__":
    mep = get_dolar("Link a Dólar MEP")
    oficial = get_dolar("Link a Dólar Oficial")
    difference(mep, oficial)
