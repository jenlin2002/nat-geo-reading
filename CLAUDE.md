# nat-geo-reading（國家地理風閱讀課程）

靜態網站（GitHub Pages：jenlin2002.github.io/nat-geo-reading/），國家地理風格的閱讀教材，每週有一般版與簡化版／進階版兩種難度；`points.js`＋`points-glue.js` 接學習點數存摺。

## 登入改成 Cloudflare Access＋Google 帳號（2026-11-04 規劃，程式已做好、等使用者設定後台）

- 使用者選定：學習網站跟股票網站一樣用 Cloudflare 保護（但兩邊完全分開），BRANDEN、MELISSA 用自己的 Google 帳號、家長用自己的 Gmail 登入，不再「選名字＋4 位數 PIN」。
- 6 個 repo 由首頁 repo（jenlin2002.github.io）的 GitHub Actions「部署到 Cloudflare Pages」合成一個網站（Pages 專案 `bmlearn`，網址 **https://bmlearn.pages.dev**，路徑和 GitHub Pages 一樣；2026-11-05 從 learn-6td.pages.dev 改名，舊網址和 jenlin2002.github.io 都轉到這裡，後台步驟在首頁 repo `CLOUDFLARE-SETUP.md` 第七節），`functions/api/me.js` 用 Access 憑證＋`USER_MAP`（Cloudflare 變數，email 不放 repo）回傳登入者名字。
- `points.js`（各站副本內容相同）：在 Cloudflare 網址打開時問 `/api/me`，自動設定 `quizStudentName`、不出現「你是誰？」關卡；第一階段每台裝置第一次只問一次自己的 PIN；第二階段（Code.gs 加 `cfUser_`、Cloudflare 設 `POINTS_SECRET`）點數改走 `/api/points`，不用 PIN。登出會連 Google 登入一起登出。在 jenlin2002.github.io 舊網址一切照舊。
- 後台設定步驟、測試方法、第二階段 Code.gs 改法都在首頁 repo 的 `CLOUDFLARE-SETUP.md`。密碼、金鑰一律使用者自己在 Cloudflare／GitHub／Google 後台輸入。
- 之後新做的頁面照舊用相對路徑；子站寫死的 `https://jenlin2002.github.io/` 部署時會自動改成 `/`。Cloudflare Pages 單檔上限 25 MB、整站 20000 個檔（2026-11-04 約 15300 個），大檔（>24 MB）部署時自動改由 `/api/big` 轉給登入的人（2026-11-05 起；要有 `REPOS_TOKEN`，repo 改 Private 也能讀；金鑰到期要重做，見首頁 repo `CLOUDFLARE-SETUP.md` 第八節）。寫頁面照舊連原本的相對路徑，不用改。
## 使用者與工作方式（學習網站各 repo 共用同一段，2026-10-13）

- 使用者在三個地方用 Claude Code：**家裡電腦、公司電腦**（兩台都有 GitHub Desktop，用它 Pull／Push）、**外出用手機 App（雲端版）**。學習成長網站已經做很久了，不用從頭介紹。
- **不用教 git／GitHub Desktop／PowerShell 的操作。** 改完直接開 PR 合併到 `main`（使用者另一台電腦用 GitHub Desktop Pull 就好），只要回報「改了什麼、合併到哪裡」。
- 一律用**繁體中文**回覆。
- **每次結束前**：把這次做的事、待辦更新到這個 CLAUDE.md，合併到 `main`，下一個地方 Pull 後就接得上。
- 學習網站的 repo（都在 jenlin2002 底下，GitHub Pages 從 `main` 發布）：
  `jenlin2002.github.io`（網站首頁＝成長學習館總入口、點數存摺、B&M 學習 App）、`english-quiz`（英文測驗系統）、
  `daily_life_listening`（美式生活館）、`vocab-king`（圖解單字）、`nat-geo-reading`（國家地理風閱讀）、`exam-bank`（段考題庫）。
  雲端版只讀得到這次有載入的 repo；要改的 repo 沒載入時，直接用 add_repo 加進來。
