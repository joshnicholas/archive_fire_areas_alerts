# %%
import pandas as pd 

import requests
#from bs4 import BeautifulSoup as bs å

import datetime 
import pytz
import json 
import os 
import pathlib

# %%


##
def dumper(path, name, frame):
    with open(f'{path}/{name}.csv', 'w') as f:
        frame.to_csv(f, index=False, header=True)

##
def rand_delay(num):
  import random 
  import time 
  rando = random.random() * num
  print(rando)
  time.sleep(rando)

##
def check_if_there(pathos, to_check):
    if pathos[-1] != '/':
        pathos += '/'

    folds = os.listdir(pathos)

    if to_check not in folds:
        os.mkdir(f"{pathos}{to_check}")

##
def save_feed(state, fetch_fn, date_stamp):
    try:
        r = fetch_fn()
        r.raise_for_status()
        with open(f'data/raw/{state}/{date_stamp}.geojson', "w", encoding="utf-8") as f:
            json.dump(r.json(), f, indent=2)

    except Exception as e:
        print(f"::error::{state} scrape failed: {e}")


# %%

today = datetime.datetime.now()
scrape_date_stemmo = today.astimezone(pytz.timezone("Australia/Brisbane")).strftime('%Y-%m-%d-%H')


# %%

pathos = pathlib.Path(__file__).parent
os.chdir(pathos)

#%%

cookies = {
    '_gcl_au': '1.1.911662475.1795996896',
    '_fbp': 'fb.3.1795996896340.742893854676120089',
    '_fbc': 'fb.3.1796682772744.IwY2xjawWEE2NleHRuA2FlbQIxMABwZG9mAWJyaWQRMVFnVHhLQnFzd3c5ZnNERDJzcnRjBmFwcF9pZBAyMjIwMzkxNzg4MjAwODkyAAEffNFU1concv3Em3w8hb-iisWvV_3T02b-lm_MpvggaxRPVfA10oQLsO_tZFg_aem_HVxfQbYN0IwIMZ8PxLtQIA',
    'FireDangerRatingToday': 'false',
    'FireDangerRatingTomorrow': 'false',
    'FireDangerRatingnext2days': 'false',
    'FireDangerRatingnext3days': 'false',
    'FireDangerRatingnext4days': 'false',
    'HeatHealthAlertsToday': 'false',
    'HeatHealthAlertsTomorrow': 'false',
    'HeatHealthAlertsnext2days': 'false',
    'HeatHealthAlertsnext3days': 'false',
    'HeatHealthAlertsnext4days': 'false',
    'ThunderstormAsthmaForecastToday': 'false',
    'ThunderstormAsthmaForecastTomorrow': 'false',
    'ThunderstormAsthmaForecastnext2days': 'false',
    'RainRadar': 'false',
    'WindDirectionandSpeed': 'false',
    'ThunderstormTracker': 'false',
    'ImpactAreas': 'true',
    'WatchZones': 'false',
    'empublic-toc-version': '2026-03-15%2015%3A31%3A42',
    '_gid': 'GA1.4.1535302175.1797916214',
    '_dc_gtm_UA-45901658-5': '1',
    '_dc_gtm_UA-27238557-19': '1',
    '_dc_gtm_UA-2063136-9': '1',
    'Fire': 'true',
    'Flood': 'true',
    'Weather': 'true',
    'Health': 'true',
    'AnimalPlant': 'true',
    'SpillLeak': 'true',
    'Transport': 'true',
    'EarthquakeTsunami': 'true',
    'Other': 'true',
    '_ga_L1YX0KQQ60': 'GS2.4.s1797916215$o7$g0$t1797916215$j60$l0$h0',
    '_ga': 'GA1.4.311330705.1795996897',
    'empublic-sidebar-state': 'list',
    'empublic-bbox': '143.3056640625%2C-39.56335316582929%2C147.62329101562497%2C-33.55055114384405',
    '_ga_R3X2YKD7WZ': 'GS2.1.s1797916214$o8$g0$t1797916264$j10$l0$h0',
}

