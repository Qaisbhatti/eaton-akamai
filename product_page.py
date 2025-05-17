import json
import requests
from bs4 import BeautifulSoup


cookies = {
    'dtCookie': 'v_4_srv_6_sn_1DF6B45DE5BD542102F1FCFC2BF16D93_perc_100000_ol_0_mul_1_app-3A216ee7f3681294bc_1',
    'TS01927ad8': '01861a5e09b69606a279b1fb1a838ca6183a06b332930f30c730f5d022b637b57b5bb71176d9cafa18af11f65e861302ac528192fec6549aed6c4fd48b65ce94dad7765172',
    'ak_bmsc': '5322D190E795D417CB067660C11FA4AC~000000000000000000000000000000~YAAQ1XU2Fw+H1l2aAQAA29xefB1LB8T6uTQ5XDuJpCIEUnpzUBwcZKd2SPKfzpCVYzc/XVc7ogBzO8tfgvqcxKyBXdb0GtXPdGBc0QnrY6P3dd4VwXs77SpEVaDJ3ngL6nyxay0hUm1tKl58vy8p0WNButghiHIk5xadnqZaRe4WlzZJb172Y5wDqdRX9h3O2zU2GNFJFy3w8KB71sY/mlpOca00XJkdqy/YD6yOtHNq8ohR1amRDjAQmV4lmOi6HHzmkjh9pkyIjGORbqHaUWIEvKHOhMd4y6z2h4Z8N6243tifi5j8WA0S1VCITSk2/+1fX04jnWElx7gqoPZhE3HyM6HcLCy8MxEXi4IcvibDqP0nWy+e9OnQtX1FuEXLccLcg//RHgyvJhY=',
    'rxVisitor': '17630231805958CHJ12MFKVP3D4EQIO2T980NHEKM3KL0',
    'OptanonAlertBoxClosed': '2025-11-13T08:39:51.397Z',
    'eatoncookies': 'true',
    'at_check': 'true',
    '_fbp': 'fb.1.1763023192089.319357549129978038',
    '_etnAds_au': '1.1.2043334759.1763023193',
    '_ga': 'GA1.1.1741606113.1763023193',
    '_gcl_au': '1.1.602637012.1763023193',
    'etn_redirect_cookie': '%2Fza%2Fen-gb',
    'LANGUAGE': 'en',
    '_clck': '15d4f88%5E2%5Eg0z%5E0%5E2143',
    'ELOQUA': 'GUID=6BC54E701A7049DDB506A03C2E9243C5',
    'dtSa': '-',
    'TS01d182d0': '01861a5e09c16d824dbc39c2c6303c122f6ff644a83b2137eda903f8ac6eda8850918f3a62b82672ce0229b043afa37b4d9789a55c',
    'OptanonConsent': 'isGpcEnabled=0&datestamp=Thu+Nov+13+2025+15%3A28%3A40+GMT%2B0500+(Pakistan+Standard+Time)&version=202504.1.0&browserGpcFlag=0&isIABGlobal=false&hosts=&consentId=ed5544cf-fc64-4a6b-b6c1-1ccc2fa3d01a&interactionCount=1&isAnonUser=1&landingPath=NotLandingPage&groups=C0001%3A1%2CC0002%3A1%2CC0003%3A1%2CC0004%3A1&intType=1&geolocation=PK%3BPB&AwaitingReconsent=false',
    '_uetsid': '5293a330c06c11f09c22c3e21c943ff5',
    '_uetvid': '5293e020c06c11f0a3498d86441ffba4',
    '_ga_LPBXGQ4T95': 'GS2.1.s1763029166$o2$g1$t1763029721$j15$l0$h0',
    'rxvt': '1763031522230|1763028475102',
    '_clsk': '1puvybu%5E1763029722761%5E7%5E1%5Ej.clarity.ms%2Fcollect',
    'dtPC': '6$229718863_289h-vCRDBAAWJNKOAECCUBQBJIHQGKAKGQCRK-0e0',
    'mbox': 'PC#05666e2ac9044dec9f9155e00a3f2590.37_0#1826274520|session#3237ec6baf2743c18a6b1ae435174232#1763031583',
    'bm_sv': '06C4968ACB91FFD1B88F7DE13A5E9B4D~YAAQ1XU2F0Ov3l2aAQAAu/PCfB3GczwhiuNpZy7h0NVvDUsCXx2rXxYBRPaDNUW/eFn7ViIqRM55doQteI+YLLeqldMk12AcV8OXSb7Bbv8KfwriKg565JTvoXbpLMnnZFwz5C1hX9B0C58Ph1F2p6TRJwrMDbMCQOt4UvnRoEypmf4li4DrTZ8buTp9t8T7jAGJX9ny662HmMUqJLDsvNY/2QTN/eT2kIvOIcjSm/aNbHWgchiy9czJ+uIQyEkYvg==~1',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9',
    'priority': 'u=0, i',
    'sec-ch-ua': '"Google Chrome";v="141", "Not?A_Brand";v="8", "Chromium";v="141"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'none',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36',
    # 'cookie': 'dtCookie=v_4_srv_6_sn_1DF6B45DE5BD542102F1FCFC2BF16D93_perc_100000_ol_0_mul_1_app-3A216ee7f3681294bc_1; TS01927ad8=01861a5e09b69606a279b1fb1a838ca6183a06b332930f30c730f5d022b637b57b5bb71176d9cafa18af11f65e861302ac528192fec6549aed6c4fd48b65ce94dad7765172; ak_bmsc=5322D190E795D417CB067660C11FA4AC~000000000000000000000000000000~YAAQ1XU2Fw+H1l2aAQAA29xefB1LB8T6uTQ5XDuJpCIEUnpzUBwcZKd2SPKfzpCVYzc/XVc7ogBzO8tfgvqcxKyBXdb0GtXPdGBc0QnrY6P3dd4VwXs77SpEVaDJ3ngL6nyxay0hUm1tKl58vy8p0WNButghiHIk5xadnqZaRe4WlzZJb172Y5wDqdRX9h3O2zU2GNFJFy3w8KB71sY/mlpOca00XJkdqy/YD6yOtHNq8ohR1amRDjAQmV4lmOi6HHzmkjh9pkyIjGORbqHaUWIEvKHOhMd4y6z2h4Z8N6243tifi5j8WA0S1VCITSk2/+1fX04jnWElx7gqoPZhE3HyM6HcLCy8MxEXi4IcvibDqP0nWy+e9OnQtX1FuEXLccLcg//RHgyvJhY=; rxVisitor=17630231805958CHJ12MFKVP3D4EQIO2T980NHEKM3KL0; OptanonAlertBoxClosed=2025-11-13T08:39:51.397Z; eatoncookies=true; at_check=true; _fbp=fb.1.1763023192089.319357549129978038; _etnAds_au=1.1.2043334759.1763023193; _ga=GA1.1.1741606113.1763023193; _gcl_au=1.1.602637012.1763023193; etn_redirect_cookie=%2Fza%2Fen-gb; LANGUAGE=en; _clck=15d4f88%5E2%5Eg0z%5E0%5E2143; ELOQUA=GUID=6BC54E701A7049DDB506A03C2E9243C5; dtSa=-; TS01d182d0=01861a5e09c16d824dbc39c2c6303c122f6ff644a83b2137eda903f8ac6eda8850918f3a62b82672ce0229b043afa37b4d9789a55c; OptanonConsent=isGpcEnabled=0&datestamp=Thu+Nov+13+2025+15%3A28%3A40+GMT%2B0500+(Pakistan+Standard+Time)&version=202504.1.0&browserGpcFlag=0&isIABGlobal=false&hosts=&consentId=ed5544cf-fc64-4a6b-b6c1-1ccc2fa3d01a&interactionCount=1&isAnonUser=1&landingPath=NotLandingPage&groups=C0001%3A1%2CC0002%3A1%2CC0003%3A1%2CC0004%3A1&intType=1&geolocation=PK%3BPB&AwaitingReconsent=false; _uetsid=5293a330c06c11f09c22c3e21c943ff5; _uetvid=5293e020c06c11f0a3498d86441ffba4; _ga_LPBXGQ4T95=GS2.1.s1763029166$o2$g1$t1763029721$j15$l0$h0; rxvt=1763031522230|1763028475102; _clsk=1puvybu%5E1763029722761%5E7%5E1%5Ej.clarity.ms%2Fcollect; dtPC=6$229718863_289h-vCRDBAAWJNKOAECCUBQBJIHQGKAKGQCRK-0e0; mbox=PC#05666e2ac9044dec9f9155e00a3f2590.37_0#1826274520|session#3237ec6baf2743c18a6b1ae435174232#1763031583; bm_sv=06C4968ACB91FFD1B88F7DE13A5E9B4D~YAAQ1XU2F0Ov3l2aAQAAu/PCfB3GczwhiuNpZy7h0NVvDUsCXx2rXxYBRPaDNUW/eFn7ViIqRM55doQteI+YLLeqldMk12AcV8OXSb7Bbv8KfwriKg565JTvoXbpLMnnZFwz5C1hX9B0C58Ph1F2p6TRJwrMDbMCQOt4UvnRoEypmf4li4DrTZ8buTp9t8T7jAGJX9ny662HmMUqJLDsvNY/2QTN/eT2kIvOIcjSm/aNbHWgchiy9czJ+uIQyEkYvg==~1',
}

response = requests.get('https://www.eaton.com/za/en-gb/skuPage.9SX1000IM.html', cookies=cookies, headers=headers)

print(response)

soup = BeautifulSoup(response.text, 'html.parser')