- 股票（`stock`、`stock-dashboard`）和學習網站分開，學習網站裡不要放股票相關的東西。

## 測驗規則統一以段考題庫為準（2026-10-18 使用者要求）

- **全站（成長學習館各單元）有測驗的地方，作答、送出、計分、訂正方式一律以國中英語段考題庫（exam-bank `sync.js`）為準**，新做的測驗也要照做：
  送出成績（全部作答才送，送出前可改）→ 馬上對答案（綠對紅錯＋正解）→ 有錯題時上方「✏️ 訂正錯誤」（答對的鎖住、錯題清空重答）→「送出訂正」直到全對 → 補送 1 點；
  沒訂正完不能離開這一頁（TEST、家長有「🚪 立即離開」）；試算表每次訂正註明「【第 N 次訂正】」、完成記「【全部訂正完成】補送 1 點」；點數只算第一次；「💾 暫存」＋自動暫存接續作答。
- 各站的做法：段考題庫 `sync.js`；圖解單字 `topic.html`；國家地理閱讀 `fixkit.js`（`points-glue.js` 載入）；英文測驗系統 `eqfix.js`；美式生活館 `lifefix.js`（engine.js、index.html 用）。英文測驗系統、美式生活館是「一題一題做、答完看解說」的形式，使用者選擇保留，只把結果頁改成訂正規則（只重做錯題、直到全對）。
- 這個 repo：克漏字、聽力、閱讀理解三項都改用共用程式 `fixkit.js`（`points-glue.js` 動態載入它，每頁不用改）。（英文測驗系統用 `eqfix.js`、美式生活館用 `lifefix.js`，因為它們是一題一題的形式，規則相同、程式不同。）克漏字答錯的空格後面會標「→ 正解」。
- **克漏字 Word bank 順序全部打亂（2026-12-08 使用者要求）**：原本 71 頁（week1～35 兩種程度＋extra）的字庫順序跟空格順序一樣，照順序就能填完。全部改成打亂：沒有任何字留在原本的題號位置、也沒有相鄰兩題照順序連在一起（固定種子＝檔名，字庫字形保留原樣，例如 mirror 對 mirrors）。`build_ngr.py` 也改成同樣規則，**新做的單元會自動打亂**。只改了 `<strong>Word bank:</strong>` 那一行，`clozeAnswers` 沒動。
- **第 1～10 週＋extra 加上「🏠 回總目錄」按鈕（2026-12-08）**：原本只有一行很淡的「← 返回首頁 Back to Home」（week5 進階版、week9 簡化版連這行都沒有），改成跟第 11 週以後一樣的黃色圓角按鈕（inline style，連 `index.html`）。現在 71 頁左上角都有。
- **第 16～25 週（第四、五階段）補上 YouTube 影片（2026-12-08 家裡電腦）**：在 `#reading` 最上面加 `.video-wrap`，簡化版和進階版用同一支：16 TED-Ed 0yCJMt9Mx9c（AI 怎麼學習）、17 TED-Ed vn3e37VWc0k（絲路）、18 TED-Ed PMerSm2ToFY（星夜的數學）、19 TED-Ed cSKGa_7XJkg（假新聞怎麼散播）、20 Scholastic Mm9LJC_5g2o（農曆新年）、21 National Geographic HrrW3rO51ak（排燈節）、22 The Henry Ford _6Pn4h6eLnk（早期印刷機）、23 TED-Ed yRK_uCMwZPY（蒙娜麗莎）、24 TED-Ed IkRXpFIRUl4（晶片怎麼做）、25 DW News 9Omt0-NxBsg（日本高齡化）。都在本機測試頁用 iframe 嵌入確認能播。找法：在內建瀏覽器的 youtube.com 分頁用 JS fetch `/results?search_query=…&sp=EgIQAQ%253D%253D` 讀 `ytInitialData` 的 `lockupViewModel`（`contentId`、標題），`/oembed?url=…` 取頻道名稱。直接開 `youtube.com/embed/ID` 會顯示「錯誤 153」（沒有來源網頁），要放進網頁的 iframe 才能測。同一天也補了第 26～35 週（第六、七階段）：26 TED-Ed R0JKCYZ8hng（學樂器對大腦的好處）、27 National Geographic mQ94xbXnYu4（奧運歷史）、28 Sprouts RGQCzVgmZrs（貨幣歷史）、29 National Geographic HQTUWK7CM-Y（海洋塑膠）、30 奧地利 UNESCO 委員會 lOzxUVCCSug（世界遺產動畫）、31 TED-Ed rb7TVW77ZCs（疫苗）、32 LearnFree JPA-Drr4iFs（莎士比亞）、33 National Geographic aFkC7Cd9-IE（聖母峰）、34 TED-Ed WJhCa12UTsg（青少年睡眠）、35 TaiwanPlus News UpbnI03NPF8（達悟／南島造舟航向巴丹）。**現在第 1～35 週全部都有影片。**
- **快取**：各頁用 `points-glue.js?v=…` 載入、glue 再用 `fixkit.js?v=…` 載入；改了這兩支要把 v 一起改（32 頁用 sed 換），不然瀏覽器會用舊版（使用者 10-18 看到沒有「訂正錯誤」就是舊版快取）。

