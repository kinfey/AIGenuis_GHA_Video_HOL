"""Build aligned, three-language workshop documents from reviewed teaching copy."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/kinfey/AIGenuis_GHA_Video_HOL"
PAGES = "https://kinfey.github.io/AIGenuis_GHA_Video_HOL/"
FOLDERS = ["01-mission-control", "02-first-launch", "03-science-engine", "04-cinematic-mission", "05-space-life-2046"]
MINUTES = [10, 8, 17, 15, 10]
PROJECTS = [None, "baseline", "science", "cinematic", "future"]
FILES = {"en": "README.md", "zh-CN": "README.zh-CN.md", "zh-TW": "README.zh-TW.md"}
COPY = {
 "zh-TW": {
  "name": "繁體中文", "title": "MOONSHOT：用 GitHub Copilot App 組建 AI 影片製作團隊",
  "tagline": "從一個 Prompt，到一個可重製、可解釋、可交付的多媒體應用。",
  "intro": "你是 Moonshot 影片工作室的製片。導演、科學編輯、動態設計師、配音師與品質把關者，今天由你與 Copilot 一起協作。目標不是學會每一行程式，而是把想法變成能驗收的作品。",
  "titles": ["任務控制室：準備工作", "第一次發射：一個 Prompt", "讓科學上船：三語影片引擎", "電影感任務：借鑑 NASA", "2046：太空生活腦洞"],
  "roles": ["製片／環境管理", "導演／模型協作", "科學編輯／工程師／配音", "美術指導／音樂／剪輯", "編劇／總驗收"],
  "goal": "任務目標", "steps": "逐步操作", "prompt": "貼到 Copilot App 的 Prompt",
  "check": "驗收清單", "trouble": "卡關時", "shot": "關鍵步驟截圖",
  "shotnote": "下圖是本工作坊實際產物與檢查頁的瀏覽器截圖，不是模擬的 Copilot App 介面。App 的按鈕位置會隨版本變動；以官方入門文件與本機介面為準。",
  "outputs": "可播放交付物", "next": "下一個實驗", "home": "返回總覽",
  "time": "分鐘", "browse": "直接開啟示範，不需要本機工具",
  "setup": """## 開課前與一小時界線

正式五站共 **60 分鐘（10＋8＋17＋15＋10）**。第 1 站包含安裝／檢查；慢速網路、首次下載作業系統套件或帳號審批不能保證十分鐘完成。講師應提供已下載的安裝程式及本倉庫壓縮檔；未就緒者在第 10 分鐘切換「觀摩預製成品」，不要把安裝等待藏到課外。

**需要**：GitHub 帳號、可用 Copilot 方案或已核准模型供應商、Gemini 4 Neon 權限、Git、Python 3.11+、Node.js 22.19+、ffmpeg/ffprobe、Chrome/Chromium、網路與約 2 GB 可用空間。App、CLI/SDK 可能需要各自確認 GitHub 登入；Microsoft 365 帳號不是影片實驗的前提。SDK 模型呼叫會消耗方案額度，配額與供應情況依帳號而異。

**所有學員操作都在 GitHub Copilot App**：開啟倉庫／資料夾、選擇模型、貼 Prompt、檢視檔案、允許經審查的命令、在內建瀏覽器播放。以下命令是讓 App 的代理執行的透明配方，不要求另開外部終端。Python/ffmpeg/Hyperframes 是 App 使用的本機工具，不是 App 內建的影片模型。
""",
  "overview": """## 交付與能力邊界

