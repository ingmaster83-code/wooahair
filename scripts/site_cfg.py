# -*- coding: utf-8 -*-
"""우아미용실 사이트 설정 (공통 템플릿 _tpl_localdata 사용)"""
import re
SLUG = 'wooahair'
BRAND = '우아미용실'
SRC_KEY = 'beauty_salons'
NOUN = '미용실'
NOUN_LIST = '미용실·네일샵·피부관리실'
DETAIL = False
LD_TYPE = 'HealthAndBeautyBusiness'
TYPES = ['헤어', '피부관리', '네일', '메이크업', '속눈썹·왁싱', '종합미용']
H1 = '우리 동네 미용실 찾기'
HERO = '전국 미용실·네일샵·피부관리실을 동네별로 확인하세요'
SEARCH_PH = '동네 검색 (예: 역삼동, 해운대구 우동)'
TITLE_HOME = '전국 미용실·네일샵·피부관리실 찾기 %s곳 - 동네별 주소·전화번호 | 우아미용실'
DESC_HOME = '전국 미용실·네일샵·피부관리실 %s곳의 이름·주소·전화번호를 시군구·동별로 정리했습니다. 우리 동네 미용실을 찾아보세요.'
NOTE = '이 정보는 행정안전부 인허가 데이터(공공데이터포털 LOCALDATA)에서 영업/정상으로 등록된 미용업 업소입니다. 폐업·이전 반영에는 시차가 있고 가격·영업시간·예약 정보는 제공되지 않으니 방문 전에 전화로 확인하세요.'
SOURCE_FAQ = '행정안전부가 공공데이터포털(LOCALDATA)에 공개한 미용업 인허가 데이터에서 영업/정상 상태인 업소를 정리했습니다.'
NO_PRICE_FAQ = '제공되지 않습니다. 인허가 데이터에는 이름·주소·전화번호·인허가일 등만 있어 가격과 영업시간은 업소에 직접 확인하세요.'
GUIDE_TITLE = '미용실 고르는 방법과 이용 안내'
GUIDE_DESC = '동네 미용실·네일샵·피부관리실을 찾고 고를 때 확인할 점을 정리했습니다.'
GUIDE_HTML = '<h2 class="group-title">1. 찾는 방법</h2><ol class="lead"><li><a href="/region/">지역별</a>에서 시도·시군구·동을 차례로 고릅니다.</li><li>네일·피부·속눈썹처럼 원하는 <a href="/type/">종류</a>로 좁힙니다.</li><li>전화로 가격·영업시간·예약 가능 여부를 확인합니다.</li></ol><h2 class="group-title">2. 고를 때 확인할 점</h2><ul class="lead"><li>미용업은 공중위생관리법에 따라 시장·군수·구청장에게 신고하고 영업하며, 미용사 면허를 가진 사람이 서비스해야 합니다.</li><li>가격표를 사전에 확인하고 시술 전에 추가 비용이 있는지 물어보세요.</li><li>피부미용업은 의료행위(주사·약물 시술 등)를 하는 곳이 아닙니다. 치료가 필요하면 의료기관을 이용하세요.</li><li>도구 소독과 위생 상태를 확인하세요.</li></ul>'
ABOUT = '우아미용실은 행정안전부가 공공데이터포털(LOCALDATA)에 공개한 <b>미용업 인허가 데이터</b> 중 영업/정상 상태인 업소를 정리합니다. 종류는 위생업태와 상호를 바탕으로 자동 분류한 것이라 실제와 다를 수 있고, 지역은 지번·도로명 주소에서 읽었습니다. 가격·영업시간·후기는 제공되지 않습니다. 매월 새로 받아 갱신합니다.'


def classify(r, name):
    v = (r.get("위생업태명") or "") + " " + (r.get("업태구분명") or "")
    if re.search(r"속눈썹|래쉬|라쉬|lash|왁싱|waxing|왁스", name, re.I):
        return "속눈썹·왁싱"
    if re.search(r"네일|nail", name, re.I):
        return "네일"
    if "종합미용" in v:
        return "종합미용"
    if "일반미용" in v:
        return "헤어"
    if "피부" in v:
        return "피부관리"
    if "네일" in v:
        return "네일"
    if "화장" in v or "분장" in v or "메이크업" in v:
        return "메이크업"
    return "헤어"


def extras(r):
    return {}
