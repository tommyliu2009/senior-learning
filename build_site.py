#!/usr/bin/env python3
"""高齡自主學習補助網（web33.subsidyking.tw）靜態網站產生器。
資料來源皆為公開官方與媒體頁面，逐筆附出處；不放任何 .pdf 連結。"""
import json, html, os

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://web33.subsidyking.tw/"
NAME = "高齡自主學習補助網"
FULL = "高齡自主學習補助網｜教育部補助高齡自主學習團體實施計畫"
DESC = ("整理教育部補助高齡自主學習團體實施計畫：誰能申請、每計畫最高補助新臺幣8萬元、申請時程、申請步驟、"
        "結案核銷、各地真實案例，以及高齡自主學習團體帶領人培訓（基礎與專業課程共84小時）與合格證明書取得方式。")
esc = lambda s: html.escape(str(s), quote=True)

SRC = {
 "plan116": ("教育部樂齡學習網：【公告】116年度教育部補助高齡自主學習團體實施計畫（2026/12/17）",
             "https://moe.senioredu.moe.gov.tw/Home/News?side_nav=ContentEducation&type=Education&load_url=EduMoreNewsDataRead?educationMessageFileViewModel.enFormId=ninwi12tcv0yT5Dd6W5p2A_c_c"),
 "rev116": ("教育部樂齡學習網：【轉知】修正「116年度教育部補助高齡自主學習團體實施計畫」（花蓮縣政府，2026/12/18）",
            "https://moe.senioredu.moe.gov.tw/Home/News?side_nav=ContentGoverment&type=Government&load_url=GovMoreNewsDataRead?governmentMessageFileViewModel.enFormId=7XYSUPNSxEi62jGGXfSrvA_c_c"),
 "intro": ("教育部樂齡學習網：高齡自主學習團體計畫簡介",
           "https://moe.senioredu.moe.gov.tw/Home/Senior?side_nav=ContentTeacher_1"),
 "moe115": ("教育部各司處補助公告：115年教育部推動高齡自主學習團體實施計畫",
            "https://www.moe.gov.tw/News_Content.aspx?n=8DA931302D1852A3&sms=F87394FD43CD901F&s=E5B7385087995755"),
 "cyc115": ("嘉義縣教育資訊網：轉知教育部「115年度推動高齡自主學習團體實施計畫」相關資訊（2025/09/18）",
            "https://www.cyc.edu.tw/modules/tadnews/index.php?nsn=88896"),
 "kl116": ("基隆市政府教育處：【轉知】教育部補助「116年度高齡自主學習團體實施計畫」（2026/10/19）",
           "https://www.klcg.gov.tw/tw/education/3521-323671.html"),
 "law": ("教育部主管法規共用系統：教育部補助及獎勵辦理樂齡學習活動及業務實施要點",
         "https://edu.law.moe.gov.tw/LawContent.aspx?id=GL000962"),
 "train": ("教育部主管法規共用系統：教育部推動樂齡學習專業人員培訓要點（113年4月30日修正）",
           "https://edu.law.moe.gov.tw/LawContent.aspx?id=GL000636"),
 "senior": ("教育部樂齡學習網", "https://moe.senioredu.moe.gov.tw/"),
 "story_res": ("教育部樂齡學習網：在歲月中綻放韌性——從帶領人的眼中看見高齡者的生命力量（2026/12/03）",
               "https://moe.senioredu.moe.gov.tw/Home/Senior?side_nav=ContentTeacher_7&load_url=RetirementInfoMore?retirementInfoViewModels.id=1626"),
 "story_10y": ("教育部樂齡學習網：十年有成，初心不變——共譜自主學習的精彩篇章（2026/12/03）",
               "https://moe.senioredu.moe.gov.tw/Home/Senior?side_nav=ContentTeacher_7&load_url=RetirementInfoMore?retirementInfoViewModels.id=1625"),
 "story_new": ("教育部樂齡學習網：新心相習，攜手前行——新帶領人的成長旅程（2026/01/07）",
               "https://moe.senioredu.moe.gov.tw/Home/Senior?side_nav=ContentTeacher_7&load_url=RetirementInfoMore?retirementInfoViewModels.id=1577"),
 "story_hand": ("教育部樂齡學習網：用溫暖的雙手，牽起學習的無限可能（2025/04/24）",
                "https://moe.senioredu.moe.gov.tw/Home/Senior?side_nav=ContentTeacher_7&load_url=RetirementInfoMore?retirementInfoViewModels.id=226"),
 "story_do": ("教育部樂齡學習網：自主學習做就對了！讓生命彼此連結（2025/04/24）",
              "https://moe.senioredu.moe.gov.tw/Home/Senior?side_nav=ContentTeacher_7&load_url=RetirementInfoMore?retirementInfoViewModels.id=227"),
 "story_113": ("教育部樂齡學習網：自主學習馬力十足，讓自主學習十年續航，再創輝煌（113年成果發表，2025/04/24）",
               "https://moe.senioredu.moe.gov.tw/Home/Senior?side_nav=ContentTeacher_7&load_url=RetirementInfoMore?retirementInfoViewModels.id=229"),
 "moe108": ("教育部終身教育司：銀髮飛揚．自主學習——108年度高齡自主學習團體成果發表暨交流座談會",
            "https://depart.moe.edu.tw/ED2400/News_Content.aspx?n=15388506A60ACB81&sms=87137EA6056ADFD1&s=A2827C85CF42F02E"),
 "rti": ("中央廣播電臺：讓學習成為生命的光——「高齡自主學習團體計畫」，陪伴長者活出精彩人生（2026/11/18）",
         "https://www.rti.org.tw/programnews?uid=4&pid=118465"),
 "ner": ("國立教育廣播電臺：人生100！郭素珍老師與藺草的樂齡奇蹟（2026/10/11）",
         "https://www.ner.gov.tw/Program/Episode/26100510455656605/"),
 "beclass": ("BeClass 線上報名：愛雅老師芳療經絡保健共學團（教育部的高齡自主學習團體）",
             "https://www.beclass.com/rid=294dada673553b04de2e"),
 "ltn": ("自由時報：台南偏鄉女力崛起 推動樂齡課程溫暖人心（2025/10/31）",
         "https://news.ltn.com.tw/news/life/breakingnews/5229721"),
 "newsday7": ("好視新聞網：樂齡齊心、價值永續 第7屆樂齡教育奉獻獎頒獎典禮暨樂齡學習論壇（2025/12/12）",
              "https://newsday.tw/news/471795"),
 "yam": ("蕃新聞（桃園電子報）：陶藝結合客家文化！張峻瑜師生展即起桃市圖新屋分館亮相（2024/11/17）",
         "https://n.yam.com/Article/20241117702898"),
 "subsidyking": ("補助王：教育部補助辦理高齡自主學習團體實施計畫", "https://www.subsidyking.tw/p/900009.html"),
}

