#!/usr/bin/env python3
"""Parse customer data and generate an HTML page."""

import json
import re

RAW_DATA = """鈴木 岳仁様
武田
堺 恭平様
菊池
鈴木(退職)
決済
小松 光志様
佐藤(退職）
武田
渡邊 伸光様
鈴木(退職）
武田
決済
佐藤 駿様
坂本 優貴様
菊池
鈴木(退職)
否決
浄水器切り替え
工藤 健流様
武田
塩川　涼也様
三浦様
決済
轟 明洋様
三浦
決済
斉藤 大介様
及川 龍也様
佐藤れ(退職）
武田
決済
遠藤 大輔様
菊池
武田
決済
暮松 利輝様
佐藤れ（退職）
武田
決済
西岡 直樹様
鈴木(退職）
武田
決済
渡辺 誠様
三好 研司様
狩野 樹様
久野 元聖様
佐藤れ(退職)
三浦
決済
田中 琢巳様
武田
決済
三塚 章様
佐藤れ(退職)
武田
決済
菅 康平様
太田 裕様
榊原 鐘太様
荒川 貴司様
相馬 慶樹様
武田
専務・CEO
大澤 良輔様
鈴木(退職）
武田
平山 秀文様
三浦
武田
決済
中川 凌輔様
三浦
決済
布川 大記様
CEO
CEO・専務
矢野 孝志様
三浦
専務
決済
中原 章充様
久野 正明様
鈴木(退職）
武田
安川 翔太様
鈴木（退職）
三浦
決済
阿部 瑛一様
武田
専務
決済
岩田 眞様
三浦
決済
橋本 芳範様
三浦
決済
島根 輝久様
武田
森戸 伸昌様
三浦
決済
新田 哲也様
鈴木（退職）
決済
和田 祐介様
三浦
決済
原田 誠様
水口 亮介様
武田
専務
決済
坂根 穰様
武田
CEO
決済
小林 知晃様
石倭 慎也様
鈴木(退職）
武田
決済
森田 覚様
武田
決済
尾崎 秋平様
菅本 琢也様
武田
決済
岩崎 諭様
宮城 慶徳様
佐藤れ(退職）
武田
決済
田川様
平井 啓介様
武田
決済
後藤 英貴様
三浦
長谷川CEO
決済
契約済み
藤田 祥平様
首藤 大輔様
佐藤れ(退職）
武田・専務
決済
伏見 直樹様
三浦
武田
決済
清水 貴博様
佐藤れ(退職）
専務
決済
大賀 泰人様
鈴木(退職)
武田
決済
原田 あづま様
村田 光匡様
大地 汰一様
長谷川徹
三浦
決済
金井 怜志様
三浦
三浦
決済
浄水器
青木 直弥様
菊池
武田
決済
三浦 史都様
菊池
武田
決済
追加→私募債、浄水器、オンライン商材
秋吉 凜太朗様
鈴木(退職）
武田
決済
米川 和磨様
佐藤（退職）
三浦
決済
羽石 宏太様
佐藤（退職）
三浦
決済
中川 貴博様
菊池
鈴木(退職)
決済
決済後お父様介入
猪狩 和也様
林 拓真様
菊池
武田
否決
浄水器切り替え
小森 千昌様
青木
武田・CEO
二階堂 裕樹様
三浦
石井専務
決済
荒居 佑輔様
上田
武田
0万円
決済
未提案
未加入
未加入
池田 和樹様
佐藤れ（退職）
武田
決済
田代 貴規様
北原 理様
上田
三浦
決済
契約済み
未加入
未加入
高瀬 一真様
鈴木（退職）
武田
決済だが×
大細田 伊吹様
上田
武田
西村 大輔様
佐藤（退職）
三浦
決済
中村 淑久様
宮田 脩平様
佐藤れ（退職）
武田
大谷 直樹様
鈴木(退職）
武田
伊藤 正法様
三浦
武田
石井 浩治様
上田
三浦
石井 宗様
菊池
鈴木(退職)
打ち切り
大武 史弥様
中井様
弓野 直樹様
上田
鈴木(退職者)
決済
未提案
未加入
未加入
荒井 遼太様
鈴木（退職者)
武田
決済
契約済み
高橋 聖昌様
上田
武田
決済だが×
藤野 和喜様
坂本
武田
打ち切り
小瀧 拓海様
片倉 伸様
三浦
武田
決済
関口 賢太様
三浦
鈴木
打ち切り
酒井 耕平様
佐藤(退職）
武田
打ち切り
内容証明入って打ち切り
伊田 航様
上田
武田
打ち切り
浄水器販売
阿部 進様
菊池
武田
梶山 知孝様
坂本
武田・専務
打ち切り
リライズとバッティング
川口 竜平様
坂本
武田
決済
藤田 佑一様
日ノ澤 祥悟様
坂本
武田
打ち切り
小松 龍生様
上田
武田
93万円
決済
池田 裕也様
坂本
武田
決済
青木 直冬様
坂本
三浦
決済
吉村 翔平様
三浦
決済
川崎 翔様
上田
三浦
決済
矢吹 時禎様
菊池
鈴木(退職)
決済
追加→オンライン商材
高橋 英史様
菊池
鈴木(退職)
決済
平野 克彦様
池田 慧様
上田
武田
決済
未提案
加入済み
未加入
香坂 明様
上田
武田
打ち切り
佐藤 富男様
上田
三浦
決済
未提案
未加入
未加入
宮本 敬志様
武田
決済
佐々木 拓洋様
上田
三浦
江口 雄登様
菊池
鈴木(退職)
否決
野中 俊之介様
上田
武田
決済
河田 優弥様
坂本
武田
決済
伊澤 康平様
上田
三浦
打ち切り
木村 直矢様
菊池
鈴木(退職)
決済
関川 貴大様
武田
決済
山中 貴大様
上田
武田
決済
契約済み
未加入
未加入
中込 慧様
鈴木（退職）
武田
決済
武井 涼様
鈴木
小林
決済
契約済み
大原 和剛様
毛利 真之様
三木 直樹様
菊池
鈴木(退職)
決済
契約済み
未加入
未加入
梅津 聖也様
三浦
清水 寛朗様
坂本
武田
決済
田羅間 大貴様
夏目 裕貴様
武田
決済
小林 誠様
帯刀 洋太様
坂本
三浦
決済
552万円
橋本 大地様
上田
三浦
決済
未提案
未加入
未加入
赤堀 智也様
菊池
鈴木・武田
決済
徳能 敏彰様
坂本
三浦
決済
450万円
小川 賢二様
坂本
三浦
否決
戸部 雄太様
植松 尚紀様
青木 宗寿様
坂本
三浦
決済
520万円
大浦 宏斗様
前川 浩之様
橋本 貴史様
十倉 直希様
鈴木（退職）
武田
契約済み
2024/12/24 500万預かり　更新
橋本 浩利様
菊池
鈴木(退職)
決済
青木 優太様
上田
武田
決済
未提案
未加入
未加入
杉山 旭様
坂本
三浦
決済
佐々木 拓斗様
上田
武田
決済だが×
佐藤 香介様
坂本
三浦
打ち切り
藤木 生聖様
坂本
三浦
進行中
568万円
柿本 武蔵様
金丸 真也様
坂本
三浦
決済
小川 克弥様
上田
武田
決済
未提案
未加入
未加入
滝川 昇平様
尾崎（退職）
鈴木（退職）
打ち切り
丸 純貴様
菊池
鈴木(退職)
打ち切り
土橋 勇貴様
菊池
鈴木(退職)
決済
山田 裕貴様
宮川 留徳様
尾崎（退職）
佐藤れ・武田
決済
松田 慎也様
上田
上田
打ち切り
冨木 徹様
尾崎
武田
決済
小原 一樹様
坂本
三浦
決済
鈴木 瑛信様
鷲見 侑一郎様
犬塚
武田
決済
古屋 慎吾様
菊池
鈴木(退職)
決済
神谷 直樹様
土田 真之介様
上田
三浦
200万円
決済
未提案
未加入
未加入
鈴木 將樹様
坂本
三浦
川村 有輝様
菊池
三浦
決済
追加→浄水器、私募債、オンライン商材
堀越 涼太様
菊池
杉浦 雄太様
岸本 楓莉様
犬塚
三浦
否決
布川 輝峰様
毛馬 敏様
菊池
三浦
決済
追加→太陽光
遠藤 宏大様
菊池
武田
決済
風間 健二様
坂本
武田
決済
室谷 祥生様
川名 翔也様
菊池
三浦
決済
片桐 翔太様
三浦
決済
杉山 拓也様
菊池
武田
大塚 友裕様
柏尾（退職）
三浦
臼井 勇貴様
上田
三浦
決済
未提案
未加入
未加入
古庄 永遠様
藪
鈴木
鷲尾 旺保様
鈴木
稲光 玄様
上田
上田
0万円
決済
未提案
未加入
未加入
太陽光提案済み
杉浦 悠様
坂本
武田
舛元 宗一郎様
上田
上田
50万円
決済
未提案
未加入
未加入
松本 健太様
柏尾（退職）
武田
決済
契約済み
萩野 輝樹様
犬塚
武田
石田 翔悟様
尾崎
武田
勝田 直興様
尾崎
鈴木
打ち切り
宮内 大輔様
尾崎
鈴木
否決
安泉 ケヴィンマイケルジュニア様
鈴木（退職）
打ち切り
堀江 萌子様
菊池
三浦
打ち切り
増子 颯太様
犬塚
三浦
打ち切り
永田 玄清様
坂本
三浦
決済
長島 翔太様
小林
武田
0万円
決済
久世 竜様
藪
小林
0万円
決済
未加入
未加入
山川 将範様
勘川 凌汰様
菊池
三浦
決済
小松 千鶴様
小林
武田
0万円
決済
森本 奏音様
犬塚
武田
打ち切り
森戸 健太様
菊池
佐藤(退職)
否決
宮田 健登様
犬塚
武田
鈴木 龍也様
坂本
三浦
決済
根本 隆弘様
坂本
三浦
打ち切り
小笠原 星様
小林
三浦
打ち切り
山際 大雅様
尾崎（退職）
小林
決済
断り
未加入
未加入
松本 冬尉様
坂本
武田
否決
友利 政士様
上田
佐藤(退職者)
0円
否決
未提案
加入済み
未加入
今井 宏太郎様
坂本
武田
小舛 幸一郎様
上田
佐藤(退職者)
0円
決済
未提案
未加入
未加入
松口 孝様
上田
武田
決済
山野内 優志様
小林
武田
否決
武井 諒様
鈴木
小林
決済
契約済み
未加入
未加入
渡辺 敦哉様
犬塚
三浦
決済
坂上 宗希様
阿部 高也様
安藤 奨杜様
宮崎 真樹様
上田
佐藤
否決
高橋 信幸様
犬塚
三浦
決済
蓑内 裕様
尾崎
武田
決済
川口 友希様
坂本
武田
八木原 巧真様
柏尾（退職）
三浦
決済
橋本 芳恵様
尾崎(退職)
武田
清水 大智様
松土 尚行様
犬塚
三浦
決済
高橋 勇気様
坂本
三浦
決済
今飯田 祥様
坂本
三浦・武田
決済
川島 岳己様
犬塚
武田
決済
生田目 真也様
西口 佳佑様
柏尾
武田
否決
中 雅史様
柏尾（退職）
三浦
決済
長田 裕人様
尾崎（退職）
小林
0万円
否決
木村 瞬様
犬塚
武田
川崎 都史様
菊池
否決
オンライン商材切り替え
神山 翔太朗様
犬塚
三浦
打ち切り
佐藤 晃希様
柏尾
武田
否決
佐々木 貴紀様
犬塚
武田
忍田 孝博様
柏尾（退職）
三浦
決済
堤井 雄太様
菊池
否決
炭竈 健太郎様
酒井
三浦
打ち切り
永井 航平様
坂本
三浦
決済
徳島 拓海様
瀧田 柾様
尾辻 心一様
白石 健裕様
上田
上田
0円
決済
未提案
未加入
未加入
鴨井 碧希様
尾崎（退職）
小林
打ち切り
青木 響也様
淵上 洋幸様
宇野 竜介様
藪
小林
決済
契約済み
未加入
未加入
2026/1/29 200万〜
伊藤 甫様
小林
武田
決済
未提案
未加入
未加入
河瀬 佑哉様
犬塚
武田
城 大吾様
藪
小林
50万円
決済
未提案
未加入
未加入
芝本 真吾様
犬塚
三浦
決済
中村 豪留様
藪
小林
打ち切り
橋本 温稀様
北 昌明様
柏尾（退職）
三浦
決済
那須 洸太様
笠井 香織様
武田
否決
松岡 龍星様
犬塚
武田
決済
髙橋 希様
犬塚
武田
稗田 博文様
犬塚
三浦
決済
渡部 雄大様
犬塚
三浦
決済
荒木 実音様
上田
上田
0円
決済
未提案
未加入
未加入
渡辺 悠太様
太田 利希様
柏尾
三浦
進行中
赤澤 俊輔様
犬塚
三浦
進行中
西村 塁様
犬塚
三浦
打ち切り
猿渡 敬太様
坂部 峻也様
佐藤輝(退職）
武田
鈴木 瑛亮様
藪
小林
20万円
決済
鈴木 僚太様
尾崎(退職)
武田
小澤 承可様
菊池
決済
阿部 龍太様
坂本
武田
決済
浅井 望様
尾崎（退職）
武田
吉田 昌平様
犬塚
武田
藤田 雅史様
尾崎
小林
100万円
決済
契約済み
未加入
未加入
2026/1/16 100万円
山本 清文様
専務
決済
笠原 遊太様
坂本
菊池
田城 弘統様
菊池
決済
佐久間 潤様
坂本
三浦
決済
三瓶 真冬様
坂本
三浦
進行中
宮下 直人様
山田 芳裕様
尾崎
小林
200万円
決済
契約済み
未加入
未加入
2025/9/25 200万円
山田 凛平様
藪
小林
100万円
決済
北原 拓弥様
三浦
決済
中村 亮輔様
藪
小林
打ち切り
板敷 磨歩様
佐藤(れ)
市来 伶太様
坂本
武田
決済
平松 雅弘様
菊池
三浦
決済
稲葉 優実様
犬塚
武田
冨地 将也様
尾崎
小林
決済
清水 智様
犬塚
佐藤
和久田 颯太様
田中 彰悟様
高野橋 拓巳様
酒井
武田
決済
西村 翔様
三浦
武田
決済
朽﨑 昭様
綱川 大吾様
菊池
武田
進行中
橋本 諒多様
決済
井上 凛様
尾崎(退職）
武田
水落 悠介様
佐藤れ(退職）
三浦
決済
平原 龍二様
菊池
決済
笹尾 貴務様
上田
上田
打ち切り
本田 亘様
菊池
三浦
否決
浅野 正行様
犬塚
武田
大和田 敬太様
坂本
武田
進行中
池田 正志様
柏尾（退職）
三浦
決済
黒澤 直仁様
坂本
三浦
決済
髙橋 駿平様
坂本
上田
進行中
鈴木 英信様
佐藤れ（退職）
鈴木(退職）・武田
田中 啓登様
長谷川 一鷹様
酒井
上田
10万円
決済
未提案
未加入
未加入
大西 翼様
柏尾（退職）
三浦
決済
吉本 恭平様
尾崎
小林
決済
福本 勘太様
小林
武田CMO
打ち切り
髙橋 昌太様
菊池
三浦
決済
佐藤 香介様
坂本
三浦
打ち切り
大澤 翔太様
菊池
武田・専務
進行中
582万円
大崎 秀弥様
菊池
武田
進行中
疋田 裕也様
柏尾
武田
打ち切り
松下 将様
太田
小林
決済
佐竹 俊吾様
坂本・三浦
武田・専務・CEO
決済
米山 和江様
武田
否決
野口 真聖様
平野
武田
井上 央山様
坂本
武田
決済
田中 慎一様
黒岩 峻一様
塚本達也様
酒井
武田
髙橋拓也様
酒井
武田
菊池嘉彦様
犬塚
上田　三浦
進行中
染谷龍吾様
菊池
武田・専務
進行中
中村博様
藪
小林
0万円
決済
杉浦友哉様
犬塚
上田
進行中
762万円
契約済み
未加入
佐川大介様
酒井
三浦
決済
市毛皓大様
菊池
武田
決済
瀬ノ上昌平様
犬塚
三浦
進行中
小澤泰士様
犬塚
三浦
打ち切り
未提案
太田利希様
進行中"""

