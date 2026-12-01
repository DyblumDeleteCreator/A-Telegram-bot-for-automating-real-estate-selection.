import requests
from bs4 import BeautifulSoup
objects = []
cost = []
rooms = []
area = []
links = []
for page in range(2):
    url=f'https://gelendzhik.kayan.ru/kupit-3-komnatnuyu-kvartiru?s1&t=1&c=1&r1=All&r9%5B117%5D=117&p1=&p1_1=&hi3=All&e2=All&a12=&a12_1=&bn18=All&by20=&by20_1=&bt17=All&ls15=&ls15_1=&ks14=&ks14_1=&l22=All&f10=&f10_1=&ft11=&ft11_1=&ch21=&ch21_1=&m7=All&h4=All&d5=All&p8=All&rs13=&la16=&b19=All&e23=All&c24=All&ro25=&a26=All&h27=All&p28=All&r29=All&f30=All&bu31=All&ws32=All&h33=All&pt34=All&wv35=All&b36=All&p37=All&t38=All&r39=All&i40=All&w41=All&v42=All&e43=All&c45=All&ht46=All&w47=All&g48=All&r49=All&s50=All&p51=All&f52=All&r53=All&lc54=All&lls55=All&rs56=All&c57=All&cs58=All&f59=All&p60=All&eu61=All&rc62=All&v63=All&e64=All&pt65=All&p66=All&o67=All&wm66=All&hv=All&nv=All&rt1=737&or=&adr=&sort_by=changed&sort_order=DESC&page={page}'
    response=requests.get(url)
    soup=BeautifulSoup(response.text,'html.parser')
    id_objects=soup.find_all('div', class_='item-list-type__number')

    for object in id_objects:
        objects.append(object.text[14:])
        links.append(f'https://gelendzhik.kayan.ru/kupit-3-komnatnuyu-kvartiru/{object.text[14:]}')


for i in range(len(objects)):
    url=f'https://gelendzhik.kayan.ru/kupit-3-komnatnuyu-kvartiru/{objects[i]}'
    response=requests.get(url)
    soup=BeautifulSoup(response.text,'html.parser')
    cost_ap=soup.find_all('div', class_='detail-table__price')
    area_ap=soup.find_all('h1', class_='detail__title')
    rooms_ap=soup.find_all('h1', class_='detail__title')

    for price in cost_ap:
        digits = ''.join(char for char in price.text if char.isdigit())
        cost.append(digits)

    for ar in area_ap:
        area.append(ar.text[26:])

    for room in rooms_ap:
        rooms.append(room.text[8])


cost = [int(price) for price in cost]
area = [float(a.strip().replace(' кв.м', '').replace(',', '.')) for a in area]
rooms = [int(room) for room in rooms]
        
res = {}
for i in range(len(objects)):
    res[links[i]] = (cost[i], area[i], rooms[i])



objects1 = []
cost1 = []
rooms1 = []
area1 = []
links1 = []
for page in range(3):
    url=f'https://gelendzhik.kayan.ru/kupit-1-komnatnuyu-kvartiru?s1&t=1&c=1&r1=All&r9%5B115%5D=115&p1=&p1_1=&hi3=All&e2=All&a12=&a12_1=&bn18=All&by20=&by20_1=&bt17=All&ls15=&ls15_1=&ks14=&ks14_1=&l22=All&f10=&f10_1=&ft11=&ft11_1=&ch21=&ch21_1=&m7=All&h4=All&d5=All&p8=All&rs13=&la16=&b19=All&e23=All&c24=All&ro25=&a26=All&h27=All&p28=All&r29=All&f30=All&bu31=All&ws32=All&h33=All&pt34=All&wv35=All&b36=All&p37=All&t38=All&r39=All&i40=All&w41=All&v42=All&e43=All&c45=All&ht46=All&w47=All&g48=All&r49=All&s50=All&p51=All&f52=All&r53=All&lc54=All&lls55=All&rs56=All&c57=All&cs58=All&f59=All&p60=All&eu61=All&rc62=All&v63=All&e64=All&pt65=All&p66=All&o67=All&wm66=All&hv=All&nv=All&rt1=737&or=&adr=&sort_by=changed&sort_order=DESC&page={page}'
    response=requests.get(url)
    soup=BeautifulSoup(response.text,'html.parser')
    id_objects1=soup.find_all('div', class_='item-list-type__number')

    for object in id_objects1:
        objects1.append(object.text[14:])
        links1.append(f'https://gelendzhik.kayan.ru/kupit-1-komnatnuyu-kvartiru/{object.text[14:]}')