CASES = [
 dict(county="花蓮縣", region="東部", group="花蓮縣幸福生活美學交流協會（帶領人柯綠蘿）", topic="生活美學・手作",
      theme="生活美學、繪畫、手作與自然花藝",
      feature="柯綠蘿於2017年接受帶領人培訓後，回到故鄉投入長者服務，以自主、自助與互助的方式帶領團體，希望長者從被動接受轉為主動參與和分享。",
      result="80歲的萍媽媽因糖尿病接受截肢手術，休養復健一年多後回到團體，從坐輪椅、改用助步器，到能自己走進教室，持續參與繪畫、手作與花藝；她說星期三是最期待、最快樂的一天。",
      src=["rti", "story_res"]),
 dict(county="苗栗縣", region="中部", group="健康養生樂學社（帶領人黃錦湧）", topic="健康體能",
      theme="健康養生：有氧健康操、DIY運動器材、手作與數位工具",
      feature="在苗栗山城陪伴長者走過十年。帶領人從簡單的暖身操開始，用溫和鼓勵與示範陪長者慢慢融入，並從活動傳遞者轉為學習的引導者。",
      result="90歲的詹大哥原本習慣坐在最後一排、缺乏信心，學會第一個有氧健康操動作後，改坐前排積極參與；一位較內向的王大姐學會用手機拍照，並透過群組和夥伴分享。",
      src=["story_res"]),
 dict(county="苗栗縣", region="中部", group="苑裡鎮房裡社區「出水樂活創藝健康促進團」（帶領人郭素珍）", topic="傳統工藝",
      theme="在地傳統工藝「藺草編織」，結合懷舊治療與交通安全",
      feature="郭素珍在國小服務40年、103年退休後投入樂齡領域，把苑裡快要沒落的藺草編織轉成高齡自主學習教案，用藺草的香氣與觸感引導長者說出生命故事，並把編織動作轉化為肌力活動。",
      result="平均七、八十歲的長輩從「被照顧者」轉為把藺草技藝教給年輕世代與新住民的「文化傳承者」；她也以交通安全「路老師」身分帶長者社區走讀。曾獲教育部「全國十大優良教案」與第三屆「樂齡教育奉獻獎」。",
      src=["ner"]),
 dict(county="金門縣", region="離島", group="湖峰社區活動中心（帶領人曾秀玲）", topic="健康體能",
      theme="健康體適能",
      feature="對社區長輩來說，機構式學習場所路程較遠；團體活動就在湖峰社區活動中心，走路就能到，長輩很樂意出門參與。",
      result="帶領人與當地長輩培養出如親人般的感情，活動時間之外也會陪伴、關心長輩；長輩表示透過團體學到健康體適能，社區凝聚力也增強了。",
      src=["moe108"]),
 dict(county="高雄市", region="南部", group="帶領人陳馨的自主學習團體", topic="數位・生命故事",
      theme="用電腦製作個人生命故事書",
      feature="帶領長輩用電腦把以前的照片搭配文字，以簡報軟體做成生命故事書；許多長輩不熟悉電腦，帶領人與團隊夥伴耐心協助。",
      result="有些長輩起初擔心看到舊照片觸景傷情，隨著帶領人引導與同學互相分享，逐漸打開心房，重溫過去的美好時光，也學會電腦技巧。",
      src=["moe108"]),
 dict(county="高雄市", region="南部", group="自在人生共學團（帶領人莊雪麗）", topic="音樂",
      theme="口琴吹奏",
      feature="從資源最匱乏的原鄉部落開始推動共學，規劃口琴吹奏課程。",
      result="口琴課程幫助長者訓練肺活量，重新掌握身體自主權；莊雪麗獲教育部第7屆樂齡教育奉獻獎「傑出帶領人獎」。",
      src=["newsday7"]),
 dict(county="臺南市", region="南部", group="後壁區「共友共好樂學團」（帶領人徐淑梃）", topic="藝術創作",
      theme="藝術創作",
      feature="徐淑梃在後壁成立「共友共好樂學團」，用藝術創作療癒生命，讓學習變成溫暖的陪伴。",
      result="獲教育部第7屆樂齡教育奉獻獎「傑出帶領人獎」。",
      src=["ltn"]),
 dict(county="桃園市", region="北部", group="芳療經絡保健共學團（帶領人曾愛雅）", topic="健康體能",
      theme="芳香精油與經絡身心保健、紓壓養生",
      feature="帶領人在報名頁說明這是提報教育部的高齡自主學習團體，上課地點在桃園市中壢區；114年6月2日至9月15日每週一上午上課，共16週，對象為年滿55歲，學費全免、酌收材料費。",
      result="課程涵蓋芳香療法、居家常用精油、12經絡認識、穴道按摩與芳療手作，名額20位。",
      src=["beclass"]),
 dict(county="桃園市", region="北部", group="刻畫人生樂陶緣學習團（帶領人張峻瑜）", topic="藝術創作",
      theme="陶藝創作",
      feature="透過陶藝創作訓練手部靈活性、激發腦力，並以公益活動促進社區關懷。",
      result="在113年高齡自主學習團體成果發表會展示成果。桃園電子報另報導張峻瑜師生陶藝展於桃園市立圖書館新屋分館展出，並提到他推動高年齡自主學習。",
      src=["story_113", "yam"]),
 dict(county="來源未載明縣市", region="未載明", group="福至長青樂學團（帶領人鄭福妹）", topic="綜合共學",
      theme="健康生活、人生分享與創意手作",
      feature="鄭福妹卸下教職後，於110年疫情期間完成帶領人培訓並創立團體。團體採「人人有貢獻」，學員依興趣與專長擔任分享講師、場地布置、攝影或群組管理，也用手機、Google表單與QR Code蒐集回饋。",
      result="五年來近百位平均年齡約70歲的學員走進團體。",
      src=["story_10y"]),
 dict(county="來源未載明縣市", region="未載明", group="帶領人翁碧菁的自主學習團體", topic="綜合共學",
      theme="多元主題，例如木工製作按摩棒與刮痧板",
      feature="翁碧菁於104年教育部正式推動計畫時開始提案，十年持續深耕；原場地無法使用時，在家人支持下改用自家空間，讓團體延續。",
      result="獨居或較少家人陪伴的長者透過活動建立情誼；她以「不考試、不比高下、不聊八卦」鼓勵新學員放心參加。",
      src=["story_10y"]),
 dict(county="來源未載明縣市", region="未載明", group="樂玩勤學團（帶領人郭璟臻）", topic="健康體能",
      theme="方塊踏步運動",
      feature="113年度通過培訓的新帶領人，以方塊踏步運動為核心，循序漸進安排活動，兼顧安全與學習成效。",
      result="首次執行就完成16次活動；65歲、因小中風復健的許先生說參加後行動比以前自如一些。",
      src=["story_new"]),
 dict(county="來源未載明縣市", region="未載明", group="樂活共學團（帶領人王敬薰）", topic="園藝・環保手作",
      theme="園藝、環保手作與創意療癒小物",
      feature="以園藝、環保手作與創意療癒小物為核心，從暖身引導到成果分享。",
      result="長者完成竹蝴蝶、紙漿花器等作品，並主動提出個人創意，活動從單向學習轉為彼此交流。",
      src=["story_new"]),
 dict(county="來源未載明縣市", region="未載明", group="樂活學習社（帶領人李秀敏）", topic="健康體能",
      theme="律動健身",
      feature="107年在社區開設「律動健身」主題活動並連續多年推動，長者每週一次哼唱與律動，也鼓勵大家擔任「小老師」分享交通安全與健康飲食。",
      result="成員王大姐透過輕鬆律動改善下肢無力、手部更靈活；成員也提到「竹棒敲敲快樂舞」能舒筋活血、促進交流。",
      src=["story_hand"]),
 dict(county="來源未載明縣市", region="未載明", group="帶領人陳翠宜的自主學習團體", topic="身心照護",
      theme="正念自我照護",
      feature="陳翠宜原是樂齡中心志工講師，參加帶領人培訓後走進社區；里長熱心提供免費場地，幹部協助組織與招生。",
      result="以「正念自我照護」為主題邀請專業講師，讓成員學習用正念技巧調整情緒、緩解壓力。",
      src=["story_do"]),
 dict(county="來源未載明縣市", region="未載明", group="帶領人彭麗琳的自主學習團體", topic="生涯規劃",
      theme="老人的生涯規劃、家庭關係經營",
      feature="剛退休即接續帶領人培訓，從社區出發設計貼近日常的主題，並依學員需求滾動調整。",
      result="退休教師、公務員與家庭主婦都能找到適合的學習方式；有人經過圖書館被海報吸引而加入。",
      src=["story_do"]),
 dict(county="排灣族部落（來源未載明縣市）", region="未載明", group="部落樂活共學團（帶領人李宜潔）", topic="傳統工藝",
      theme="排灣族文化創作工藝：毛線纏繞、月桃葉編織、穀類釀酒",
      feature="以排灣族文化創作工藝品，傳承部落智慧與生活故事。",
      result="在113年高齡自主學習團體成果發表會展示成果。",
      src=["story_113"]),
]