- **Android 安裝的 App 裡點測驗分頁沒反應（2026-10-24 修）**：那個 App 的瀏覽器沒有語音引擎（`window.speechSynthesis` 不存在），各頁的分頁按鈕先呼叫 `window.speechSynthesis.cancel()` 就出錯、分頁切不過去。31 頁的 `cancel()` 都改成 `window.speechSynthesis && window.speechSynthesis.cancel()`。**新頁面用到語音一律先判斷有沒有 speechSynthesis。**（英文測驗系統、美式生活館、圖解單字原本就有判斷，用沒有語音的瀏覽器模擬測過分頁都能切。）同時修了電腦版克漏字上方多出一條空的黃色框（`.fk-bar[hidden]` 沒藏起來）。版本號改 `?v=20261024a`。

- **使用者的平板是 HarmonyOS（華為，沒有 Google 語音，2026-10-24）**：`points-glue.js` 開頭加了 ① 把 `speechSynthesis` 的 cancel／speak／pause／resume／getVoices 包一層 try（呼叫出錯就當作沒聲音），② 頁面出錯時畫面上方跳紅框（錯誤訊息＋瀏覽器版本 userAgent＋有沒有語音），請使用者截圖回報；分頁按鈕 1.5 秒後還沒綁好也會跳紅框。版本號 `?v=20261024b`。

## 我的字卡（2026-11-17 使用者要求，手機雲端版）