for i in range(len(objects1)):
    url=f'https://gelendzhik.kayan.ru/kupit-1-komnatnuyu-kvartiru/{objects1[i]}'
    response=requests.get(url)
    soup=BeautifulSoup(response.text,'html.parser')
    cost_ap1=soup.find_all('div', class_='detail-table__price')
    area_ap1=soup.find_all('h1', class_='detail__title')
    rooms_ap1=soup.find_all('h1', class_='detail__title')

    for price in cost_ap1:
        digits = ''.join(char for char in price.text if char.isdigit())
        cost1.append(digits)

    for ar in area_ap1:
        area1.append(ar.text[26:])

    for room in rooms_ap1:
        rooms1.append(room.text[8])


cost1 = [int(price) for price in cost1]
area1 = [float(a.strip().replace(' кв.м', '').replace(',', '.')) for a in area1]
rooms1 = [int(room) for room in rooms1]
        
res1 = {}
for i in range(len(objects1)):
    res1[links1[i]] = (cost1[i], area1[i], rooms1[i])



objects2 = []
cost2 = []
rooms2 = []
area2 = []
links2 = []
for page in range(3):
    url=f'https://gelendzhik.kayan.ru/kupit-2-komnatnuyu-kvartiru?s1&t=1&c=1&r1=All&r9%5B116%5D=116&p1=&p1_1=&hi3=All&e2=All&a12=&a12_1=&bn18=All&by20=&by20_1=&bt17=All&ls15=&ls15_1=&ks14=&ks14_1=&l22=All&f10=&f10_1=&ft11=&ft11_1=&ch21=&ch21_1=&m7=All&h4=All&d5=All&p8=All&rs13=&la16=&b19=All&e23=All&c24=All&ro25=&a26=All&h27=All&p28=All&r29=All&f30=All&bu31=All&ws32=All&h33=All&pt34=All&wv35=All&b36=All&p37=All&t38=All&r39=All&i40=All&w41=All&v42=All&e43=All&c45=All&ht46=All&w47=All&g48=All&r49=All&s50=All&p51=All&f52=All&r53=All&lc54=All&lls55=All&rs56=All&c57=All&cs58=All&f59=All&p60=All&eu61=All&rc62=All&v63=All&e64=All&pt65=All&p66=All&o67=All&wm66=All&hv=All&nv=All&rt1=737&or=&adr=&sort_by=changed&sort_order=DESC&page={page}'
    response=requests.get(url)
    soup=BeautifulSoup(response.text,'html.parser')
    id_objects2=soup.find_all('div', class_='item-list-type__number')

    for object in id_objects2:
        objects2.append(object.text[14:])
        links2.append(f'https://gelendzhik.kayan.ru/kupit-2-komnatnuyu-kvartiru/{object.text[14:]}')


for i in range(len(objects2)):
    url=f'https://gelendzhik.kayan.ru/kupit-2-komnatnuyu-kvartiru/{objects2[i]}'
    response=requests.get(url)
    soup=BeautifulSoup(response.text,'html.parser')
    cost_ap2=soup.find_all('div', class_='detail-table__price')
    area_ap2=soup.find_all('h1', class_='detail__title')
    rooms_ap2=soup.find_all('h1', class_='detail__title')

    for price in cost_ap2:
        digits = ''.join(char for char in price.text if char.isdigit())
        cost2.append(digits)

    for ar in area_ap2:
        area2.append(ar.text[26:])

    for room in rooms_ap2:
        rooms2.append(room.text[8])


cost2 = [int(price) for price in cost2]
area2 = [float(a.strip().replace(' кв.м', '').replace(',', '.')) for a in area2]
rooms2 = [int(room) for room in rooms2]
        
res2 = {}
for i in range(len(objects2)):
    res2[links2[i]] = (cost2[i], area2[i], rooms2[i])



objects3 = []
cost3 = []
rooms3 = []
area3 = []
links3 = []
for page in range(1):
    url=f'https://gelendzhik.kayan.ru/kupit-4-komnatnuyu-kvartiru'
    response=requests.get(url)
    soup=BeautifulSoup(response.text,'html.parser')
    id_objects3=soup.find_all('div', class_='item-list-type__number')

    for object in id_objects3:
        objects3.append(object.text[14:])
        links3.append(f'https://gelendzhik.kayan.ru/kupit-4-komnatnuyu-kvartiru/{object.text[14:]}')