FAQ = [
 ("誰可以申請這項補助？",
  "由取得教育部「高齡自主學習團體帶領人」合格證明書的帶領人提出申請，向團體辦理地點所在的縣市政府送件。取得證明書後未於5年內申請計畫運作者，原則上不得再申請，但近3年累計參加高齡教育相關培訓至少30小時、曾通過計畫因故終止並獲同意，或近5年內曾擔任協同帶領人者除外。"),
 ("每團可以補助多少錢？",
  "依116年度實施計畫，每計畫申請及核定補助金額最高為新臺幣8萬元。核定金額會依帶領人前次運作團體的成效、教育部年度預算額度及審查結果擇優核定，屬於部分補助。"),
 ("什麼時候可以申請？",
  "實施計畫寫明相關重要日程由教育部及各縣市政府另行公告。近年實際梯次是：115年度自114年11月1日至11月30日受理；116年度第一次申請為115年10月1日至10月31日截止，之後因計畫修正辦理第2次徵件，期間為115年12月14日至12月24日。法規中「每年5月、11月」受理的規定，是針對社會教育機構、學校、機關、非營利機構及團體辦理的樂齡學習活動，並非本計畫的固定梯次。申請前請以教育部樂齡學習網及所在縣市政府的最新公告為準。"),
 ("團體要有多少學員？",
  "學員須年滿55歲以上。招收學員應達15人以上，離島或偏遠地區應達10人以上，每一計畫以不超過25人為原則。團體組織包含帶領人1人、幹部至多3人（含協同帶領人1人）及學員。"),
 ("一個帶領人可以申請幾件？",
  "首次執行的帶領人以申請1件計畫為限；非首次執行的帶領人至多申請2件。申請2件且跨區辦理者，須分別向各縣市政府申請。兩位帶領人也可在條件相符時採聯合提案。"),
 ("課程要上幾次、多久？",
  "每計畫期程16次（4個月），原則每週1次連續安排，每次3小時，學習總時數48小時。每次活動中，主題學習時間原則不少於120分鐘，融入活動（含政策宣導）不超過60分鐘，政策宣導議題融入次數應達6次以上。116年度團體實際可申請運作的實施期間為當年度4月至11月。"),
 ("可以在樂齡學習中心上課嗎？",
  "116年度修正後的計畫寫明，避免於樂齡學習中心、樂齡大學，或其他部會、縣市政府補助辦理的類似場域運作；若結合這些場域的參與學員或其他既成團體，其學員以不超過自主團體學員50%為原則，偏遠地區等情形以不超過70%為原則。"),
 ("怎樣才能成為帶領人？",
  "依教育部推動樂齡學習專業人員培訓要點，高齡自主學習團體帶領人須完成基礎課程及專業課程培訓，共84小時，並經評核通過，由教育部發給合格證明書。培訓招生資訊請留意教育部樂齡學習網的最新公告。"),
 ("結案時要準備什麼？",
  "活動結束後，帶領人應先完成樂齡學習網的期中及期末成果填報，並經各縣市政府及總計畫團隊審核確認無誤，才能向縣市政府辦理結案；未完成填報者不予核發經費。結案時應檢附收支結算表、支用單據及成果報告。"),
]