- 登入者可以把單字／句子存成字卡、自己分類；字卡存在點數存摺同一份 Google 試算表的「字卡」「字卡分類」分頁（每人一份，手機、平板、電腦同步）。後端是 english-quiz-plan `points/Code.gs` 的 `cardlist／cardsave／carddel／cardmove／cardstatus／deckadd／deckrename／deckdel`（用存摺的登入憑證；同一人同一個英文只存一張；答錯再加入時「錯次」+1）。**要重新部署 Apps Script 才能用**，沒部署前按 ☆ 會提示「後端還沒更新」。
- 全站共用前端 `/cards/cards.js`（首頁 repo）：`Cards.btn(card)` 產生「☆」按鈕（點了選分類／新分類存起來，已存的變 ★，可改分類或移除）；`Cards.addWrong([card…])` 把測驗答錯的字自動放進「錯題」。card 欄位：en、zh、pos、ex、exzh、img、audio（網站根目錄開頭的絕對路徑）、src（來源名稱）、url。需要 `points.js`（它開放了 `Points.call／Points.auth／Points.who` 給字卡用，7 份副本一致）。
- 「我的字卡」頁 `/cards/`（首頁 repo；首頁右上角「📇 我的字卡」、App 入口頁都有連結）：分類（新增、改名、刪除→卡片移到未分類）、字卡列表（多選後移動、刪除、標會了／還不會）、🔄 翻卡複習（可只看還不會的）、✏️ 小測驗（看中文選英文＋拼字，照段考題庫規則用 `/cards/fixkit.js`：送出、對答案、訂正、補送 1 點、暫存；答錯的字再加進錯題；點數 label `Cards｜分類名`）、🖨️ 印出（左正面右背面，對摺剪下）。
- 各站接法：圖解單字 `topic.html`（單字卡 ☆、三種測驗答錯自動加入）；英文測驗系統 `vocab/vocab.js`（國中2000字單字卡頁 ☆，會自動載入 points.js）、`grammar2/gquiz.js`（單字區測驗答錯自動加入）、`eqfix.js`（每週測驗的單字題 ☆、答錯自動加入）；國家地理閱讀 `points-glue.js`（Vocabulary 卡 ☆、克漏字答錯自動加入）；美式生活館 `engine.js`、`units.html`（場景單字、你要說的、你會聽到的句子 ☆）。段考題庫沒有接（題型不是單字卡）。
- 這個 repo：`points-glue.js` 的 `vocabCard()`／`addStars()`，版本號 `?v=20261117a`。

## 全站字典（2026-11-18 使用者要求，手機雲端版）

- 各單元的英文（文章、文法講解、對話、投影片、單字卡、測驗解答）都能查字典：電腦**點兩下**英文字、手機平板**長按**（選取 1～3 個英文字會出現「🔍 查字典」按鈕）→ 小框顯示中文意思、程度（國中／高中）、原形（went→go、bears→bear）、🔊 發音（瀏覽器語音，沒有語音的裝置不會出錯）、☆ 存字卡、劍橋／Yahoo 外部字典、📖 字典頁、✏️ 自己加字卡（外部字典查到的意思可以貼上、改好再存成字卡）。
- **測驗還沒送出成績時不能查**（跳出「🔒 測驗還沒送出成績，先不能查字典喔！」）；送出後看解答、訂正中可以查（一題一題的英文測驗系統、美式生活館是「這一題還沒送出」不能查）。判斷寫在 `/dict/dict.js` 的 `blocked()`：段考題庫 `#examSubmitBtn`＋body `exam-locked`／`.q.fixing`、文法與單字測驗 `[data-act="submit"]`、每週測驗 `#nextBtn` 的 `data-fk-stage="pick"`、圖解單字 `#go`「送出成績」、fixkit 的 `kit.status==='open'`＋`kit.box`、美式生活館 `.qtop` 那一題的 `button.next` 還沒啟用。**新做的測驗**：照這些既有寫法就會自動擋；不一樣的寫法用 `(window.DictGuard = window.DictGuard || []).push(el => 要擋就回 true)`。不想被查的區塊加 `data-dict-off`。
- 字典資料 `/dict/data/a.json～z.json`（首頁 repo，約 3.6 萬個常用字＋2.8 萬個變化形，共 2.7 MB，查哪個字母才下載那一份）、`zh.json`（中文查英文用）；由首頁 repo `tools/dict/build_dict.py` 從 ECDICT（MIT 授權，`dict/data/LICENSE-ECDICT.txt`）產生，中文用 OpenCC s2twp 轉台灣繁體。
- 字典頁 `/dict/`（首頁右上角「🔍 查字典」、App 入口、我的字卡頁上方都有連結）：輸入英文（列出開頭相同的字）或中文（列出意思裡有這個詞的字）查；「🕘 查詢紀錄」（`/dict/#hist`）看自己查過哪些字、查了幾次，可排序、存字卡、刪除。
- 查詢紀錄：先存這台裝置（localStorage `dictHist:<登入者>`），有登入憑證時批次送到存摺試算表「查詢紀錄」分頁（Code.gs `dictlog／dictlist／dictdel`，`dictQ:<登入者>` 是還沒送出的佇列）。**要重新部署 Apps Script 才會同步到雲端**，沒部署前只記在各裝置。
- 載入方式：`points.js` 會自動載入 `/dict/dict.js?v=20261118a`（7 份副本一致；也開放了 `Points.tokenOf`）；沒載入 points.js 的頁面（文法講解、各種投影片、目錄頁）直接在 `</body>` 前加 `<script src="/dict/dict.js?v=20261118a" defer></script>`。查字典不會跳出登入關卡，按 ☆ 存字卡時才載入 points.js／cards.js。改 dict.js 要把 v 一起改。
- 這個 repo：`fixkit.js` 的 kit 多存 `box`（字典判斷還沒送出的那一份），`points-glue.js`、`fixkit.js` 版本號改 `?v=20261118a`（32 頁一起改）。文章可以查，克漏字／聽力／閱讀理解送出前不能查。