headers = {
    'accept': 'application/json, text/javascript, */*; q=0.01',
    'accept-language': 'en-GB,en-US;q=0.9,en;q=0.8',
    'priority': 'u=1, i',
    'referer': 'https://www.emergency.vic.gov.au/respond',
    'sec-ch-ua': '"Google Chrome";v="159", "Not/A)Brand";v="8", "Chromium";v="159"',
    'sec-ch-ua-mobile': '?1',
    'sec-ch-ua-platform': '"iOS"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1',
    'x-requested-with': 'XMLHttpRequest',
    # 'cookie': '_gcl_au=1.1.911662475.1795996896; _fbp=fb.3.1795996896340.742893854676120089; _fbc=fb.3.1796682772744.IwY2xjawWEE2NleHRuA2FlbQIxMABwZG9mAWJyaWQRMVFnVHhLQnFzd3c5ZnNERDJzcnRjBmFwcF9pZBAyMjIwMzkxNzg4MjAwODkyAAEffNFU1concv3Em3w8hb-iisWvV_3T02b-lm_MpvggaxRPVfA10oQLsO_tZFg_aem_HVxfQbYN0IwIMZ8PxLtQIA; FireDangerRatingToday=false; FireDangerRatingTomorrow=false; FireDangerRatingnext2days=false; FireDangerRatingnext3days=false; FireDangerRatingnext4days=false; HeatHealthAlertsToday=false; HeatHealthAlertsTomorrow=false; HeatHealthAlertsnext2days=false; HeatHealthAlertsnext3days=false; HeatHealthAlertsnext4days=false; ThunderstormAsthmaForecastToday=false; ThunderstormAsthmaForecastTomorrow=false; ThunderstormAsthmaForecastnext2days=false; RainRadar=false; WindDirectionandSpeed=false; ThunderstormTracker=false; ImpactAreas=true; WatchZones=false; empublic-toc-version=2026-03-15%2015%3A31%3A42; _gid=GA1.4.1535302175.1797916214; _dc_gtm_UA-45901658-5=1; _dc_gtm_UA-27238557-19=1; _dc_gtm_UA-2063136-9=1; Fire=true; Flood=true; Weather=true; Health=true; AnimalPlant=true; SpillLeak=true; Transport=true; EarthquakeTsunami=true; Other=true; _ga_L1YX0KQQ60=GS2.4.s1797916215$o7$g0$t1797916215$j60$l0$h0; _ga=GA1.4.311330705.1795996897; empublic-sidebar-state=list; empublic-bbox=143.3056640625%2C-39.56335316582929%2C147.62329101562497%2C-33.55055114384405; _ga_R3X2YKD7WZ=GS2.1.s1797916214$o8$g0$t1797916264$j10$l0$h0',
}

params = {
    '_': '1797916265438',
}

save_feed('vic', lambda: requests.get(
    'https://www.emergency.vic.gov.au/public/events-geojson.json',
    params=params,
    cookies=cookies,
    headers=headers,
), scrape_date_stemmo)

# %%

save_feed('nsw', lambda: requests.get(
    'https://www.rfs.nsw.gov.au/feeds/majorIncidents.json'
), scrape_date_stemmo)

# %%

save_feed('qld', lambda: requests.get(
    'https://publiccontent-gis-psba-qld-gov-au.s3.amazonaws.com/content/Feeds/BushfireCurrentIncidents/bushfireAlert.json'
), scrape_date_stemmo)

# %%

save_feed('tas', lambda: requests.get(
    'https://services.thelist.tas.gov.au/arcgis/rest/services/Public/EmergencyManagementPublic/MapServer/81/query',
    params={'where': '1=1', 'outFields': '*', 'f': 'geojson'},
), scrape_date_stemmo)

# %%

save_feed('sa', lambda: requests.get(
    'https://cfsdata.geohub.sa.gov.au/server/rest/services/IMS_Read/SACFS_and_SAMFS_Incidents_and_Incident_Updates/FeatureServer/1/query',
    params={'where': '1=1', 'outFields': '*', 'f': 'geojson'},
), scrape_date_stemmo)

# %%

save_feed('wa', lambda: requests.get(
    'https://api.emergency.wa.gov.au/v1/incidents',
    headers={
        'accept': 'application/json, text/plain, */*',
        'accept-language': 'en-GB,en-US;q=0.9,en;q=0.8',
        'referer': 'https://www.emergency.wa.gov.au/',
    },
), scrape_date_stemmo)

# %%

# save_feed('nt', lambda: requests.get(
#     'https://www.pfes.nt.gov.au/incidentmap/json/incidents.json',
#     headers={
#         'accept': 'application/json, text/javascript, */*; q=0.01',
#         'accept-language': 'en-GB,en-US;q=0.9,en;q=0.8',
#         'referer': 'https://www.pfes.nt.gov.au/incidentmap',
#         'x-requested-with': 'XMLHttpRequest',
#     },
# ), scrape_date_stemmo)

# %%