def src_link(k):
    n, u = SRC[k]
    return f'<a href="{esc(u)}" target="_blank" rel="noopener">{esc(n)}</a>'

def li_src(keys):
    return "".join(f"<li>{src_link(k)}</li>" for k in keys)

CSS = """
:root{--ink:#1b2430;--muted:#3d4a5c;--brand:#0b4f6c;--brand2:#083a50;--accent:#b34700;--bg:#f6f4ee;--card:#fff;--line:#d5dbe3;--ok:#0f6b3a}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:"Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif;font-size:20px;line-height:1.75;color:var(--ink);background:var(--bg)}
a{color:#0a4d8c}
a:focus,button:focus,input:focus,select:focus{outline:3px solid #f0a500;outline-offset:2px}
.skip{position:absolute;left:-999px;top:0;background:#fff;padding:8px 12px}
.skip:focus{left:8px;z-index:10}
header.top{background:var(--brand);color:#fff}
.wrap{max-width:1100px;margin:0 auto;padding:0 18px}
.top .wrap{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px;padding-top:14px;padding-bottom:14px}
.brand{font-size:1.6rem;font-weight:800;color:#fff;text-decoration:none}
.brand small{display:block;font-size:.8rem;font-weight:500;opacity:.95}
nav.main a{color:#fff;text-decoration:none;margin-left:14px;font-weight:600;border-bottom:2px solid transparent}
nav.main a:hover{border-bottom-color:#ffd166}
.hero{background:linear-gradient(135deg,#0b4f6c,#146c94);color:#fff;padding:34px 0 30px}
.hero h1{font-size:2.1rem;line-height:1.35;margin:0 0 10px}
.hero p{font-size:1.1rem;margin:0;max-width:900px}
section{padding:30px 0}
section h2{font-size:1.7rem;color:var(--brand2);margin:0 0 14px;border-left:8px solid #f0a500;padding-left:12px}
section h3{font-size:1.25rem;margin:18px 0 8px;color:var(--brand2)}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 18px;box-shadow:0 1px 2px rgba(0,0,0,.04)}
.card .k{font-size:.95rem;color:var(--muted);font-weight:700}
.card .v{font-size:1.45rem;font-weight:800;color:var(--brand);line-height:1.4;margin:4px 0}
.card p{margin:4px 0 0}
.note{background:#fff7e0;border:2px solid #f0c36d;border-radius:12px;padding:14px 16px;margin-top:16px}
.note strong{color:#7a3e00}
table{width:100%;border-collapse:collapse;background:#fff;font-size:1rem}
th,td{border:1px solid var(--line);padding:10px 12px;text-align:left;vertical-align:top}
th{background:#e8f1f5;width:28%}
ol.steps{counter-reset:s;list-style:none;padding:0;margin:0}
ol.steps li{position:relative;background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 16px 14px 64px;margin:10px 0}
ol.steps li::before{counter-increment:s;content:counter(s);position:absolute;left:14px;top:14px;width:38px;height:38px;border-radius:50%;background:var(--brand);color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center}
.filters{display:flex;flex-wrap:wrap;gap:12px;align-items:end;background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px;margin-bottom:14px}
.filters label{display:flex;flex-direction:column;font-weight:700;font-size:.95rem;gap:4px}
select,input[type=search]{font-size:1.05rem;padding:8px 10px;border:2px solid #9fb0c0;border-radius:8px;background:#fff;min-width:180px}
button.reset{font-size:1rem;padding:9px 14px;border-radius:8px;border:2px solid var(--brand);background:#fff;color:var(--brand);font-weight:700;cursor:pointer}
#count{font-weight:700;margin:6px 0 12px}
.case{background:#fff;border:1px solid var(--line);border-left:8px solid var(--brand);border-radius:12px;padding:16px 18px;margin:0 0 14px}
.case h3{margin:0 0 6px;font-size:1.25rem}
.tags{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px}
.tag{display:inline-block;background:#e8f1f5;color:#083a50;border-radius:999px;padding:2px 12px;font-size:.9rem;font-weight:700}
.tag.topic{background:#fff0e0;color:#7a3e00}
.case dl{display:grid;grid-template-columns:7.5em 1fr;gap:4px 10px;margin:6px 0}
.case dt{font-weight:800;color:var(--muted)}
.case dd{margin:0}
.case .src{font-size:.95rem;margin-top:8px}
.case .src ul{margin:2px 0 0;padding-left:1.2em}
details{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin:10px 0}
summary{font-weight:800;font-size:1.1rem;cursor:pointer;color:var(--brand2)}
details p{margin:10px 0 4px}
footer{background:#102a3a;color:#eef3f6;padding:26px 0;margin-top:20px}
footer a{color:#ffe08a}
.ad{margin-top:10px;line-height:1.7}
.small{font-size:.95rem;color:var(--muted)}
@media (max-width:720px){
 body{font-size:18px}
 .hero h1{font-size:1.65rem}
 nav.main{width:100%}
 nav.main a{margin:4px 12px 4px 0;display:inline-block}
 th{width:34%}
 .case dl{grid-template-columns:1fr}
 .case dt{margin-top:6px}
 select,input[type=search]{min-width:0;width:100%}
 .filters label{width:100%}
}
"""