## 連續學習紅利＋稱讚畫面（2026-10-18）

- 送出測驗後跳出稱讚卡（得幾點、連續第幾天、還差幾點到 100 點）；每跨過 100 點跳出大的恭喜兌換畫面。
- 連續學習紅利：第 2 天 +2、第 3、4 天 +3、第 5 天起每天 +4（2026-10-18 使用者改），中斷就重算；不算在每天 50 點上限內；存摺分頁記成類型「紅利」。
- **答對率計分（2026-10-18）**：答對 1 題得幾點看答對率（第三版，2026-10-18 使用者定）：低於 30% 0.25、30～50% 0.5、50～60% 0.8、60～70% 1、70～90% 1.2、90% 以上 1.5、全對 2，四捨五入成整數（80～90% 使用者沒另外寫，同 7～8 成）；後端 `Code.gs` 的 `CONFIG.RATE_TIERS`，要重新部署 Apps Script 才生效。
- **段考訂正完成補送 1 點（2026-10-18）**：段考題庫錯題全部訂正完成後 `Points.earn({kind:'fix-bonus'})`，後端 `fixBonus_()` 記一筆類型「訂正獎勵」+`CONFIG.FIX_BONUS`（1）點，同一份考卷每天一次、不算每天上限與連續天數；要重新部署 Apps Script 才生效（舊版後端會當成一般賺點、全對每題 2 點＝給 2 點）。
- 程式在 `points.js`（7 份副本內容一致，主檔在 english-quiz-plan `points/points.js`）與後端 `Code.gs`（`CONFIG.STREAK_BONUS`）。
- **要先更新 Apps Script 後端（貼新版 Code.gs → 部署新版本）紅利才會開始算**，步驟在 english-quiz-plan `points/README-點數存摺.md` 最後一節。

## 第四、五階段：時事、歷史、藝術、科技、文化、宗教（2026-11-29 手機雲端版）

- 使用者：「把閱讀繼續擴展延伸，包含時事、歷史、藝術、科技等議題」「文化、宗教都可以」。新增第 16～25 週，每週簡化版 A2–B1（`weekNN-slug-easy.html`）＋進階版 US 6–8（`weekNN-slug.html`），共 20 頁；目錄 `index.html` 新增「第四階段」「第五階段」兩區（放在延伸補充單元前面），副標改成涵蓋各類議題。
  - 第四階段：16 科技 人工智慧怎麼學習、17 歷史 絲路、18 藝術 梵谷〈星夜〉、19 時事 假新聞與媒體素養、20 文化 亞洲的農曆新年（臺灣、韓國、越南）。
  - 第五階段：21 宗教 世界各地的光明節慶（排燈節、光明節、聖誕節、衛塞節、元宵）、22 歷史 印刷術（畢昇、直指、古騰堡）、23 藝術 蒙娜麗莎、24 科技 臺灣半導體、25 時事 高齡化社會。