# Known staff surnames (used for 担当/同行 detection)
STAFF_NAMES = [
    "武田", "菊池", "坂本", "上田", "鈴木", "佐藤", "三浦", "犬塚",
    "尾崎", "酒井", "藪", "小林", "青木", "平野", "太田", "柏尾",
    "長谷川", "佐藤れ", "佐藤輝", "専務", "CEO", "CMO",
]

STATUS_KEYWORDS = ["決済", "否決", "打ち切り", "進行中", "決済だが×", "決済だが"]
BOND_KEYWORDS = ["契約済み", "未提案"]
RAKUTEN_KEYWORDS = ["加入済み", "未加入"]

def is_customer_name(line):
    """Check if line is a customer name (ends with 様)."""
    return line.strip().endswith("様")

def is_staff_line(line):
    """Check if line looks like a staff name/role reference."""
    line = line.strip()
    # Direct staff name matches
    for name in STAFF_NAMES:
        if line.startswith(name):
            return True
    # Patterns like "鈴木(退職)", "佐藤（退職）", "佐藤れ(退職）", "武田・専務"
    if re.match(r'^[ぁ-ん\u4e00-\u9fff]+[\(（]', line):
        return True
    if re.match(r'^[ぁ-ん\u4e00-\u9fff]+・', line):
        return True
    if re.match(r'^[ぁ-ん\u4e00-\u9fff]+[A-Z]', line):
        return True
    return False