def case_html(c):
    srcs = "".join(f"<li>{src_link(k)}</li>" for k in c["src"])
    return f'''<article class="case" data-county="{esc(c['county'])}" data-region="{esc(c['region'])}" data-topic="{esc(c['topic'])}">
<div class="tags"><span class="tag">{esc(c['county'])}</span><span class="tag">{esc(c['region'])}</span><span class="tag topic">{esc(c['topic'])}</span></div>
<h3>{esc(c['group'])}</h3>
<dl><dt>學習主題</dt><dd>{esc(c['theme'])}</dd>
<dt>運作特色</dt><dd>{esc(c['feature'])}</dd>
<dt>成果與改變</dt><dd>{esc(c['result'])}</dd></dl>
<div class="src">出處：<ul>{srcs}</ul></div>
</article>'''

def options(values):
    return "".join(f'<option value="{esc(v)}">{esc(v)}</option>' for v in values)

counties = []
for c in CASES:
    if c["county"] not in counties:
        counties.append(c["county"])
regions = ["北部", "中部", "南部", "東部", "離島", "未載明"]
topics = []
for c in CASES:
    if c["topic"] not in topics:
        topics.append(c["topic"])

faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
site_ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "WebSite", "@id": SITE + "#site", "name": NAME, "alternateName": FULL, "url": SITE,
     "inLanguage": "zh-Hant-TW", "description": DESC, "publisher": {"@id": SITE + "#org"}, "dateModified": "2026-12-28"},
    {"@type": "Organization", "@id": SITE + "#org", "name": "仁禾資訊管理", "url": SITE, "email": "tommyliu2009@gmail.com"},
]}

faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in FAQ)