- 四種剪輯 × 三種語言：12 支 30 秒、540×960、24 fps 的 MP4，含真正 EdgeTTS 語音、燒錄字幕，以及 SRT/VTT。
- 可編輯分鏡 JSON、Gemini SDK 真實草稿、原創插畫程式動畫、原創程序配樂、檢查報告與三語簡報。
- Gemini 4 Neon 在本實驗擔任規劃／程式／分鏡模型；沒有把「回覆程式碼」假稱為原生文字生成影片。App 能執行工具，才會得到 MP4。
- 參考影片是 **Artemis II 繞月而非登月**；本實驗是虛構登月，數天縮成 30 秒、距離非比例。真空不傳聲，旁白與音樂是非場景音。
- NASA 影片僅供連結參考；不下載其配樂、不逐鏡複製，不使用 NASA 標誌，不代表 NASA 背書。第三方音樂不能因出現在 NASA 頻道就視為公有領域。
""",
  "labs": [
   {
    "objective": "建立可用的影片工作區，認識 App 與模型／本機工具的分工，完成環境檢查。",
    "body": """1. **0–2 分鐘｜登入與工作區。** 從 [官方下載頁](https://github.com/features/ai/github-app) 安裝 GitHub Copilot App，開啟並選 **Sign in to GitHub**。完成瀏覽器授權，不把 Token 貼進聊天。已安裝者直接進入下一步。
2. **2–4 分鐘｜連接素材。** 在側欄新增工作階段，選 **Add GitHub repository** 取得本倉庫，或選 **Open local folder** 開啟下載後解壓的資料夾。從倉庫根目錄開始，不能只開 `labs/01-mission-control`。
3. **4–7 分鐘｜讓製作助理盤點。** 貼下方 Prompt。先讀取命令，再批准安裝。macOS 可用 Homebrew，Windows 可用 winget，Linux 可用系統套件管理器；App 必須依偵測到的系統提出方案，不能直接把 macOS 命令貼到 Windows。
4. **7–9 分鐘｜安裝專案依賴。** 讓 App 執行下方配方。Windows 的 Python 請用 `py -3`，虛擬環境直呼 `.venv\\Scripts\\python.exe`；macOS/Linux 用 `.venv/bin/python`。不需要啟用 shell 的虛擬環境。npm 與 PyPI 已配置 Microsoft 套件代理來源。
5. **9–10 分鐘｜認識團隊控制台。** 辨認聊天區、模型選擇器、權限確認、檔案／變更檢視及內建瀏覽器。用 `node engine/director.mjs --list` 確認 `gemini-4-neon`；沒有權限時明確記錄，改觀摩預製片，不能偷偷換模型卻沿用 Gemini 標籤。

```bash
npm ci
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python engine/doctor.py
node engine/director.mjs --list
```

不要讓代理直接自動批准整台電腦的所有操作。下載依賴會連線套件服務，SDK 會送出公開分鏡文字，EdgeTTS 會送出旁白文字；不要輸入私人素材、密鑰或未授權聲音。
""",
    "prompt": "你是我們影片工作室的製作助理。請先唯讀檢查目前系統、Python、Node.js、Git、ffmpeg/ffprobe、Chrome 與 Copilot CLI，再提出最少安裝方案。從專案根目錄使用 .npmrc 和 requirements.txt 的 Microsoft 套件源，建立 .venv 並安裝依賴。系統安裝與網路傳輸前先說明，不要顯示憑證。執行 doctor 與 SDK 模型清單，回報 Gemini 4 Neon 是否真的可用；不要假裝通過。",
    "checks": ["doctor 所有本機項目為 true，或清楚標示觀摩模式。", "找得到模型選擇器、檔案、權限確認與瀏覽器。", "團隊知道：人負責目標與驗收，模型規劃，工具執行。"],
    "troubles": "找不到 ffmpeg：先重新啟動 App 以載入 PATH。npm 404：確認 registry 結尾為 `/npm/`；PyPI 是 `/pypi/simple`。SDK 未登入：在 App 檢查 GitHub 登入，並讓代理確認 CLI/SDK 的登入狀態。十分鐘仍未就緒就改用網站成品。",
   },
   {
    "objective": "保留第一次低約束嘗試，判斷模型到底交付了影片、程式碼，還是只給出文字。",
    "body": """1. **0–1 分鐘｜選導演。** 在 App 的模型選擇器選 **Gemini 4 Neon**；有些帳號需先開啟模型權限。找不到時停止本次模型呼叫，保留原因。
2. **1–3 分鐘｜只給創意。** 逐字貼下方原始 Prompt，不先加入科學、字幕或音樂限制。觀察回覆：模型可能產生程式碼、建議或可執行計畫；只有實際存在且能播放的 MP4 才算影片。
3. **3–5 分鐘｜讓第一版落地。** 若模型沒有執行，追問：「請在本專案實際製作 MP4，不要只給程式碼；允許使用本機程式動畫，儲存到 work/first-attempt，不要聲稱是原生影片模型。」若時間不足，讓 App 執行下方確定性基準配方；網站的 baseline 是此配方產物，不冒充原始 Prompt 的原生生成結果。
4. **5–7 分鐘｜留證據。** 在 App 內開啟輸出影片，檢查 30 秒、9:16、第一人稱舷窗視角。保留實際回覆與模型名稱；用「觀察／假設／待查證」三欄記下聲音、飛行時間、軌道、登月問題。
5. **7–8 分鐘｜導演評片。** 比較第一版與 science 預製片。提出下一版製作需求：可信科普、旁白、字幕、三語、可重製。不是只說「更好看」。

```bash
.venv/bin/python engine/render.py --project baseline --lang zh-TW
```

英文或簡中學員將 `--lang` 換成 `en` 或 `zh-CN`。第一次原始 Prompt 依要求保留原文；本頁其餘指示與後續改寫 Prompt 已本地化。
""",
    "prompt": "生成一個火箭發射登月的 30 秒視頻，用第一視覺的方式構建一個火箭登月過程的動畫版本9: 16視頻",
    "checks": ["能指出 MP4 的真實路徑，而非只看聊天裡的成功描述。", "確實是 30 秒、9:16、第一人稱；保留生成方式標籤。", "列出至少兩個要修正的科學／敘事問題。"],
    "troubles": "沒有影片輸出：要求代理實際執行渲染並用 ffprobe 驗證。模型不可用或等待超過兩分鐘：播放 baseline 預製版，將此次嘗試註記為未完成，不捏造模型生成紀錄。",
   },
   {
    "objective": "把臨時影片變成可重製引擎：分鏡 → 科學審稿 → 語音 → 動態畫面 → 三語輸出。",
    "body": """1. **0–3 分鐘｜科學編輯開工。** 貼下方 Prompt，開啟 `content/plans/science.*.json`。每支六鏡、每鏡五秒。核對動量守恆、橫向入軌、熄火滑行、384,400 km、真空不傳聲、月球重力約 1/6；來源見總覽。月球表面不是零重力。
2. **3–6 分鐘｜SDK 是製作協調層。** 讓 App 執行 `npm run plan -- --project science --lang zh-TW`。打開 `work/plans/` 的草稿與 provenance，逐句審稿。SDK 不直接生成影像，它把模型變成程式可調用的分鏡編輯。沒有工具權限的 SDK 草稿工作階段不能擅自操作電腦。
3. **6–9 分鐘｜檢視製作管線。** 開啟 `engine/director.mjs`、`render.py`、`player.js`。指出 JSON 如何進入 HTML Canvas、Hyperframes 如何依時間 seek、EdgeTTS 如何逐鏡配音、FFmpeg 如何補齊每鏡五秒與混音。不需要逐行閱讀。字幕使用同一份 narration，避免翻譯與聲音不一致。
4. **9–14 分鐘｜製作並本地化。** 先執行下方單語命令，再產生三語；簡中 Xiaoxiao、繁中 HsiaoChen、英文 Aria。若要使用新草稿，先審完，再執行 `--plan work/plans/science.zh-TW.json`。此命令只渲染該草稿語言；其餘語言需分別生成和審稿。
5. **14–17 分鐘｜品質工程師驗收。** 逐語播放開頭與結尾；檢查中文缺字、字幕安全區、旁白被切斷、英語過長。執行 `npm run check`，查閱每支影片同名 JSON 的真實引擎與音軌來源。若三語全量超時，單語現做加三語預製片驗收仍可完成學習任務，但應標記哪些沒有現場重製。

```bash
.venv/bin/python engine/render.py --project science --lang zh-TW
.venv/bin/python engine/render.py --project science --lang all
```

**架構責任**：App 是人的工作台；SDK 是可重複的模型編排；Gemini 負責分鏡／程式協作；Hyperframes 負責畫面；EdgeTTS 負責合成語音；FFmpeg 負責時長、編碼與混音。請勿把免費網路語音端點當作有 SLA 的正式商業服務。
""",
    "prompt": "你是科學編輯與影片工程師。請使用現有 Hyperframes + EdgeTTS + GitHub Copilot SDK 引擎，審查 science 三語分鏡。六鏡各五秒，加入可信天文科普、匹配旁白與字幕，保留時間壓縮和非比例標示。先列科學審查結果，再透過 SDK 用 gemini-4-neon 生成一份繁中草稿，審核後渲染。不得把 Artemis II 寫成登月，不得把軌道或月面說成沒有重力。實際產生三語 MP4、SRT、VTT 與來源 metadata。",
    "checks": ["三語影片各 30 秒、540×960，含 H.264 畫面與 AAC 語音。", "字幕跟旁白同源；三語字符正確、內容等價。", "能解釋六個科學觀念與六個元件的責任。"],
    "troubles": "EdgeTTS 403：確認使用 requirements.txt 中已驗證的 7.4.2，檢查網路，不繞過服務權限；仍失敗就用預製片並記錄。旁白過長會明確失敗，縮短文字再做，不截句、不塞靜音假裝完成。中文字變方框：確認 engine/assets 的 Noto 子集字型存在。",
   },
   {
    "objective": "做有節奏與音樂的原創登月短片，學會把參考影片拆成可操作的美術語言。",
    "body": """1. **0–3 分鐘｜看懂參考。** 在 App 內建瀏覽器開啟 [NASA 參考片](https://www.youtube.com/watch?v=Ke6XX8FHOHM)。其標題是 *Artemis II to the Moon: Launch to Splashdown (NASA Mission Animation)*；它呈現繞月與返航，不是登月。若無法播放，僅根據已核對標題與官方任務資料討論，不能聲稱看過鏡頭或聽過配樂。
2. **3–5 分鐘｜建立風格簡報。** 由學員觀看後填：時間碼、鏡頭尺度、任務章節、字幕留白、音樂強弱。只能記錄實際觀察。接著選用本工作坊的「任務章節／冷色 HUD／安靜滑行／抵達留白」作為獨立創作方向，不宣稱精確還原 NASA 原片。
3. **5–8 分鐘｜明確權利與範圍。** 貼下方 Prompt。保留「虛構登月」與「非 NASA 官方」標籤。配樂由 `engine/render.py::score` 以正弦波、和弦與琶音自行合成，不下載 NASA 音軌，不複製其旋律。若改用外部音樂，先記錄作品、作者、授權及來源，未授權不得發佈。
4. **8–12 分鐘｜重新製作。** 先讓 SDK 生成 cinematic 草稿並審稿；再執行下方三語配方。電影版在 10–15 秒降低原創配樂音量，旁白保持清晰；這是敘事配樂，不是宇宙中的聲音。檢視旁白與配樂的混音圖，不用全片最大音量。
5. **12–15 分鐘｜A/B 評片。** 在同一語言依序播放 science 與 cinematic。從章節、節奏、鏡頭、文字、音樂五項說出具體差異，而不是給「更有感覺」的空泛評語。保存 style brief，記錄參考片是否真的看過。

```bash
npm run plan -- --project cinematic --lang zh-TW
.venv/bin/python engine/render.py --project cinematic --lang all
```

**已確認與未確認**：製作本倉庫時已核對 NASA oEmbed 標題與作者及官方媒體規範；未聲稱完成原片逐鏡或聽覺分析。本倉庫沒有其影像或音訊副本。
""",
    "prompt": "參考 NASA https://www.youtube.com/watch?v=Ke6XX8FHOHM 的任務動畫方向，使用 Gemini 4 Neon + Hyperframes + EdgeTTS + GitHub Copilot SDK 重新製作三語 9:16 假想登月影片。先確認能否實際觀看並聆聽；不能就明說，不要編造分析。將可觀察的章節、節奏、鏡頭、留白轉成獨立的 style brief，別逐鏡複製。使用本專案原創配樂，不能擷取或複製原片音樂。Artemis II 是繞月，不是登月。輸出三語影片及音樂來源。",
    "checks": ["沒有 NASA 原片音軌、畫面、標誌或誤導背書。", "三語電影版都有原創配樂，旁白仍清楚。", "style brief 區分實際觀察、已確認資料及原創設計。"],
    "troubles": "YouTube 不可用：只使用標題、官方任務資料與本專案獨立風格，不假裝看過。音樂蓋過旁白：降低 score 混音增益後重製；不可只提高總音量。渲染等候時用 A/B 預製片做評片。",
   },
   {
    "objective": "用同一引擎講述 2046 年的幽默太空日常，保留科學約束並完成總交付。",
    "body": """1. **0–2 分鐘｜編劇室開門。** 以 2026 年為故事基準，二十年後是 **2046**。貼下方 Prompt，把目標觀眾設定為一般家庭，採用「咖啡不准逃跑」的生活喜劇，而非技術預言。
2. **2–4 分鐘｜標記事實與想像。** 開啟 `content/plans/future.*.json`：月面低重力仍會落地；軌道站的微重力是另一個場景。地月光程約 1.3 秒是單程、不含網路處理；基地、溫室和生活方式是假想。不要說二十年後必然實現。
3. **4–7 分鐘｜完成最後一片。** 讓 SDK 生成 future 草稿、審稿，再渲染你選的語言。三語成品可直接比較；時間允許再現場重製全部語言。回看旁白、低重力跳躍與太空咖啡的場景切換。
4. **7–9 分鐘｜製片人交付。** 執行 `npm run check`；確認 12 支 MP4、字幕、分鏡、來源與簡報連結可開啟。開啟網站，檢查手機直式畫面與語言切換。若是個人分支作品，應另存，不覆寫課程示範。
5. **9–10 分鐘｜一句話回顧。** 每隊說明：「我們不只叫模型做影片，而是建立了＿＿可驗收的製作流程。」給作品一個標題，並列一個仍需真人審核的風險。將勾選進度清單保存於瀏覽器；它是本機紀錄，不會上傳。

```bash
npm run plan -- --project future --lang zh-TW
.venv/bin/python engine/render.py --project future --lang zh-TW
npm run check
```

課後延伸（不計入 60 分鐘）：加入真實授權素材、改寫場景、替換聲音供應商、以 CI 批次渲染。不能把這些延伸列為一小時必做要求。
""",
    "prompt": "你是科幻喜劇編劇。以 2026 年為起點，為 2046 年太空生活製作 30 秒 9:16 三語短片，使用現有 Gemini 4 Neon + Hyperframes + EdgeTTS + GitHub Copilot SDK 流程。六鏡各五秒，包含密封咖啡、月球跳躍、溫室、地月通話延遲與地球晚安。明確區分軌道微重力與月面低重力，將假想技術標成科幻，旁白與字幕同源，音樂使用原創。真正輸出影片並檢查，不只寫企劃。",
    "checks": ["2046 被標記為科幻，不是未來保證。", "觀眾能分清月球低重力與軌道微重力。", "五站學習成果、三語素材與總交付清單都能開啟。"],
    "troubles": "故事塞不進 30 秒：縮成一個笑點、六個短句，不延長鏡頭掩蓋問題。科學與幽默衝突時，保留笑點但標記幻想；不要犧牲基本科學事實。",
   },
  ]
 },
 "zh-CN": {
  "name": "简体中文", "title": "MOONSHOT：用 GitHub Copilot App 组建 AI 视频制作团队",
  "tagline": "从一个 Prompt，到一个可复现、可解释、可交付的多媒体应用。",
  "intro": "你是 Moonshot 视频工作室的制片。导演、科学编辑、动效设计师、配音师与质检员，今天由你和 Copilot 一起协作。目标不是学会每行代码，而是把想法变成能验收的作品。",
  "titles": ["任务控制室：准备工作", "第一次发射：一个 Prompt", "让科学上船：三语视频引擎", "电影感任务：借鉴 NASA", "2046：太空生活脑洞"],
  "roles": ["制片／环境管理", "导演／模型协作", "科学编辑／工程师／配音", "美术指导／音乐／剪辑", "编剧／总验收"],
  "goal": "任务目标", "steps": "逐步操作", "prompt": "粘贴到 Copilot App 的 Prompt",
  "check": "验收清单", "trouble": "遇到问题", "shot": "关键步骤截图",
  "shotnote": "下图是本工作坊真实产物与检查页的浏览器截图，不是模拟的 Copilot App 界面。App 按钮位置随版本变化；以官方入门文档和本机界面为准。",
  "outputs": "可播放交付物", "next": "下一个实验", "home": "返回总览", "time": "分钟",
  "browse": "直接打开示范，不需要本机工具",
  "setup": """## 开课前与一小时边界

五站合计 **60 分钟（10＋8＋17＋15＋10）**。第 1 站包含安装与检查；首次下载系统工具、慢速网络或账号审批无法保证十分钟完成。讲师应准备已下载的安装程序及仓库压缩包；未就绪者在第 10 分钟切换“观摩预制成品”，不把安装等待偷偷移到课外。

**需要**：GitHub 账号、可用 Copilot 方案或已批准模型供应商、Gemini 4 Neon 权限、Git、Python 3.11+、Node.js 22.19+、ffmpeg/ffprobe、Chrome/Chromium、网络及约 2 GB 空间。App 与 CLI/SDK 可能需要分别确认 GitHub 登录；Microsoft 365 不是视频实验的前提。模型调用消耗方案额度，可用性因账号而异。

**学员全程使用 GitHub Copilot App**：打开仓库／文件夹、选模型、贴 Prompt、检查文件、批准经审查的命令、在内置浏览器播放。文中的命令交给 App 代理执行，不要求另开外部终端。Python、ffmpeg 和 Hyperframes 是本机工具，不是 App 内置视频模型。
""",
  "overview": """## 交付与能力边界

- 四种剪辑 × 三种语言：12 支 30 秒、540×960、24 fps MP4，含真实 EdgeTTS 语音、烧录字幕及 SRT/VTT。
- 可编辑分镜、真实 Gemini SDK 草稿、原创程序插画动画、原创程序配乐、检查报告与三语课件。
- Gemini 4 Neon 负责规划、代码和分镜；不能将“返回代码”称为原生文生视频。必须实际执行工具才能交付 MP4。
- 参考片是 **Artemis II 绕月而非登月**。本实验为虚构登月，数天压缩为 30 秒，距离不按比例。真空不传声，旁白和音乐是非场景音。
- NASA 影片仅供链接参考，不下载其配乐，不逐镜复制，不用 NASA 标志，不代表官方背书。NASA 频道中的第三方音乐不自动属于公有领域。
""",
  "labs": [
   {"objective":"建立可用的视频工作区，理解 App、模型和本机工具的分工，完成环境检查。",
    "body":"""1. **0–2 分钟｜登录。** 从 [官方下载页](https://github.com/features/ai/github-app) 安装 GitHub Copilot App，选择 **Sign in to GitHub** 完成浏览器授权，不把 Token 粘贴到对话。已安装则直接继续。
2. **2–4 分钟｜连接仓库。** 在侧栏新增会话，通过 **Add GitHub repository** 获取本仓库，或用 **Open local folder** 打开解压的文件夹。必须从仓库根目录开始，不能仅打开本实验子目录。
3. **4–7 分钟｜盘点工具。** 粘贴下面 Prompt，先审查命令再批准。macOS 可用 Homebrew，Windows 可用 winget，Linux 使用系统包管理器；代理必须按真实系统提出方案，不可照搬其他系统命令。
4. **7–9 分钟｜安装项目依赖。** 让 App 执行以下配方。Windows 用 `py -3` 和 `.venv\\Scripts\\python.exe`；macOS/Linux 用 `.venv/bin/python`。无需激活 shell 虚拟环境。npm 和 PyPI 已配置 Microsoft 包代理。
5. **9–10 分钟｜认识工作台。** 找到聊天区、模型选择、权限确认、文件／变更及内置浏览器。通过 SDK 模型列表确认 `gemini-4-neon`。不可用就明确记录并播放预制成品，不暗中替换模型。

```bash
npm ci
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python engine/doctor.py
node engine/director.mjs --list
```

不要自动批准整台电脑的全部操作。下载依赖会连接包服务，SDK 会发送公开分镜，EdgeTTS 会发送旁白文字；不输入私人素材、密钥或未经授权的声音。
""",
    "prompt":"你是视频工作室的制作助理。先只读检查系统、Python、Node.js、Git、ffmpeg/ffprobe、Chrome 和 Copilot CLI，再提出最小安装方案。从项目根目录使用 .npmrc 与 requirements.txt 的 Microsoft 源建立 .venv 并安装依赖。系统安装和网络传输前说明，不显示凭证。执行 doctor 和 SDK 模型列表，报告 Gemini 4 Neon 是否真实可用，不假装通过。",
    "checks":["doctor 本机项目全部 true，或明确标注观摩模式。","找到模型、文件、权限确认和浏览器。","理解人定目标并验收、模型规划、工具执行。"],
    "troubles":"ffmpeg 不可见：重启 App 加载 PATH。npm 404：源路径应以 `/npm/` 结尾；PyPI 用 `/pypi/simple`。SDK 登录失败：检查 App GitHub 登录和 CLI/SDK 状态。十分钟未就绪则观摩网站成品。"},
   {"objective":"保留第一次低约束尝试，区分真实视频、代码与文字建议。",
    "body":"""1. **0–1 分钟｜选导演。** 在模型选择器选 **Gemini 4 Neon**。账号未授权时停止调用并保留原因。
2. **1–3 分钟｜只给创意。** 原样粘贴下面 Prompt，不提前加入科学、字幕或配乐限制。观察模型给的是代码、建议还是可执行计划；只有存在且能播放的 MP4 才是视频。
3. **3–5 分钟｜真正落地。** 若未执行，追问：“请在本项目实际制作 MP4，不只给代码；允许本机程序动画，保存到 work/first-attempt，不声称原生视频生成。”时间不足时执行下方确定性基准。网站 baseline 是该配方产物，不冒充原始 Prompt 的原生生成。
4. **5–7 分钟｜保留证据。** 在 App 打开影片，检查 30 秒、9:16 与第一人称舷窗。保存真实回复和模型名称，用“观察／假设／待核实”记录声音、航程、轨道及降落问题。
5. **7–8 分钟｜评片。** 与 science 预制片对比，提出下一版可验收要求：可信科普、旁白、字幕、三语、可复现。不只说“更好看”。

```bash
.venv/bin/python engine/render.py --project baseline --lang zh-CN
```

其他语言使用 `en` 或 `zh-TW`。第一次 Prompt 按需求保留原文；其余操作和后续 Prompt 已本地化。
""",
    "prompt":"生成一個火箭發射登月的 30 秒視頻，用第一視覺的方式構建一個火箭登月過程的動畫版本9: 16視頻",
    "checks":["能指出真实 MP4 路径，不只依赖聊天成功描述。","30 秒、9:16、第一人称，标注生成方式。","提出至少两个科学或叙事修正。"],
    "troubles":"只有代码：要求代理执行并用 ffprobe 检查。模型不可用或等待超过两分钟：看预制 baseline 并标记此次尝试未完成，不伪造调用记录。"},
   {"objective":"建立分镜、科学审稿、语音、动画与三语输出的可复现引擎。",
    "body":"""1. **0–3 分钟｜科学审稿。** 打开 `content/plans/science.*.json`，六镜各五秒。核对动量守恒、横向入轨、熄火滑行、平均 384,400 km、真空不传声、月球重力约 1/6。月面不是零重力，来源见总览。
2. **3–6 分钟｜SDK 编排。** 让 App 执行 `npm run plan -- --project science --lang zh-CN`，打开 `work/plans/` 的真实草稿与 provenance，逐句审核。SDK 是可调用的分镜编辑，不生成影像；草稿会话禁用工具，不能擅自操作电脑。
3. **6–9 分钟｜查看流水线。** 打开 `director.mjs`、`render.py`、`player.js`，说明 JSON → HTML Canvas → Hyperframes 时间 seek → EdgeTTS 逐镜配音 → FFmpeg 五秒对齐与混音。不必逐行学代码；旁白和字幕使用同一文本源。
4. **9–14 分钟｜渲染和本地化。** 先单语，再执行下方三语配方。简中 Xiaoxiao、繁中 HsiaoChen、英文 Aria。若使用新草稿，审核后执行 `--plan work/plans/science.zh-CN.json`；其他语言须分别生成并审稿。
5. **14–17 分钟｜质检。** 每种语言播放开头和结尾，检查缺字、安全区、旁白截断、英文过长。执行 `npm run check`，查看影片同名 JSON 的引擎和声音来源。三语渲染超时则单语现场制作加三语预制片验收，明确哪些没有现场重制。

```bash
.venv/bin/python engine/render.py --project science --lang zh-CN
.venv/bin/python engine/render.py --project science --lang all
```

**责任分工**：App 是人的工作台；SDK 是模型编排；Gemini 负责分镜与代码协作；Hyperframes 负责画面；EdgeTTS 负责合成语音；FFmpeg 负责时长、编码和混音。免费语音网络端点不等于有 SLA 的商业服务。
""",
    "prompt":"你是科学编辑与视频工程师。使用现有 Hyperframes + EdgeTTS + GitHub Copilot SDK 引擎审核 science 三语分镜：六镜各五秒，可信天文科普，匹配旁白字幕，保留时间压缩与非比例标示。先列审核结果，再通过 SDK 使用 gemini-4-neon 生成简中草稿，审核后渲染。不能把 Artemis II 写成登月，不能说月面或轨道没有引力。实际交付三语 MP4、SRT、VTT 和来源 metadata。",
    "checks":["三语均为 30 秒、540×960、H.264 与 AAC。","旁白字幕同源，三语正确且等价。","说清六个科学概念和六个组件分工。"],
    "troubles":"EdgeTTS 403：确认安装已验证的 7.4.2 并检查网络，不绕过权限；仍失败就用预制片并记录。旁白太长会明确失败，应缩短文字，不截断或伪造静音。中文方框：检查 engine/assets 的 Noto 字体。"},
   {"objective":"用可操作的美术语言借鉴参考，制作原创配乐与电影感登月短片。",
    "body":"""1. **0–3 分钟｜看参考。** 在 App 浏览器打开 [NASA 参考片](https://www.youtube.com/watch?v=Ke6XX8FHOHM)。标题是 *Artemis II to the Moon: Launch to Splashdown (NASA Mission Animation)*，内容主题是绕月与返航，不是登月。不能播放时只根据核实的标题和任务资料讨论，不假装看过镜头或听过音乐。
2. **3–5 分钟｜写风格简报。** 学员实际观看后记录时间码、镜头尺度、任务章节、字幕留白和音乐强弱。只写真实观察。本项目独立选择“任务章节／冷色 HUD／安静滑行／抵达留白”，不声称精确重现原片。
3. **5–8 分钟｜权利检查。** 粘贴 Prompt，保留“虚构登月／非 NASA 官方”。配乐由 `engine/render.py::score` 自行合成正弦波、和弦与琶音，不下载原音轨，不复制旋律。外部音乐须先记录作品、作者、许可和来源。
4. **8–12 分钟｜重新制作。** 先用 SDK 生成 cinematic 草稿、审稿，再执行三语命令。电影版在 10–15 秒降低原创配乐，旁白保持清晰。音乐是叙事声音，不是真空中的现场声。
5. **12–15 分钟｜A/B 评片。** 同语言对比 science 和 cinematic，从章节、节奏、镜头、文字、音乐五项说具体差异。保存 style brief，并记录参考片是否真正观看。

```bash
npm run plan -- --project cinematic --lang zh-CN
.venv/bin/python engine/render.py --project cinematic --lang all
```

**证据边界**：本仓库制作时核实了 NASA oEmbed 标题、作者及官方媒体规范，未声称逐镜或听觉分析原片；仓库没有原片影音副本。
""",
    "prompt":"参考 NASA https://www.youtube.com/watch?v=Ke6XX8FHOHM 的任务动画方向，用 Gemini 4 Neon + Hyperframes + EdgeTTS + GitHub Copilot SDK 制作三语 9:16 虚构登月片。先确认能否实际观看和聆听，不能就明说，不编造分析。把实际可观察的章节、节奏、镜头、留白写成独立 style brief，不逐镜复制。用项目原创配乐，不提取或复制原片音乐。Artemis II 是绕月不是登月。实际输出影片和音乐来源。",
    "checks":["未使用原片音轨、画面、标志或暗示官方背书。","三语均有原创配乐且旁白清晰。","风格简报区分观察、已确认资料和原创设计。"],
    "troubles":"YouTube 不可用：仅依标题、官方任务资料和独立创作方向继续。音乐盖旁白：降低配乐增益重新混音，不仅提高总音量。等待渲染时可用预制片评片。"},
   {"objective":"用同一引擎讲述 2046 年太空日常，保持科学边界并完成总交付。",
    "body":"""1. **0–2 分钟｜开编剧会。** 故事以 2026 为基准，二十年后为 **2046**。粘贴 Prompt，面向家庭做“咖啡不准逃跑”的生活喜剧，不把它当技术预言。
2. **2–4 分钟｜标事实与想象。** 打开 future 三语分镜：月面低重力仍会落地；轨道微重力是另一个场景。地月光程约 1.3 秒为单程、不含网络处理；基地、温室和生活方式为虚构。
3. **4–7 分钟｜最后一片。** SDK 生成 future 草稿、审核后渲染所选语言。对比三语预制片，时间允许再全部重制；回看咖啡、跳跃及场景切换。
4. **7–9 分钟｜制片交付。** 执行 `npm run check`，确认 12 支 MP4、字幕、分镜、来源和课件可打开。检查网站手机竖屏和语言切换。个人改作另存，不覆盖课程基准。
5. **9–10 分钟｜一句话总结。** 每队说“我们不只叫模型做视频，而是建立了＿＿可验收的流程”，给作品命名，列一个仍需真人审核的风险。网页进度只存在本机，不上传。

```bash
npm run plan -- --project future --lang zh-CN
.venv/bin/python engine/render.py --project future --lang zh-CN
npm run check
```

课后延伸不计入一小时：授权素材、改场景、换声音服务、CI 批量渲染。这些不是课堂必做要求。
""",
    "prompt":"你是科幻喜剧编剧。以 2026 为起点，为 2046 年太空生活制作 30 秒 9:16 三语短片，用现有 Gemini 4 Neon + Hyperframes + EdgeTTS + GitHub Copilot SDK 流程。六镜各五秒，包含密封咖啡、月球跳跃、温室、通话延迟和地球晚安。明确区分轨道微重力与月面低重力，假想科技标记为科幻，旁白字幕同源，音乐原创。真正输出并检查，不只写方案。",
    "checks":["2046 明确是科幻而非保证。","清楚区分月面低重力和轨道微重力。","五站成果、三语素材与总交付清单可打开。"],
    "troubles":"故事太长：缩到一个笑点和六个短句，不擅自延长镜头。笑点与科学冲突时标记幻想，不牺牲基本事实。"},
  ]
 },
 "en": {
  "name": "English", "title": "MOONSHOT: Build an AI video team with GitHub Copilot App",
  "tagline": "From one prompt to a reproducible, explainable multimedia application.",
  "intro": "You are the producer of Moonshot Studio. Work with Copilot as director, science editor, motion designer, voice producer, and quality engineer. You do not need to understand every line of code: you do need to define and inspect a real deliverable.",
  "titles": ["Mission control: get ready", "First launch: one prompt", "Science aboard: the video engine", "A cinematic mission: learning from NASA", "2046: life beyond Earth"],
  "roles": ["Producer / environment", "Director / model collaboration", "Science editor / engineer / voice", "Art director / score / editing", "Writer / final acceptance"],
  "goal": "Mission objective", "steps": "Step by step", "prompt": "Paste into Copilot App",
  "check": "Acceptance checklist", "trouble": "If you get stuck", "shot": "Key-step screenshot",
  "shotnote": "This is a real browser capture of this workshop's outputs and inspection page, not a mock Copilot App interface. App controls can move between releases; use the official quickstart and the interface on your machine.",
  "outputs": "Playable deliverables", "next": "Next mission", "home": "Back to overview", "time": "minutes",
  "browse": "Open the completed example without local tools",
  "setup": """## Before class and the one-hour boundary

The five stations total **60 minutes (10 + 8 + 17 + 15 + 10)**. Station 1 includes installation/checking. First-time operating-system downloads, slow networks, and account approvals cannot be guaranteed to finish in ten minutes. Instructors should provide downloaded installers and a repository archive. At minute 10, unready participants switch to the completed examples; do not hide installation time outside the schedule.

**Required**: a GitHub account, an eligible Copilot plan or approved provider, access to Gemini 4 Neon, Git, Python 3.11+, Node.js 22.19+, ffmpeg/ffprobe, Chrome/Chromium, network access, and about 2 GB of free space. App and CLI/SDK sign-in may need separate confirmation. Microsoft 365 is not required for the video labs. Model requests use plan allowance; availability and cost depend on the account.

**Everything learners do stays in GitHub Copilot App**: connect a repository/folder, choose a model, paste prompts, inspect files, approve reviewed commands, and play results in the built-in browser. The commands below are transparent recipes for the App's agent, not a requirement to use an external terminal. Python, ffmpeg, and Hyperframes are local tools, not a built-in App video model.
""",
  "overview": """## Deliverables and capability boundaries

- Four cuts × three languages: 12 real 30-second, 540×960, 24 fps MP4s, with EdgeTTS speech, burned-in captions, SRT, and VTT.
- Editable storyboards, genuine Gemini SDK drafts, original illustrated programmatic animation, an original procedural score, inspection evidence, and three-language teaching decks.
- Gemini 4 Neon plans, writes code, and edits storyboards here. Returning code is not native text-to-video generation. Tools must actually execute before an MP4 exists.
- The reference is **Artemis II, a lunar flyby, not a landing**. Our landing is fictional; days are compressed into 30 seconds and distances are not to scale. Vacuum carries no sound; narration and music are non-diegetic.
- The NASA film is linked for reference only. We do not download its score, copy its shot sequence, use NASA insignia, or imply endorsement. Third-party music does not become public domain by appearing on a NASA channel.
""",
  "labs": [
   {"objective":"Create a working production folder, understand App/model/tool responsibilities, and check prerequisites.",
    "body":"""1. **Minutes 0–2 | Sign in.** Install GitHub Copilot App from the [official download page](https://github.com/features/ai/github-app). Open it and choose **Sign in to GitHub**. Complete browser authorization; never paste tokens into chat. Already installed? Continue.
2. **Minutes 2–4 | Connect the project.** Start a session using **Add GitHub repository**, or use **Open local folder** for the extracted archive. Start at the repository root, not just this lab's subfolder.
3. **Minutes 4–7 | Inventory tools.** Paste the prompt below. Review proposed commands before approving. macOS can use Homebrew, Windows winget, and Linux its package manager; the agent must detect the actual OS instead of copying another platform's commands.
4. **Minutes 7–9 | Install project dependencies.** Have the App run the recipe below. On Windows use `py -3` and `.venv\\Scripts\\python.exe`; on macOS/Linux use `.venv/bin/python`. Shell activation is unnecessary. Microsoft package proxy routes are already configured.
5. **Minutes 9–10 | Find the controls.** Locate chat, the model picker, permission prompts, files/changes, and the built-in browser. Confirm `gemini-4-neon` using the SDK model list. If unavailable, record that and use the examples; do not silently relabel another model.

```bash
npm ci
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python engine/doctor.py
node engine/director.mjs --list
```

Do not grant unrestricted approval to the entire computer. Dependency installation contacts package services; the SDK sends public storyboard text; EdgeTTS sends narration text. Do not include private media, secrets, or unauthorized voices.
""",
    "prompt":"Act as our video studio's production assistant. First inspect the OS, Python, Node.js, Git, ffmpeg/ffprobe, Chrome and Copilot CLI without changing anything. Propose the minimum installation plan. At the repository root, use the Microsoft sources in .npmrc and requirements.txt, create .venv and install dependencies. Explain system installation and network transfers before execution; never expose credentials. Run doctor and the SDK model list and report whether Gemini 4 Neon is truly available. Do not claim checks passed without evidence.",
    "checks":["All local doctor checks are true, or observation mode is explicitly recorded.","Locate model selection, files, permissions, and browser.","Explain: humans define and accept; models plan; tools execute."],
    "troubles":"ffmpeg missing from PATH: restart the App after installation. npm 404: the registry route ends in `/npm/`; PyPI uses `/pypi/simple`. SDK authentication: inspect App GitHub sign-in and CLI/SDK status. Not ready at minute 10? Use the website examples."},
   {"objective":"Preserve a low-constraint first attempt and distinguish a real video from code or advice.",
    "body":"""1. **Minutes 0–1 | Choose the director.** Select **Gemini 4 Neon** in the App model picker. If the account lacks access, stop that model request and record the reason.
2. **Minutes 1–3 | Give only the idea.** Paste the exact original prompt below, without adding science, captions, or music constraints. Observe whether you receive code, advice, or an executable plan. Only an existing, playable MP4 counts as video.
3. **Minutes 3–5 | Make it real.** If the agent has not executed anything, say: “Actually create an MP4 in this project, not just code. Local programmatic animation is acceptable. Save to work/first-attempt and do not call it native video generation.” If time is short, use the deterministic baseline recipe. The website baseline comes from that recipe; it is not misrepresented as native video from the raw prompt.
4. **Minutes 5–7 | Keep evidence.** Play the output inside the App. Check 30 seconds, 9:16, and the first-person cockpit window. Preserve the actual response/model name. Record sound, journey time, orbit and landing issues under “observed / assumed / to verify.”
5. **Minutes 7–8 | Review the cut.** Compare with the science example. Specify the next production brief: accurate public science, voice, captions, three languages, reproducibility. “Make it better” is not an acceptance criterion.

```bash
.venv/bin/python engine/render.py --project baseline --lang en
```

Use `zh-CN` or `zh-TW` for other languages. The original Chinese prompt is preserved verbatim as requested. English equivalent: “Create a 30-second, first-person animated rocket journey to a lunar landing in 9:16.”
""",
    "prompt":"生成一個火箭發射登月的 30 秒視頻，用第一視覺的方式構建一個火箭登月過程的動畫版本9: 16視頻",
    "checks":["Identify the real MP4 path, not only a success message.","Verify 30 seconds, 9:16, first person, and an honest generation label.","Identify at least two scientific or storytelling improvements."],
    "troubles":"Only code? Ask the agent to execute rendering and inspect with ffprobe. Model unavailable or waiting over two minutes? Play the baseline, label the live attempt incomplete, and never fabricate a model record."},
   {"objective":"Build a reproducible engine: storyboard → science review → voice → motion → localization.",
    "body":"""1. **Minutes 0–3 | Science edit.** Open `content/plans/science.*.json`: six five-second shots. Verify momentum, sideways orbital speed, coasting, average distance 384,400 km, silence in vacuum, and lunar gravity about 1/6 Earth. The lunar surface is not zero gravity. Sources are linked from the overview.
2. **Minutes 3–6 | SDK orchestration.** Have the App run `npm run plan -- --project science --lang en`. Inspect the actual draft and provenance under `work/plans/`, line by line. The SDK makes storyboard editing callable; it does not generate pixels. The draft session has tools disabled and cannot operate the machine.
3. **Minutes 6–9 | Trace production.** Open `director.mjs`, `render.py`, and `player.js`. Trace JSON → HTML Canvas → Hyperframes time seeking → per-shot EdgeTTS → FFmpeg five-second alignment/mixing. No line-by-line coding lecture is needed. Narration and captions share one text source.
4. **Minutes 9–14 | Render/localize.** Run one language, then all three. Voices: Xiaoxiao for Simplified, HsiaoChen for Traditional, Aria for English. To use your new draft, review it and pass `--plan work/plans/science.en.json`; other languages need their own generated/reviewed drafts.
5. **Minutes 14–17 | Quality check.** Play the beginning/end in every language. Inspect missing glyphs, caption safe area, cut-off speech, and long English. Run `npm run check`; inspect the same-name JSON for actual render/audio provenance. If full localization exceeds the timebox, render one language and inspect the three cached examples, explicitly noting what was not rebuilt live.

```bash
.venv/bin/python engine/render.py --project science --lang en
.venv/bin/python engine/render.py --project science --lang all
```

**Responsibilities**: App = human workspace; SDK = repeatable model orchestration; Gemini = storyboard/code collaboration; Hyperframes = frames; EdgeTTS = synthetic voice; FFmpeg = timing, encoding and mixing. A free online speech endpoint is not a production service with an SLA.
""",
    "prompt":"Act as science editor and video engineer. Use the existing Hyperframes + EdgeTTS + GitHub Copilot SDK engine to review the three science storyboards: six five-second shots, accurate astronomy for everyone, matched narration/captions, explicit time compression and non-scale geometry. Report your review, then use gemini-4-neon via SDK to make an English draft, review it and render it. Artemis II is not a landing; orbit and the lunar surface are not free of gravity. Actually deliver three-language MP4, SRT, VTT and provenance metadata.",
    "checks":["All three cuts are 30 seconds, 540×960, H.264 video plus AAC speech.","Captions match narration; translations are correct and equivalent.","Explain six science concepts and six component responsibilities."],
    "troubles":"EdgeTTS 403: confirm the verified 7.4.2 dependency and connectivity; do not bypass access restrictions. If still blocked, use cached examples and record it. Long speech fails explicitly: shorten it, never truncate or substitute fake silence. Missing CJK: check the bundled Noto subset."},
   {"objective":"Translate a reference into an actionable style brief and create an original cinematic cut.",
    "body":"""1. **Minutes 0–3 | Inspect the reference.** Open the [NASA film](https://www.youtube.com/watch?v=Ke6XX8FHOHM) in the App browser. Its title is *Artemis II to the Moon: Launch to Splashdown (NASA Mission Animation)*. It concerns a lunar flyby and return, not a landing. If playback is unavailable, discuss only verified metadata/mission facts, not imagined shots or music.
2. **Minutes 3–5 | Art direction.** After personally watching, record timecodes, shot scale, mission chapters, caption space, and musical intensity. Record only observed details. This workshop independently chooses “chapter cards / cool HUD / quiet coasting / space at arrival”; it does not claim an exact reconstruction.
3. **Minutes 5–8 | Rights review.** Paste the prompt. Keep fictional-landing and unofficial labels. `engine/render.py::score` synthesizes an original sine-wave chord/arpeggio cue. No original soundtrack is downloaded or melody copied. For external music, record title, author, license and source before publishing.
4. **Minutes 8–12 | Rebuild.** Generate/review a cinematic SDK draft, then render three languages. The original music recedes at 10–15 seconds; narration remains intelligible. This is narrative sound, not sound travelling through space.
5. **Minutes 12–15 | A/B review.** Compare science and cinematic in one language. Identify specific differences in chapters, pacing, framing, copy and sound. Save a style brief and record whether the reference was actually watched.

```bash
npm run plan -- --project cinematic --lang en
.venv/bin/python engine/render.py --project cinematic --lang all
```

**Evidence boundary**: this repository's production verified NASA oEmbed title/author and official media guidance. It does not claim a shot-by-shot or auditory analysis of the source. No source video/audio copy is included.
""",
    "prompt":"Use NASA https://www.youtube.com/watch?v=Ke6XX8FHOHM as a mission-animation reference for a three-language fictional 9:16 landing using Gemini 4 Neon + Hyperframes + EdgeTTS + GitHub Copilot SDK. First state whether you can actually watch/listen; if not, do not invent analysis. Translate observed chapters, pacing, framing and negative space into an independent style brief, not a shot-for-shot copy. Use this project's original score; never extract or copy the reference soundtrack. Artemis II is a flyby, not a landing. Deliver real videos and music provenance.",
    "checks":["No copied NASA footage, soundtrack, insignia, or implied endorsement.","Three cinematic cuts contain original music and clear narration.","The style brief separates observations, verified metadata, and original choices."],
    "troubles":"YouTube unavailable? Use verified metadata, official mission facts and independent art direction only. Music masking speech? Lower the music gain and remix, not just overall volume. Use cached A/B cuts while rendering."},
   {"objective":"Tell an amusing story about 2046 while preserving science boundaries and completing acceptance.",
    "body":"""1. **Minutes 0–2 | Writers' room.** The story baseline is 2026; twenty years later is **2046**. Paste the prompt and choose a family-friendly “coffee, stay in your cup” comedy, not a technology forecast.
2. **Minutes 2–4 | Fact versus fiction.** Inspect the future storyboards. Lunar low gravity still makes you land; orbital microgravity belongs to a different scene. About 1.3 seconds is one-way Earth–Moon light time, excluding network processing. The base, greenhouse and lifestyle are speculative.
3. **Minutes 4–7 | Final cut.** Generate/review a future SDK draft, then render your selected language. Compare the three completed examples; rebuild all if time allows. Inspect the coffee/low-gravity scene transitions.
4. **Minutes 7–9 | Producer acceptance.** Run `npm run check`. Open 12 MP4s, subtitles, storyboards, provenance and teaching-deck links. Check the mobile portrait layout and language switches. Save personal edits separately from the course baseline.
5. **Minutes 9–10 | One-sentence debrief.** Each team completes “We did not just ask for video; we built a ___ production process.” Name the film and one remaining human-review risk. Browser checklist progress stays local; it is not uploaded.

```bash
npm run plan -- --project future --lang en
.venv/bin/python engine/render.py --project future --lang en
npm run check
```

After-class extensions are not part of the 60-minute requirement: licensed footage, new scenes, a different speech service, or CI batch rendering.
""",
    "prompt":"Act as a science-fiction comedy writer. Starting from 2026, create a 30-second, three-language 9:16 story about space life in 2046 with our Gemini 4 Neon + Hyperframes + EdgeTTS + GitHub Copilot SDK engine. Six five-second scenes: sealed coffee, lunar hopping, greenhouse, communication delay, goodnight Earth. Distinguish orbital microgravity from lunar low gravity, label speculative technology as fiction, keep captions/narration aligned, and use original music. Actually render and inspect the output, not just a proposal.",
    "checks":["2046 is explicitly fiction, not a promise.","Viewers can distinguish lunar low gravity and orbital microgravity.","All five stations, localized assets and final delivery links are accessible."],
    "troubles":"Too much story? Keep one joke and six short sentences rather than extending shots. If humor conflicts with science, label fantasy instead of compromising basic facts."},
  ]
 }
}

SOURCES = """- [GitHub Copilot App quickstart](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app)
- [GitHub Copilot SDK](https://github.com/github/copilot-sdk)
- [Hyperframes](https://github.com/heygen-com/hyperframes)
- [EdgeTTS](https://github.com/rany2/edge-tts)
- [NASA Moon facts](https://science.nasa.gov/moon/facts/)
- [NASA Artemis II mission](https://www.nasa.gov/mission/artemis-ii/)
- [NASA media usage guidance](https://www.nasa.gov/nasa-brand-center/images-and-media/)
- [NASA reference film](https://www.youtube.com/watch?v=Ke6XX8FHOHM)
"""


def language_links(prefix=""):
    return " · ".join(f"[{COPY[lang]['name']}]({prefix}{file})" for lang, file in FILES.items())


def main():
    (ROOT / "content").mkdir(exist_ok=True)
    (ROOT / "content/workshop.json").write_text(json.dumps({
        "languages": {lang: COPY[lang] for lang in FILES},
        "defaultLanguage": "en", "folders": FOLDERS, "minutes": MINUTES, "projects": PROJECTS
    }, ensure_ascii=False, indent=2) + "\n")
    for lang, c in COPY.items():
        rows = "\n".join(f"| {i+1:02} | [{c['titles'][i]}](labs/{folder}/{FILES[lang]}) | {MINUTES[i]} | {c['roles'][i]} |"
                         for i, folder in enumerate(FOLDERS))
        presentations = "\n".join(
            f"| {COPY[key]['name']} | "
            + (f"[PPTX](ppt/moonshot.{key}.pptx?raw=true)"
               if (ROOT / f"ppt/moonshot.{key}.pptx").exists()
               else "Awaiting template publication permission")
            + f" | [31 slides]({PAGES}slides/moonshot.{key}.html) |"
            for key in FILES)
        readme = f"""# {c['title']}

{language_links()}

> {c['tagline']}

{c['intro']}

**[GitHub Pages]({PAGES}{lang}/)** · **[GitHub]({REPO})** · **[Slides](docs/slides/README.md)** · **[Evidence](docs/evidence/production.json)**

## AI Genius PowerPoint / 三語簡報 / 三语课件

Each presentation contains 31 slides. The generated AI Genius PowerPoints are in
[`ppt/`](ppt/README.md), with editable technical diagrams, first-party product marks,
real experiment screenshots, presenter notes and native fade transitions.
The original template and classification metadata are retained.

每種語言 31 頁；新版 AI Genius PPTX 位於 `ppt/`，包含官方產品標誌、圖表與實驗截圖。
每种语言 31 页；新版 AI Genius PPTX 位于 `ppt/`，包含官方产品标志、图表与实验截图。

| Language | Download PowerPoint | Browser presentation |
|---|---|---|
{presentations}

{c['setup']}

| # | Lab | min | Role |
|---|---|---:|---|
{rows}

{c['overview']}

## {c['outputs']}

[{c['browse']}]({PAGES}{lang}/#screening)

| Cut | English | zh-CN | zh-TW |
|---|---|---|---|
""" + "\n".join(f"| {p} | " + " | ".join(f"[MP4](docs/media/{p}.{l}.mp4)" for l in FILES) + " |"
               for p in PROJECTS[1:]) + f"""

## Rebuild

```bash
npm ci
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python engine/render.py --project all --lang all
.venv/bin/python tools/build_curriculum.py
.venv/bin/python tools/build_site.py
npm test
npm run check
npm run serve
```

Windows: `python3` → `py -3`; `.venv/bin/python` → `.venv\\Scripts\\python.exe`.

## Sources / {c['name']}

{SOURCES}

## License

Original code, teaching text, illustrations and procedural score: [MIT](LICENSE).
Noto subset: SIL OFL, see `engine/assets/OFL.txt`. Dependencies retain their own licenses.
NASA and GitHub names identify referenced products/agencies; no endorsement is implied.
Official product marks retain their owners' rights; see [product-mark sources](docs/assets/brands/SOURCES.md).
"""
        (ROOT / FILES[lang]).write_text(readme, encoding="utf-8")
        if lang == "en":
            (ROOT / "README.en.md").write_text(readme, encoding="utf-8")
        for i, folder in enumerate(FOLDERS):
            lab = c["labs"][i]
            directory = ROOT / "labs" / folder
            directory.mkdir(parents=True, exist_ok=True)
            output = ""
            if PROJECTS[i]:
                project = PROJECTS[i]
                output = f"""
## {c['outputs']}

[MP4](../../docs/media/{project}.{lang}.mp4) · [SRT](../../docs/media/{project}.{lang}.srt) · [VTT](../../docs/media/{project}.{lang}.vtt) · [Metadata](../../docs/media/{project}.{lang}.json) · [Storyboard](../../content/plans/{project}.{lang}.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/{project}.{lang}.jpg" src="../../docs/media/{project}.{lang}.mp4"></video>
"""
                if project == "cinematic":
                    output += "\n[Original score / 原創配樂 / 原创配乐](../../docs/media/original-score.wav)\n"
            following = f"[{c['next']}](../{FOLDERS[i+1]}/{FILES[lang]})" if i < 4 else f"[{c['home']}](../../{FILES[lang]})"
            body = f"""# {i+1:02} · {c['titles'][i]}

{language_links()} · [{c['home']}](../../{FILES[lang]})

**{MINUTES[i]} {c['time']} · {c['roles'][i]}**

## {c['goal']}

{lab['objective']}

## {c['steps']}

{lab['body']}

## {c['prompt']}

```text
{lab['prompt']}
```

## {c['shot']}

![{c['titles'][i]}](../../docs/assets/screenshots/lab-{i+1:02}.{lang}.png)

{c['shotnote']}

## {c['check']}

""" + "\n".join(f"- [ ] {check}" for check in lab["checks"]) + f"""

## {c['trouble']}

{lab['troubles']}
{output}

---

{following}
"""
            (directory / FILES[lang]).write_text(body, encoding="utf-8")
            if lang == "en":
                (directory / "README.en.md").write_text(body, encoding="utf-8")
            (directory / f"prompt.{lang}.txt").write_text(lab["prompt"] + "\n")
    for i, folder in enumerate(FOLDERS):
        project = PROJECTS[i]
        (ROOT / "labs" / folder / "deliverables.json").write_text(json.dumps({
            "lab": i + 1, "minutes": MINUTES[i], "project": project,
            "languages": list(FILES), "mediaDirectory": "../../docs/media/",
            "evidence": "../../docs/evidence/production.json",
            "note": "Media is stored once and linked from each localized lab."
        }, indent=2) + "\n")


if __name__ == "__main__":
    main()