for i in range(len(objects3)):
    url=f'https://gelendzhik.kayan.ru/kupit-4-komnatnuyu-kvartiru/{objects3[i]}'
    response=requests.get(url)
    soup=BeautifulSoup(response.text,'html.parser')
    cost_ap3=soup.find_all('div', class_='detail-table__price')
    area_ap3=soup.find_all('h1', class_='detail__title')
    rooms_ap3=soup.find_all('h1', class_='detail__title')

    for price in cost_ap3:
        digits = ''.join(char for char in price.text if char.isdigit())
        cost3.append(digits)

    for ar in area_ap3:
        area3.append(ar.text[26:])

    for room in rooms_ap3:
        rooms3.append(room.text[8])


cost3 = [int(price) for price in cost3]
area3 = [float(a.strip().replace(' кв.м', '').replace(',', '.')) for a in area3]
rooms3 = [int(room) for room in rooms3]
        
res3 = {}
for i in range(len(objects3)):
    res3[links3[i]] = (cost3[i], area3[i], rooms3[i])


objects_land = []
costs_land = []
area_land = []
links_land = []
for page in range(3):
    url=f'https://gelendzhik.kayan.ru/kupit-zemelnyy-uchastok?s1&t=1&c=743&r1=All&p1=&p1_1=&hi3=All&e2=All&a12=&a12_1=&bn18=All&by20=&by20_1=&bt17=All&ls15=&ls15_1=&ks14=&ks14_1=&l22=All&f10=&f10_1=&ft11=&ft11_1=&ch21=&ch21_1=&m7=All&h4=All&d5=All&p8=All&rs13=&la16=&b19=All&e23=All&c24=All&ro25=&a26=All&h27=All&p28=All&r29=All&f30=All&bu31=All&ws32=All&h33=All&pt34=All&wv35=All&b36=All&p37=All&t38=All&r39=All&i40=All&w41=All&v42=All&e43=All&c45=All&ht46=All&w47=All&g48=All&r49=All&s50=All&p51=All&f52=All&r53=All&lc54=All&lls55=All&rs56=All&c57=All&cs58=All&f59=All&p60=All&eu61=All&rc62=All&v63=All&e64=All&pt65=All&p66=All&o67=All&wm66=All&hv=All&nv=All&rt1=737&or=&adr=&sort_by=changed&sort_order=DESC&page={page}'
    response=requests.get(url)
    soup=BeautifulSoup(response.text,'html.parser')
    id_objects_lands=soup.find_all('div', class_='item-list-type__number')

    for object in id_objects_lands:
        objects_land.append(object.text[14:])
        links_land.append(f'https://gelendzhik.kayan.ru/kupit-zemelnyy-uchastok/{object.text[14:]}')

for i in range(len(objects_land)):
    url=f'https://gelendzhik.kayan.ru/kupit-zemelnyy-uchastok/{objects_land[i]}'
    response=requests.get(url)
    soup=BeautifulSoup(response.text,'html.parser')
    cost_lan=soup.find_all('div', class_='detail-table__price')
    area_lan=soup.find_all('h1', class_='detail__title')
    
    for price in cost_lan:
        digits = ''.join(char for char in price.text if char.isdigit())
        costs_land.append(digits)
    
    for ar in area_lan:
        area_land.append(ar.text[28:])

costs_land = [int(price) for price in costs_land]
area_land = [float(a.strip().replace(' сот.', '').replace(',', '.')) for a in area_land]

res_land = {}
for i in range(len(objects_land)):
    res_land[links_land[i]] = (costs_land[i], area_land[i])

rooms_house = []
objects_house = []
links_house = []
cost_house = []
area_house = []
square_house = []
floors_house = []
for page in range(1):
    url = 'https://gelendzhik.kayan.ru/kupit-dom-1-etazh'
    response=requests.get(url)
    soup=BeautifulSoup(response.text,'html.parser')
    id_objects_house =soup.find_all('div', class_='item-list-type__number')

    for object in id_objects_house:
        objects_house.append(object.text[14:])
        links_house.append(f'https://gelendzhik.kayan.ru/kupit-dom/{object.text[14:]}')

for i in range(len(objects_house)):
    url = f'https://gelendzhik.kayan.ru/kupit-dom/{objects_house[i]}'
    response=requests.get(url)
    soup=BeautifulSoup(response.text,'html.parser')
    cost_hou=soup.find_all('div', class_='detail-table__price')
    rows=soup.find_all('div', class_='detail-table__low')

    for price in cost_hou:
        digits = ''.join(char for char in price.text if char.isdigit())
        cost_house.append(digits)

    for row in rows:
        name_block = row.find('div', class_='detail-table__col--name')
        val_block = row.find('div', class_='detail-table__col--val')

        if name_block and val_block:
            name = name_block.text.strip()
            value = val_block.text.strip()

            if 'Кол-во комнат' in name:
                rooms_house.append(value)
            elif 'Общая площадь' in name:
                area_house.append(value)
            elif 'Площадь участка' in name:
                square_house.append(value)
            elif 'Этажность' in name:
                floors_house.append(value)