page = f'''<!DOCTYPE html>
<html lang="zh-Hant-TW">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(FULL)}</title>
<meta name="description" content="{esc(DESC)}">
<link rel="canonical" href="{SITE}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(FULL)}">
<meta property="og:description" content="{esc(DESC)}">
<meta property="og:url" content="{SITE}">
<meta property="og:locale" content="zh_TW">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{esc(FULL)}">
<meta name="twitter:description" content="{esc(DESC)}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-7374EDFKBH"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-7374EDFKBH');</script>
<script type="application/ld+json">{json.dumps(site_ld, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#main">跳到主要內容</a>
<header class="top"><div class="wrap">
<a class="brand" href="./">高齡自主學習補助網<small>教育部補助高齡自主學習團體實施計畫</small></a>
<nav class="main" aria-label="主選單">
<a href="#overview">快速總覽</a><a href="#rules">申請要點</a><a href="#cases">各地案例</a><a href="#leader">帶領人培訓</a><a href="#faq">常見問答</a>
</nav>
</div></header>

<div class="hero"><div class="wrap">
<h1>長輩揪團學習，教育部補助帶領人來辦</h1>
<p>高齡自主學習團體由培訓合格的帶領人組成，走進社區或偏遠地區，陪55歲以上的長輩每週一起學習。本站整理官方規定、申請流程、各地真實案例，以及帶領人培訓與合格證明書的取得方式。</p>
</div></div>

<main id="main" class="wrap">

<section id="overview" aria-labelledby="h-overview">
<h2 id="h-overview">快速總覽</h2>
<div class="cards">
<div class="card"><div class="k">誰能申請</div><div class="v">合格帶領人</div><p>取得教育部高齡自主學習團體帶領人合格證明書者，向辦理地點所在的縣市政府提出申請。</p></div>
<div class="card"><div class="k">補助額度</div><div class="v">每計畫最高 8 萬元</div><p>新臺幣，部分補助。依前次運作成效、年度預算與審查結果擇優核定。</p></div>
<div class="card"><div class="k">學員條件</div><div class="v">55 歲以上</div><p>一般地區應達 15 人以上，離島或偏遠地區應達 10 人以上，每計畫以不超過 25 人為原則。</p></div>
<div class="card"><div class="k">運作方式</div><div class="v">16 次・48 小時</div><p>約 4 個月，原則每週 1 次、每次 3 小時。116 年度可運作期間為當年度 4 月至 11 月。</p></div>
</div>
<div class="note" id="schedule">
<strong>申請時程提醒：</strong>實施計畫寫明「相關重要日程由本部及各縣市政府另行公告」，每年梯次請以公告為準。近年查到的實際受理期間如下：
<ul>
<li>115 年度：114 年 11 月 1 日至 11 月 30 日截止（以郵戳為憑）。</li>
<li>116 年度第一次申請：115 年 10 月 1 日至 10 月 31 日截止（以郵戳為憑）；各縣市初審收件日可能更早，例如基隆市請帶領人於 115 年 10 月 27 日前送件。</li>
<li>116 年度第 2 次徵件：因計畫修正，申請期間為 115 年 12 月 14 日至 12 月 24 日。</li>
</ul>
<p>另外，「教育部補助及獎勵辦理樂齡學習活動及業務實施要點」規定，社會教育機構、學校、機關、非營利機構及團體辦理樂齡學習活動時，分兩階段受理：每年 1 月至 6 月辦理的活動，於前一年 11 月受理；每年 7 月至 12 月辦理的活動，於當年 5 月受理。同一要點對高齡自主學習團體則另定為「於本部公告期限內」提出。因此每年 5 月、11 月可以先上教育部樂齡學習網看看有沒有新公告，但不要把這兩個月當成高齡自主學習團體的固定收件期。</p>
<p class="small">出處：{src_link("cyc115")}；{src_link("kl116")}；{src_link("rev116")}；{src_link("law")}</p>
</div>
</section>

<section id="rules" aria-labelledby="h-rules">
<h2 id="h-rules">官方要點拆解</h2>
<p>以下依「116年度教育部補助高齡自主學習團體實施計畫」（115年9月30日函頒，115年10月19日、12月17日兩次修訂）整理。</p>
<h3>計畫依據與目標</h3>
<ul>
<li>依據「樂齡學習活動補助與訪視輔導及獎勵辦法」及「教育部補助及獎勵辦理樂齡學習活動及業務實施要點」辦理。</li>
<li>補助直轄市、縣（市）政府辦理高齡自主學習團體，培育及輔導帶領人成立自主團體，鼓勵高齡者選定多元學習主題、以自主自助方式運作，並深耕偏鄉及離島地區。</li>
<li>教育部樂齡學習網說明，這項計畫和樂齡學習中心這類機構式學習不同，重點在偏鄉及都市邊陲等交通不便地區，主題可包括養生保健、家庭與人際關係、自我實現與生命意義、生活新知、環保人文及興趣嗜好等。</li>
</ul>
<h3>申請資格</h3>
<ul>
<li>取得教育部自主團體帶領人合格證明書者。</li>
<li>取得證明書後未於 5 年內申請計畫運作者，不得再申請；但有下列情形之一者不在此限：近 3 年內累計參加高齡教育相關培訓課程至少 30 小時；曾通過計畫申請案因故終止並獲同意；近 5 年內曾擔任協同帶領人。</li>
<li>首次執行的帶領人以申請 1 件為限；非首次執行者至多申請 2 件，跨區辦理須分別向各縣市政府申請。</li>
</ul>
<h3>團體與課程規定</h3>
<table>
<tr><th>組織</th><td>帶領人 1 人、幹部至多 3 人（含協同帶領人 1 人）及學員。帶領人應實際到場帶領。</td></tr>
<tr><th>學員</th><td>年滿 55 歲以上，以健康及亞健康的高齡者為對象，優先招募新成員。應達 15 人以上，離島或偏遠地區 10 人以上，以不超過 25 人為原則。</td></tr>
<tr><th>運作場域</th><td>避免於樂齡學習中心、樂齡大學或其他政府補助的類似場域運作；結合這些場域學員或既成團體者，其學員以不超過 50% 為原則，偏遠地區等情形以不超過 70% 為原則。</td></tr>
<tr><th>課程</th><td>16 次（4 個月），原則每週 1 次、每次 3 小時，共 48 小時。主題學習原則不少於 120 分鐘，融入活動（含政策宣導）不超過 60 分鐘，政策宣導融入應達 6 次以上。</td></tr>
<tr><th>學習主題類別</th><td>養生保健、家庭與人際關係、老年生活規劃與生命意義、生活新知與社會發展、環保與人文、休閒生活與興趣。</td></tr>
<tr><th>師資</th><td>以團體成員擔任為原則；必要時得外聘專業講師，時數以不超過總時數 25% 為原則。</td></tr>
<tr><th>收費</th><td>得經全體學員同意後向學員酌收費用，並應公開收支明細。</td></tr>
</table>
<h3>補助額度與經費項目</h3>
<ul>
<li>每計畫申請及核定補助金額最高為新臺幣 8 萬元。</li>
<li>優予補助條件：前次訪視輔導績優；中低收入戶、原住民、新住民、身心障礙者及 80 歲以上學員占 50% 以上；於偏遠地區辦理。</li>
<li>可編列項目包括講師鐘點費、材料費（總額以 15,000 元為限）、工作費、印刷費、講義資料費、外部場地租用費（上限 10,000 元）、場地布置費（上限 2,000 元）、器材租借費（上限 4,000 元）、交通費、保險費等；離島計畫交通費得酌增機票補助，以 15,000 元為上限。不得編列設備費、茶水及膳雜費。</li>
<li>已獲其他機關補助的項目不得重複申請。</li>
</ul>
<h3>審查與核定</h3>
<ol class="steps">
<li>帶領人備妥申請文件，向辦理地點所在的縣市政府提出申請。</li>
<li>縣市政府進行初審，將初審結果彙整函報教育部。</li>
<li>教育部及總計畫承辦學校邀集學者專家複審，必要時請縣市政府或帶領人列席說明。</li>
<li>核定後由縣市政府公告通過名單，並通知帶領人依審查意見修正。</li>
<li>縣市政府辦理聯繫會議，帶領人須參加（因故無法參加時由協同帶領人全程參與）。未出席或未依意見修正規劃書者，不予核發經費；修正後的規劃書送縣市政府留存備查後才可執行。</li>
</ol>
<h3>申請文件</h3>
<p>整份文件包含附件不得超過 35 頁：</p>
<ul>
<li>目次</li>
<li>自主團體申請表、學員名冊、最近一次計畫執行成效表</li>
<li>自主團體活動規劃表</li>
<li>高齡自主學習團體帶領人運作規劃書</li>
<li>經費規劃表</li>
<li>公職人員及關係人身分關係揭露表</li>
<li>帶領人資格證明</li>
<li>其他佐證資料</li>
</ul>
<h3>結案核銷</h3>
<ul>
<li>活動結束後，帶領人應先完成樂齡學習網期中及期末成果填報，經縣市政府及總計畫團隊審核確認無誤後，才能向縣市政府辦理結案；未完成填報者不予核發經費。</li>
<li>結案應檢附收支結算表、支用單據（留縣市政府備查）及成果報告。</li>
<li>116 年度說明會資料所列核銷時程為 116 年 12 月 10 日（星期五）前向各縣市政府核結完竣。</li>
</ul>
<h3>計畫書撰寫重點</h3>
<ul>
<li>運作規劃書要寫清楚在地情境與學習需求；聯合提案的兩件規劃書，運作地點及學員不得相同，情境分析宜分別敘寫。</li>
<li>沒有聯合提案卻被審查委員認定內容高度雷同者，雙方計畫皆不予補助。</li>
<li>活動規劃表要寫明每次活動主題、分項活動與時間分配，每次合計 180 分鐘。</li>
<li>16 週活動中，得安排 1 至 2 週貢獻服務活動，例如公益活動、社區關懷或成果展演。</li>
</ul>
<p class="small">出處：{src_link("plan116")}；{src_link("intro")}</p>
<p>補助王也整理了這項補助的申請指南：<a href="https://www.subsidyking.tw/p/900009.html" target="_blank" rel="noopener">補助王申請指南</a>。</p>
</section>

<section id="cases" aria-labelledby="h-cases">
<h2 id="h-cases">各地真實案例</h2>
<p>以下案例整理自教育部樂齡學習網的帶領人訪談、教育部新聞稿與媒體報導，每則都附出處。來源沒有寫明縣市的，標為「來源未載明縣市」。</p>
<div class="filters" role="search">
<label for="f-county">縣市<select id="f-county"><option value="">全部縣市</option>{options(counties)}</select></label>
<label for="f-region">區域<select id="f-region"><option value="">全部區域</option>{options(regions)}</select></label>
<label for="f-topic">學習主題<select id="f-topic"><option value="">全部主題</option>{options(topics)}</select></label>
<label for="f-q">關鍵字<input type="search" id="f-q" placeholder="例如：藺草、太鼓、花蓮"></label>
<button type="button" class="reset" id="f-reset">清除篩選</button>
</div>
<p id="count" aria-live="polite"></p>
<div id="case-list">
{"".join(case_html(c) for c in CASES)}
</div>
<p id="empty" hidden>沒有符合條件的案例，請換個條件或清除篩選。</p>
</section>

<section id="leader" aria-labelledby="h-leader">
<h2 id="h-leader">帶領人培訓與認證指南</h2>
<p>要申請這項補助，帶領人須先取得教育部的合格證明書。依據「教育部推動樂齡學習專業人員培訓要點」（113 年 4 月 30 日修正，114 年 1 月 1 日生效）：</p>
<table>
<tr><th>帶領人的定義</th><td>完成高齡自主學習團體帶領人基礎課程及專業課程培訓，經評核通過，以自主、自助方式召集高齡者組成學習團體，透過團隊運作進行活動帶領及學習輔導者。</td></tr>
<tr><th>培訓時數</th><td>基礎課程及專業課程共 84 小時。附件所列為基礎課程培訓 27 小時；專業課程培訓 27 小時，另有實作 30 小時。</td></tr>
<tr><th>基礎課程內容</th><td>高齡教育政策與帶領人倫理、活躍老化理論與實踐、高齡者的家庭與人際關係、生理老化理論與應用、高齡者感覺與注意的改變與因應、高齡者的社會互動與連結、高齡者的智力發展與學習、高齡者的記憶發展、高齡期的靈性健康（各 3 小時）。</td></tr>
<tr><th>專業課程內容</th><td>自主學習團體的基本理念與內涵、自主學習團體規劃、高齡者的終身學習、高齡者的學習特性與學習需求、團體動力與帶領技巧、資源開發與結合、招生與行銷（各 3 小時），自主學習團體活動設計及規劃書撰寫（6 小時），團體實作（20 小時），實作輔導（10 小時，期初 3、期中 3、期末 4）。</td></tr>
<tr><th>合格證明</th><td>修畢各類課程時數且通過評核者，發給合格證明書；未修畢或未通過評核者，發給研習時數證明，並得累計。本部自辦或委託辦理者，合格證明書由教育部發給。</td></tr>
<tr><th>辦理單位</th><td>教育部自辦，或委託大專校院、教育部所屬終身學習機構、直轄市及縣（市）政府或民間團體辦理。</td></tr>
<tr><th>師資</th><td>曾任或現任大專校院高齡相關專業系所教師，或具有實務工作經驗或相關專業證照者。</td></tr>
<tr><th>時數抵免</th><td>曾受樂齡學習專業人員培訓，或曾修畢高齡相關系所及學位學程者，得就 5 年內修習的相關課程酌予抵免，以該類培訓課程時數的二分之一為上限。</td></tr>
</table>
<h3>取得資格後的提醒</h3>
<ul>
<li>取得證明書後，未於 5 年內申請計畫運作者，原則上不得再申請計畫；例外情形見上方申請資格。</li>
<li>帶領人可留意教育部每年辦理的實施計畫說明會。115 年度說明會分北、中、南三場，吸引 200 多位帶領人及協同帶領人參加。</li>
</ul>
<h3>查詢與報名入口</h3>
<ul>
<li>{src_link("senior")}：最新消息會公告實施計畫、說明會與相關培訓資訊。</li>
<li>{src_link("train")}：培訓要點全文與課程時數規定。</li>
<li>計畫聯絡窗口：國立中正大學成人及繼續教育學系，05-2720411 轉分機 26112、26110（教育部 115 年補助公告所載）。</li>
</ul>
<p class="small">資料查詢年份：2026 年（民國 115 年）。</p>
</section>

<section id="faq" aria-labelledby="h-faq">
<h2 id="h-faq">申請常見問答</h2>
{faq_html}
</section>

<section id="sources" aria-labelledby="h-sources">
<h2 id="h-sources">資料來源</h2>
<ul>
{li_src(["plan116","rev116","intro","moe115","cyc115","kl116","law","train"])}
</ul>
<p class="small">本站內容整理自上述公開資料，最後核對日：2026 年 12 月 28 日。規定可能調整，申請前請以教育部及各縣市政府最新公告為準。</p>
</section>

</main>

<footer><div class="wrap">
<div>維護：仁禾資訊管理</div>
<div class="ad">仁禾資訊管理<br><a href="mailto:tommyliu2009@gmail.com">tommyliu2009@gmail.com</a><br>Line 帳號: tommyliu2009</div>
</div></footer>

<script>
(function(){{
  var list = document.getElementById('case-list');
  var cards = Array.prototype.slice.call(list.querySelectorAll('.case'));
  var fc = document.getElementById('f-county'), fr = document.getElementById('f-region'), ft = document.getElementById('f-topic'), fq = document.getElementById('f-q');
  var count = document.getElementById('count'), empty = document.getElementById('empty');
  function apply(){{
    var q = fq.value.trim().toLowerCase(), n = 0;
    cards.forEach(function(c){{
      var ok = (!fc.value || c.dataset.county === fc.value) && (!fr.value || c.dataset.region === fr.value) && (!ft.value || c.dataset.topic === ft.value) && (!q || c.textContent.toLowerCase().indexOf(q) !== -1);
      c.hidden = !ok; if (ok) n++;
    }});
    count.textContent = '顯示 ' + n + ' 則案例（共 ' + cards.length + ' 則）';
    empty.hidden = n !== 0;
  }}
  [fc, fr, ft].forEach(function(el){{ el.addEventListener('change', apply); }});
  fq.addEventListener('input', apply);
  document.getElementById('f-reset').addEventListener('click', function(){{ fc.value = fr.value = ft.value = ''; fq.value = ''; apply(); }});
  apply();
}})();
</script>
</body>
</html>
'''