- 產生程式 `tools/ngr_gen/build_ngr.py w16 …`：以 `week15-renewable-energy-easy.html` 為版型，換掉標題、文章 `sentences`、`vocab`、克漏字（資料用 `[[答案]]` 標空格，字庫顯示的是答案的實際形式、順序打亂）、`listeningQs`、`compQs`（資料裡正解放第一個，產生時用固定種子打亂）。每週資料 `tools/ngr_gen/ngr_wNN.py`（`TOPIC`：week、slug、tag、cat、card_title、card_desc、easy／adv）。程式會檢查：每個單字有出現在文章、每題 4 個選項不重複、各 10／4／4 題、克漏字 10 格。
  - 新頁面**沒有放 YouTube 影片和插圖**（雲端版沒辦法確認影片能不能嵌入；舊週次的影片也是人工挑的）。之後在電腦上找到合適影片，可以在產生的頁面 `#reading` 最上面加回 `.video-wrap`。
  - 文章、題目都是自編；事實（年代、數字）挑廣為接受的說法，比較不確定的用 is said to／estimated／around（例如梵谷生前「據說只賣出一幅」、臺灣約 2025 年進入超高齡社會、臺灣生產全球大多數最先進晶片）。宗教單元只做客觀介紹、強調互相尊重。
- 驗證：20 頁在 127.0.0.1（暫時用測試帳號名稱 TEST、擋掉所有外部連線，所以沒有寫進試算表、沒有記點）用正解作答：克漏字 10/10、聽力 4/4、閱讀理解 4/4，沒有 JS 錯誤；手機寬度沒有超出；目錄 51 個連結都打得開。**語音是瀏覽器內建朗讀（和舊週次一樣），沒有人工聽過內容。**
- 首頁 repo 的學習進度對照表（`tools/progress/build_catalog.py`）已重跑，閱讀區多了第 16～25 週。

## 第六階段：音樂、運動、經濟、環保、世界遺產（2026-11-29 手機雲端版，使用者：「繼續做第六階段」）

- 第 26～30 週，做法同第四、五階段（`tools/ngr_gen/ngr_w26.py`～`ngr_w30.py` → `build_ngr.py w26 … w30`）：26 音樂 音樂與大腦（多巴胺、失智症與歌曲記憶、「莫札特效應」站不住腳）、27 運動 奧運（古代奧林匹亞、顧拜旦 1896 復興、1900 女性參賽、帕運、杯葛與禁藥）、28 經濟 金錢的故事（以物易物、貝殼、呂底亞錢幣、宋朝交子、法定貨幣、加密貨幣、通膨）、29 環保 塑膠與臺灣回收（微塑膠、垃圾不落地、垃圾車音樂、專用垃圾袋、限用吸管）、30 世界遺產（1972 公約、亞斯文水壩搶救神殿、威尼斯 2024 入城費、大堡礁白化、臺灣的世界遺產潛力點）。
- `index.html` 新增「第六階段」一區，副標再加上音樂、運動、經濟與環保。10 頁驗證方式同上（克漏字 10/10、聽力 4/4、閱讀理解 4/4、沒有 JS 錯誤、手機寬度不超出），目錄 61 個連結都打得開。首頁 repo 的學習進度對照表已重跑。
- 之後要再擴充：照同樣格式寫 `ngr_wNN.py`，跑 `build_ngr.py`，在 `index.html` 加一區，再到首頁 repo 重跑 `tools/progress/build_catalog.py`（要有 textbook-review 的 clone，不然那 80 項會被當成刪除）。

## 第七階段：醫學、文學、地理探險、健康、臺灣原住民族（2026-11-29 手機雲端版，使用者：「繼續做第七階段」）