rooms_house = [int(room) for room in rooms_house]
cost_house = [int(cost) for cost in cost_house]
area_house = [float(a) for a in area_house]
square_house = [float(s) for s in square_house]
floors_house = [int(floor) for floor in floors_house]

res_house = {}
for i in range(len(objects_house)):
    res_house[links_house[i]] = (cost_house[i], rooms_house[i], floors_house[i], area_house[i], square_house[i])


rooms_house1 = []
objects_house1 = []
links_house1 = []
cost_house1 = []
area_house1 = []
square_house1 = []
floors_house1 = []
for page in range(2):
    url = f'https://gelendzhik.kayan.ru/kupit-dom-2-etazh?s1&t=1&c=2&r1=All&p1=&p1_1=&hi3=All&e2=All&a12=&a12_1=&bn18=All&by20=&by20_1=&bt17=All&ls15=&ls15_1=&ks14=&ks14_1=&l22=All&f10=&f10_1=&ft11=2&ft11_1=2&ch21=&ch21_1=&m7=All&h4=All&d5=All&p8=All&rs13=&la16=&b19=All&e23=All&c24=All&ro25=&a26=All&h27=All&p28=All&r29=All&f30=All&bu31=All&ws32=All&h33=All&pt34=All&wv35=All&b36=All&p37=All&t38=All&r39=All&i40=All&w41=All&v42=All&e43=All&c45=All&ht46=All&w47=All&g48=All&r49=All&s50=All&p51=All&f52=All&r53=All&lc54=All&lls55=All&rs56=All&c57=All&cs58=All&f59=All&p60=All&eu61=All&rc62=All&v63=All&e64=All&pt65=All&p66=All&o67=All&wm66=All&hv=All&nv=All&rt1=737&or=&adr=&sort_by=changed&sort_order=DESC&page={page}'
    response=requests.get(url)
    soup=BeautifulSoup(response.text,'html.parser')
    id_objects_house1 =soup.find_all('div', class_='item-list-type__number')

    for object in id_objects_house1:
        objects_house1.append(object.text[14:])
        links_house1.append(f'https://gelendzhik.kayan.ru/kupit-dom/{object.text[14:]}')

res_house1 = {}

for obj in objects_house1:
    url = f'https://gelendzhik.kayan.ru/kupit-dom/{obj}'
    response = requests.get(url)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, 'html.parser')

    price_tag = soup.find('div', class_='detail-table__price')
    price = int(''.join(c for c in price_tag.text if c.isdigit())) if price_tag else None

    rooms = floors = area = land = None
    for row in soup.find_all('div', class_='detail-table__low'):
        name_block = row.find('div', class_='detail-table__col--name')
        val_block = row.find('div', class_='detail-table__col--val')
        if not (name_block and val_block):
            continue
        name = name_block.text.strip()
        value = val_block.text.strip()

        if 'Кол-во комнат' in name:
            rooms = int(''.join(c for c in value if c.isdigit()) or 0)
        elif 'Этажность' in name:
            floors = int(''.join(c for c in value if c.isdigit()) or 0)
        elif 'Общая площадь' in name:
            area = float(value.replace(',', '.').replace('м²', '').strip())
        elif 'Площадь участка' in name:
            land = float(value.replace(',', '.').replace('сот', '').strip())

    res_house1[f'https://gelendzhik.kayan.ru/kupit-dom/{obj}'] = (price, rooms, floors, area, land)


from DB.database import bulk_add_apartments, bulk_add_houses, bulk_add_lands
import asyncio

all_apartments = {**res, **res1, **res2, **res3}

async def upload_to_db():
    print("Начинаю заливку в базу...")
    
    if all_apartments:
        await bulk_add_apartments(all_apartments)
        print(f"Залито квартир: {len(all_apartments)}")

    if res_land:
        await bulk_add_lands(res_land) 
        print(f"Залито участков: {len(res_land)}")

    all_houses = {**res_house, **res_house1}
    if all_houses:
        await bulk_add_houses(all_houses)
        print(f"Залито домов: {len(all_houses)}")

if __name__ == "__main__":
    asyncio.run(upload_to_db())