def is_amount(line):
    """Check if line is a monetary amount."""
    return bool(re.match(r'^\d+万?円$', line.strip()))

def is_status(line):
    """Check if line is a real estate status."""
    line = line.strip()
    for kw in STATUS_KEYWORDS:
        if line == kw or line.startswith(kw):
            return True
    return False

def is_bond_status(line):
    """Check if line is a private bond status."""
    return line.strip() in BOND_KEYWORDS

def is_rakuten_status(line):
    """Check if line matches Rakuten Life/Mobile status."""
    return line.strip() in RAKUTEN_KEYWORDS

def parse_customers(raw):
    lines = [l.strip() for l in raw.strip().split("\n") if l.strip()]
    customers = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if is_customer_name(line):
            customer = {
                "name": line,
                "tantou": "",
                "doukou": "",
                "yokin": "",
                "fudousan": "",
                "r6_income": "",
                "r7_income": "",
                "shibosai": "",
                "rakuten_life": "",
                "rakuten_mobile": "",
                "bikou": "",
            }
            i += 1
            staff_count = 0
            rakuten_count = 0
            while i < len(lines) and not is_customer_name(lines[i]):
                cl = lines[i].strip()
                if is_staff_line(cl):
                    if staff_count == 0:
                        customer["tantou"] = cl
                    else:
                        customer["doukou"] = cl
                    staff_count += 1
                elif is_amount(cl):
                    customer["yokin"] = cl
                elif is_status(cl):
                    customer["fudousan"] = cl
                elif is_bond_status(cl):
                    customer["shibosai"] = cl
                elif is_rakuten_status(cl):
                    if rakuten_count == 0:
                        customer["rakuten_life"] = cl
                    else:
                        customer["rakuten_mobile"] = cl
                    rakuten_count += 1
                else:
                    # Notes / bikou
                    if customer["bikou"]:
                        customer["bikou"] += " / " + cl
                    else:
                        customer["bikou"] = cl
                i += 1
            customers.append(customer)
        else:
            i += 1
    return customers