- 第 31～35 週，做法同上（`ngr_w31.py`～`ngr_w35.py` → `build_ngr.py`）：31 醫學 疫苗與免疫系統（抗體與記憶細胞、詹納與牛痘、1980 天花根除、群體免疫、mRNA）、32 文學 莎士比亞（環球劇場、悲劇與喜劇、他最早寫下的字詞，並提醒有些字可能早就在口語中出現、第一對開本）、33 地理探險 聖母峰（8,849 公尺、死亡地帶、高度適應、希拉里與丹增、雪巴人、2019 排隊、垃圾）、34 健康 青少年睡眠（8～10 小時、青春期生理時鐘延後、褪黑激素、記憶鞏固、螢幕藍光、延後上學時間）、35 文化 臺灣原住民族與南島語族（16 族、約 2.5% 人口、Out of Taiwan 假說、航海、同化政策與權利運動、8 月 1 日原住民族日、族語復振）。
- `index.html` 新增「第七階段」一區，副標加上醫學與文學。10 頁驗證同上（全對、沒有 JS 錯誤、手機寬度不超出），目錄 71 個連結都打得開。首頁 repo 的學習進度對照表已重跑。

## 全站測驗改成「確認交卷 → 訂正 → 送出成績」（2026-12-16，使用者：「剩下的也改」）

- 繼 gquiz.js（單字、文法、聽力、寫作造句、看影片）之後，其他測驗程式也改成和單字配對一樣：**交卷只對答案（不記點、不送試算表）→ 訂正到全對（每次訂正不另送試算表）→ 按「📤 送出成績」才 `Points.earn` 第一次的分數、寫試算表第一次的作答，有訂正再補送 1 點**（fix-bonus＋試算表「【全部訂正完成】補送 1 點」，延後 2.5 秒送）。交卷後到送出成績前不能離開這一頁（TEST／PARENT 的「🚪 立即離開」照舊）。第一次就全對也要按「送出成績」。
- 各程式：國家地理閱讀＋我的字卡小測驗 `fixkit.js`（兩份一樣，kit.status 多 `ready`／`sent`，按鈕「✅ 確認交卷」，訂正列出現「📤 送出成績」）；美式生活館 `lifefix.js`（一題一題做完的成績畫面出現「📤 送出成績」，`f.ready`／`f.sent`／`f.send()`）；圖解單字 `topic.html`（`z.status` 多 `ready`／`done`，`#go` 依序是「✅ 確認交卷」「送出訂正」「📤 送出成績」）；每週測驗 `eqfix.js`（第一、二、三期，頁面的 `syncResult` 第一輪先存起來，成績頁「📤 送出成績」才呼叫）；贏家重新練習 `school/winner/exam.js`（phase 多 `ready`）。段考題庫 `sync.js` 原本就是這樣，沒改。
- 字典：圖解單字的「測驗還沒交卷不能查」規則改成看 `#go` 文字是「✅ 確認交卷／送出訂正／送出成績（舊頁面）」（首頁 repo `dict/dict.js`；topic.html 載 `dict.js?v=20261216a`）。
- 版本：`fixkit.js?v=20261216a`（國家地理 `points-glue.js?v=20261216a`，72 頁；首頁 `cards/index.html`）、`lifefix.js?v=20261216a`（47 頁）、`eqfix.js?v=20261216a`（54 頁）、`exam.js`／`exam.css?v=20261216a`（贏家 4 頁＋`tools/winner/build_exam.py`）。
- 測試（127.0.0.1、假名字 ZZTEST、`Points.earn` 換成記錄函式、擋掉試算表）：國家地理第 1 週閱讀理解、美式生活館速食點餐聽力測驗（全對、答錯 3 題兩種）、圖解單字 home-4 拼字、第二期 W3 和第一期第 1 週文法測驗、贏家自然週考 10：交卷時都沒有記點、沒送試算表；訂正到全對才出現送出成績；送出後點數＝第一次分數＋補 1 點、試算表兩筆；送出前離開會跳確認、送出後不會。我的字卡小測驗用同一支 fixkit，沒有另外跑。真的後端沒測。
- 這個 repo：`fixkit.js`、`points-glue.js`（交卷後的提示文字改成「已交卷…記得按送出成績」）。