open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
open(os.path.join(HERE, "CNAME"), "w").write("web33.subsidyking.tw\n")
open(os.path.join(HERE, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
open(os.path.join(HERE, "sitemap.xml"), "w").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    f"  <url><loc>{SITE}</loc><lastmod>2026-12-28</lastmod></url>\n</urlset>\n")
open(os.path.join(HERE, "favicon.svg"), "w").write(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#0b4f6c"/>'
    '<circle cx="24" cy="24" r="8" fill="#ffd166"/><circle cx="42" cy="26" r="7" fill="#ffffff"/>'
    '<path d="M10 50c2-10 8-15 14-15s12 5 14 15z" fill="#ffd166"/><path d="M32 50c2-8 6-12 10-12s9 4 11 12z" fill="#ffffff"/></svg>\n')
llms = f"""# {NAME}

> {DESC}

- 正式名稱：教育部補助高齡自主學習團體實施計畫（116年度）
- 申請人：取得教育部高齡自主學習團體帶領人合格證明書者，向辦理地點所在縣市政府申請
- 補助額度：每計畫申請及核定補助金額最高為新臺幣8萬元
- 學員：年滿55歲以上；一般地區15人以上，離島或偏遠地區10人以上，以不超過25人為原則
- 課程：16次（4個月），每週1次、每次3小時，共48小時；116年度可運作期間為當年度4月至11月
- 申請時程：由教育部及各縣市政府另行公告。115年度為114年11月1日至11月30日；116年度第一次為115年10月1日至10月31日，第2次徵件為115年12月14日至12月24日
- 帶領人培訓：基礎課程及專業課程共84小時，通過評核發給合格證明書

## 頁面
- [首頁]({SITE})：快速總覽、官方要點、各地案例、帶領人培訓、常見問答

## 主要來源
""" + "\n".join(f"- [{SRC[k][0]}]({SRC[k][1]})" for k in ["plan116", "rev116", "intro", "cyc115", "kl116", "law", "train"]) + "\n\n維護：仁禾資訊管理\n"
open(os.path.join(HERE, "llms.txt"), "w", encoding="utf-8").write(llms)
json.dump({"cases": CASES, "faq": FAQ}, open(os.path.join(HERE, "data.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("built", len(CASES), "cases")