def generate_html(customers):
    # Count stats
    total = len(customers)
    kessai = sum(1 for c in customers if "決済" in c["fudousan"])
    hiketsu = sum(1 for c in customers if c["fudousan"] == "否決")
    uchikiri = sum(1 for c in customers if c["fudousan"] == "打ち切り")
    shinkou = sum(1 for c in customers if c["fudousan"] == "進行中")
    no_status = sum(1 for c in customers if not c["fudousan"])

    rows_html = ""
    for idx, c in enumerate(customers, 1):
        status_class = ""
        if "決済" in c["fudousan"]:
            status_class = "status-kessai"
        elif c["fudousan"] == "否決":
            status_class = "status-hiketsu"
        elif c["fudousan"] == "打ち切り":
            status_class = "status-uchikiri"
        elif c["fudousan"] == "進行中":
            status_class = "status-shinkou"

        fudousan_html = f'<span class="status-badge {status_class}">{c["fudousan"]}</span>' if c["fudousan"] else ""

        rows_html += f"""        <tr>
          <td class="row-num">{idx}</td>
          <td class="customer-name">{c["name"]}</td>
          <td>{c["tantou"]}</td>
          <td>{c["doukou"]}</td>
          <td>{c["yokin"]}</td>
          <td>{fudousan_html}</td>
          <td>{c["r6_income"]}</td>
          <td>{c["r7_income"]}</td>
          <td>{c["shibosai"]}</td>
          <td>{c["rakuten_life"]}</td>
          <td>{c["rakuten_mobile"]}</td>
          <td class="bikou">{c["bikou"]}</td>
        </tr>
"""

    html = f"""<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>顧客管理 - 買い増しリスト</title>
  <style>
    * {{ margin: 0; padding: 0; box-sizing: border-box; }}
    body {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Hiragino Sans", "Noto Sans JP", sans-serif;
      background: #f0f2f5;
      color: #1a1a2e;
      padding: 20px;
    }}
    .container {{
      max-width: 1600px;
      margin: 0 auto;
    }}
    h1 {{
      font-size: 24px;
      font-weight: 700;
      margin-bottom: 8px;
      color: #1a1a2e;
    }}
    .subtitle {{
      color: #666;
      font-size: 14px;
      margin-bottom: 20px;
    }}
    .stats {{
      display: flex;
      gap: 12px;
      margin-bottom: 20px;
      flex-wrap: wrap;
    }}
    .stat-card {{
      background: #fff;
      border-radius: 10px;
      padding: 16px 24px;
      box-shadow: 0 1px 3px rgba(0,0,0,0.08);
      min-width: 120px;
      text-align: center;
    }}
    .stat-card .number {{
      font-size: 28px;
      font-weight: 700;
      line-height: 1.2;
    }}
    .stat-card .label {{
      font-size: 12px;
      color: #888;
      margin-top: 4px;
    }}
    .stat-card.total .number {{ color: #1a1a2e; }}
    .stat-card.kessai .number {{ color: #10b981; }}
    .stat-card.hiketsu .number {{ color: #ef4444; }}
    .stat-card.uchikiri .number {{ color: #f59e0b; }}
    .stat-card.shinkou .number {{ color: #3b82f6; }}
    .stat-card.none .number {{ color: #9ca3af; }}

    .controls {{
      display: flex;
      gap: 12px;
      margin-bottom: 16px;
      flex-wrap: wrap;
      align-items: center;
    }}
    .search-box {{
      flex: 1;
      min-width: 200px;
      padding: 10px 16px;
      border: 2px solid #e2e8f0;
      border-radius: 8px;
      font-size: 14px;
      outline: none;
      transition: border-color 0.2s;
    }}
    .search-box:focus {{
      border-color: #3b82f6;
    }}
    .filter-btn {{
      padding: 8px 16px;
      border: 2px solid #e2e8f0;
      border-radius: 8px;
      background: #fff;
      cursor: pointer;
      font-size: 13px;
      transition: all 0.2s;
      white-space: nowrap;
    }}
    .filter-btn:hover {{
      border-color: #3b82f6;
      color: #3b82f6;
    }}
    .filter-btn.active {{
      background: #3b82f6;
      color: #fff;
      border-color: #3b82f6;
    }}

    .table-wrapper {{
      background: #fff;
      border-radius: 12px;
      box-shadow: 0 1px 3px rgba(0,0,0,0.08);
      overflow-x: auto;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 13px;
    }}
    thead {{
      background: #1a1a2e;
      color: #fff;
      position: sticky;
      top: 0;
      z-index: 10;
    }}
    th {{
      padding: 12px 10px;
      text-align: left;
      font-weight: 600;
      font-size: 12px;
      white-space: nowrap;
      letter-spacing: 0.5px;
    }}
    td {{
      padding: 10px;
      border-bottom: 1px solid #f0f0f0;
      vertical-align: top;
    }}
    tr:hover {{
      background: #f8fafc;
    }}
    .row-num {{
      color: #9ca3af;
      font-size: 11px;
      text-align: center;
      width: 40px;
    }}
    .customer-name {{
      font-weight: 600;
      white-space: nowrap;
      color: #1a1a2e;
    }}
    .bikou {{
      font-size: 12px;
      color: #666;
      max-width: 200px;
    }}

    .status-badge {{
      display: inline-block;
      padding: 3px 10px;
      border-radius: 12px;
      font-size: 11px;
      font-weight: 600;
      white-space: nowrap;
    }}
    .status-kessai {{
      background: #d1fae5;
      color: #065f46;
    }}
    .status-hiketsu {{
      background: #fee2e2;
      color: #991b1b;
    }}
    .status-uchikiri {{
      background: #fef3c7;
      color: #92400e;
    }}
    .status-shinkou {{
      background: #dbeafe;
      color: #1e40af;
    }}

    .count-display {{
      font-size: 13px;
      color: #888;
      padding: 8px 0;
    }}

    @media (max-width: 768px) {{
      body {{ padding: 10px; }}
      .stats {{ gap: 8px; }}
      .stat-card {{ padding: 12px 16px; min-width: 90px; }}
      .stat-card .number {{ font-size: 22px; }}
      table {{ font-size: 12px; }}
      th, td {{ padding: 8px 6px; }}
    }}
  </style>
</head>
<body>
  <div class="container">
    <h1>顧客管理 - 買い増しリスト</h1>
    <p class="subtitle">最終更新: 2026年1月30日</p>

    <div class="stats">
      <div class="stat-card total">
        <div class="number">{total}</div>
        <div class="label">総顧客数</div>
      </div>
      <div class="stat-card kessai">
        <div class="number">{kessai}</div>
        <div class="label">決済</div>
      </div>
      <div class="stat-card hiketsu">
        <div class="number">{hiketsu}</div>
        <div class="label">否決</div>
      </div>
      <div class="stat-card uchikiri">
        <div class="number">{uchikiri}</div>
        <div class="label">打ち切り</div>
      </div>
      <div class="stat-card shinkou">
        <div class="number">{shinkou}</div>
        <div class="label">進行中</div>
      </div>
      <div class="stat-card none">
        <div class="number">{no_status}</div>
        <div class="label">未設定</div>
      </div>
    </div>

    <div class="controls">
      <input type="text" class="search-box" id="searchBox" placeholder="顧客名・担当・備考で検索...">
      <button class="filter-btn active" data-filter="all">全て</button>
      <button class="filter-btn" data-filter="決済">決済</button>
      <button class="filter-btn" data-filter="否決">否決</button>
      <button class="filter-btn" data-filter="打ち切り">打ち切り</button>
      <button class="filter-btn" data-filter="進行中">進行中</button>
      <button class="filter-btn" data-filter="none">未設定</button>
    </div>
    <div class="count-display" id="countDisplay"></div>

    <div class="table-wrapper">
      <table id="customerTable">
        <thead>
          <tr>
            <th>#</th>
            <th>顧客名</th>
            <th>担当</th>
            <th>同行</th>
            <th>預金</th>
            <th>不動産</th>
            <th>R6:年収</th>
            <th>R7:年収</th>
            <th>私募債</th>
            <th>楽天生命</th>
            <th>楽天モバイル</th>
            <th>備考</th>
          </tr>
        </thead>
        <tbody>
{rows_html}        </tbody>
      </table>
    </div>
  </div>

  <script>
    const searchBox = document.getElementById('searchBox');
    const filterBtns = document.querySelectorAll('.filter-btn');
    const rows = document.querySelectorAll('#customerTable tbody tr');
    const countDisplay = document.getElementById('countDisplay');
    let currentFilter = 'all';

    function updateDisplay() {{
      const query = searchBox.value.toLowerCase();
      let visible = 0;
      rows.forEach(row => {{
        const text = row.textContent.toLowerCase();
        const statusCell = row.cells[5]?.textContent.trim() || '';
        let matchFilter = true;
        if (currentFilter === 'none') {{
          matchFilter = statusCell === '';
        }} else if (currentFilter !== 'all') {{
          matchFilter = statusCell.includes(currentFilter);
        }}
        const matchSearch = !query || text.includes(query);
        if (matchFilter && matchSearch) {{
          row.style.display = '';
          visible++;
        }} else {{
          row.style.display = 'none';
        }}
      }});
      countDisplay.textContent = visible + ' 件表示中 / ' + rows.length + ' 件';
    }}

    searchBox.addEventListener('input', updateDisplay);
    filterBtns.forEach(btn => {{
      btn.addEventListener('click', () => {{
        filterBtns.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        currentFilter = btn.dataset.filter;
        updateDisplay();
      }});
    }});

    updateDisplay();
  </script>
</body>
</html>
"""
    return html

if __name__ == "__main__":
    customers = parse_customers(RAW_DATA)
    html = generate_html(customers)
    with open("/home/user/n8n-docs/customer_list.html", "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Generated HTML with {len(customers)} customers.")
