"""Build localized teaching slides with a technical deep-dive appendix."""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DECKS = {
 "en": [
  ("MOONSHOT.","Build an AI video team with GitHub Copilot App.|A 60-minute, five-mission hands-on workshop.|One story. Three languages. Real deliverables.","Open the completed screening room before explaining the tools."),
  ("Today, deliver a film—not a promise.","A 30-second vertical lunar journey, with speech and captions.|Scientific review and a cinematic second cut.|A reproducible engine and a playful story about 2046.","Ask participants what would count as a finished video; require an actual playable file."),
  ("What is GitHub Copilot App?","A desktop workspace for agent-assisted work in repositories and local folders.|Describe an outcome; the agent can inspect files, propose changes and run approved tools.|Keep context, artifacts and iteration in one working session.","Show the official quickstart. Product availability and interface can vary by account and release."),
  ("More than another chat window.","Web chat helps discuss ideas; this workshop needs persistent files and execution.|IDE tools center on editing code; the App can organize a complete production task.|CLI/SDK power automation; the App is the human-facing workspace.","These are complementary surfaces, not claims that one product replaces every editor."),
  ("Not just for programmers.","Educators can turn a fact-checked lesson into an explainer.|Designers can iterate on motion, timing and typography.|Communicators can localize narration and deliver audience-ready media.","Code is one means of production. Domain expertise, judgment and acceptance still belong to people."),
  ("Meet the production crew.","Producer + director: audience, objective, schedule and point of view.|Science editor + writer: trustworthy facts and clear storytelling.|Motion, voice and quality: frames, localization and verifiable output.","One participant can play several roles; teams can divide them without spawning additional agents."),
  ("Human → model → tools → evidence.","The human defines the brief, constraints and acceptance criteria.|Gemini drafts and edits; SDK makes the interaction repeatable.|Hyperframes, EdgeTTS and FFmpeg produce files that we inspect.","Do not equate an assistant's confident message with completed production."),
  ("The 60-minute flight plan.","00–10 setup; 10–18 first prompt; 18–35 science engine.|35–50 cinematic reference and original score; 50–60 future life.|Use completed examples when installation or service latency exceeds a timebox.","Account approvals and first-time downloads cannot be guaranteed to fit ten minutes. State which outputs were rebuilt live."),
  ("Mission 01 / prepare the studio.","Install/sign in to Copilot App and open this repository root.|Check Python 3.11+, Node 22.19+, ffmpeg/ffprobe, Chrome and CLI.|Install pinned project dependencies and inspect the SDK model list.","All commands are requested through the App. Windows uses .venv\\Scripts\\python.exe; macOS/Linux .venv/bin/python."),
  ("Permissions are a production decision.","Review system changes, dependency downloads and tool commands.|Never paste tokens, private media or unauthorized voice samples.|SDK sends story text; EdgeTTS sends narration to its online service.","No Microsoft 365 account is needed for video production. Do not silently substitute models or services."),
  ("Mission 01 / acceptance.","Run engine/doctor.py and inspect real results.|Confirm gemini-4-neon is actually available to the account.|Locate chat, model picker, file inspection, permissions and browser.","The included screenshots show our real inspection pages, not fabricated App controls."),
  ("Mission 02 / the original prompt.","生成一個火箭發射登月的 30 秒視頻，用第一視覺的方式構建一個火箭登月過程的動畫版本9: 16視頻|Select Gemini 4 Neon and preserve the first response.|If necessary, ask it to actually execute a local animation and save MP4.","English meaning: create a 30-second first-person animated rocket journey to a lunar landing in 9:16. Preserve the requested original wording."),
  ("A model response is not a video file.","Code, a storyboard and a rendered MP4 are different artifacts.|Here Gemini plans/edits; local tools draw deterministic animation.|No native video-generation endpoint is claimed or invoked.","When the first attempt stalls, use the openly labelled baseline recipe rather than fabricating a native-video result."),
  ("Review the first cut.","Check 30 seconds, 9:16 and the first-person cockpit.|Ask what is observed, assumed and still unverified.|Turn “make it better” into science, voice, caption and language requirements.","A deliberately loose prompt teaches why a production brief and quality gates matter."),
  ("Mission 03 / build the engine.","JSON storyboard → reviewed science → localized narration.|Hyperframes seeks deterministic HTML Canvas scenes frame by frame.|FFmpeg aligns six voice clips and encodes the final MP4.","Open director.mjs, render.py and player.js; trace responsibilities rather than teaching every line."),
  ("Six shots. Five seconds each.","Ignition → orbit → transfer → approach → descent → arrival.|Each scene stores title, narration, caption and duration.|One text source drives speech, burned-in captions and subtitle files.","Review model output before rendering. Edit a sentence and predict which artifacts will change."),
  ("Science is a design constraint.","Thrust exchanges momentum; orbit needs sideways speed; coasting is possible.|The Moon averages 384,400 km away; real journeys take days.|Vacuum carries no sound; lunar surface gravity is about 1/6 Earth's.","Mass does not shrink. Our fictional landing uses time compression and non-scale geometry. Cite NASA Moon facts."),
  ("GitHub Copilot SDK / the coordinator.","Discover supported models; explicitly request gemini-4-neon.|Ask for a six-scene JSON draft with machine-checked structure.|Disable tools in the draft session; save provenance and review facts.","Run npm run plan -- --project science --lang en. Unavailable models and invalid JSON fail explicitly."),
  ("Hyperframes / the frame engine.","HTML/CSS/Canvas are editable composition source.|Every visible state is a deterministic function of timeline time.|A seekable timeline becomes a 540×960, 24 fps video.","No wall-clock timers or unseeded random motion. Local font files preserve CJK glyphs across machines."),
  ("EdgeTTS / one story, three voices.","zh-CN: Xiaoxiao; zh-TW: HsiaoChen; English: Aria.|Generate one clip per shot, then pad each to five seconds.|Shorten overlong copy instead of truncating speech.","EdgeTTS is an unofficial online client, not a guaranteed production SLA. Never replace failed speech with silent success."),
  ("Acceptance is measurable.","30 seconds; 540×960; H.264 video and AAC audio.|Six aligned subtitle cues; readable text inside the safe area.|Check every language and record real renderer/voice provenance.","Use ffprobe, the verification script and human playback. Passing format checks does not prove narration is scientifically correct."),
  ("Mission 04 / watch the NASA reference.","Artemis II to the Moon: Launch to Splashdown is a lunar-flyby reference.|It is not a landing; our landing remains fictional.|If you cannot watch or listen, do not invent shot or music analysis.","Open https://www.youtube.com/watch?v=Ke6XX8FHOHM. Repository production verified metadata, not a shot-by-shot/auditory analysis."),
  ("Reference is not replication.","Learners record actual timecodes, framing, pacing and negative space.|Our independent direction: chapters, cool HUD, quiet coasting, arrival.|Do not copy the source's sequence, footage, narration or insignia.","Separate observation, verified metadata, and new creative choices in the style brief."),
  ("An original score, not a ripped soundtrack.","This workshop synthesizes its own chord/arpeggio ambient cue.|Music recedes during coasting; narration remains intelligible.|External music needs a documented license before publication.","NASA hosting does not automatically clear third-party music. Never extract the YouTube soundtrack."),
  ("Mission 05 / good morning, 2046.","Sealed coffee in orbit; low-gravity hopping on the Moon.|A fictional greenhouse; about 1.3 seconds of one-way light time.|Label the future as fiction, not a promised technology roadmap.","Twenty years after our 2026 story baseline is 2046. Orbital microgravity and lunar low gravity are not interchangeable."),
  ("Mission complete / take the studio home.","Deliver videos, captions, reviewed storyboards and provenance.|Use the three-language guides and website to reproduce the pipeline.|Human judgment turns generated material into a responsible story.","Debrief: name one remaining human-review risk. Future extensions are not required within the sixty-minute session."),
 ],
 "zh-TW": [
  ("MOONSHOT.","用 GitHub Copilot App 組建 AI 影片製作團隊。|60 分鐘，五個動手任務。|一個故事、三種語言、真正可播放的交付物。","先開啟放映室看成品，再介紹工具。"),
  ("今天交付影片，不只交付承諾。","30 秒直式登月短片，包含旁白與字幕。|完成科學審稿，升級為電影感版本。|留下可重製引擎，想像 2046 太空生活。","請學員定義何謂完成：必須能指出並播放真實檔案。"),
  ("什麼是 GitHub Copilot App？","在倉庫或本機資料夾工作的桌面 AI 代理工作台。|描述結果，代理可讀檔、提出修改、執行獲准工具。|把脈絡、產物與反覆修改放在同一工作階段。","展示官方入門文件；功能與介面依帳號和版本而異。"),
  ("不只是另一個聊天視窗。","網頁聊天適合討論；本課需要持續保存的檔案與執行。|IDE 工具以寫程式為中心；App 可組織完整製作任務。|CLI／SDK 支援自動化；App 是人協作的工作台。","不同介面互補，不宣稱某一產品取代所有編輯器。"),
  ("不只屬於程式設計師。","教育工作者：把查證的知識變成解說影片。|設計師：調整運動、節奏與文字版式。|傳播工作者：本地化旁白並交付觀眾能看的作品。","程式是製作手段；專業知識、判斷與驗收仍然屬於人。"),
  ("認識你的製作團隊。","製片與導演：觀眾、目標、時限與視角。|科學編輯與編劇：可信事實與清楚故事。|動態設計、配音與品管：畫面、語言和交付證據。","一個人能兼任多個角色，分工不等於必須開多個代理。"),
  ("人 → 模型 → 工具 → 證據。","人定義需求、限制與驗收條件。|Gemini 起草與修改，SDK 讓互動可重複。|Hyperframes、EdgeTTS、FFmpeg 真正產出可檢查檔案。","不要把代理自信地說完成，當作真的完成。"),
  ("60 分鐘飛行計畫。","00–10 準備；10–18 第一個 Prompt；18–35 科學引擎。|35–50 參考與原創配樂；50–60 太空生活。|安裝或服務等待超時時，切換預製成品觀摩。","首次下載和帳號審批不能保證十分鐘完成；記錄哪些有現場重製。"),
  ("任務 01／準備工作室。","安裝並登入 Copilot App，開啟倉庫根目錄。|確認 Python 3.11+、Node 22.19+、ffmpeg、Chrome、CLI。|安裝鎖定依賴，列出 SDK 真正可用的模型。","命令由 App 代理執行；Windows 用 .venv\\Scripts\\python.exe。"),
  ("權限，也是製片決定。","審查系統安裝、依賴下載與執行命令。|不貼 Token、私人媒體或未授權聲音。|SDK 傳送分鏡；EdgeTTS 傳送旁白文字到網路服務。","影片實驗不需 Microsoft 365。不得默默替換模型或供應商。"),
  ("任務 01／環境驗收。","執行 engine/doctor.py，檢視真實結果。|確認帳號真的能使用 gemini-4-neon。|找到聊天、模型、檔案、權限與內建瀏覽器。","教材截圖為真實產物檢查頁，不是偽造 App 控制項。"),
  ("任務 02／原始 Prompt。","生成一個火箭發射登月的 30 秒視頻，用第一視覺的方式構建一個火箭登月過程的動畫版本9: 16視頻|選 Gemini 4 Neon，保留第一次回覆。|必要時追問實際執行本機動畫並儲存 MP4。","保留原始文字；不要預先偷加後續科學和配音限制。"),
  ("模型回覆，不等於影片檔案。","程式、分鏡與已渲染 MP4 是不同產物。|本實驗由 Gemini 規劃與修改，本機工具繪製動畫。|不宣稱或呼叫不存在的原生影片生成端點。","首輪卡住時，使用已清楚標示的基準配方，而非捏造原生生成結果。"),
  ("第一次評片。","檢查 30 秒、9:16、第一人稱舷窗視角。|區分觀察、假設與待查證問題。|把「更好看」改為科學、旁白、字幕與語言需求。","低約束 Prompt 的目的，是讓學員看懂製作簡報和品質關卡。"),
  ("任務 03／組建影片引擎。","JSON 分鏡 → 科學審稿 → 本地化旁白。|Hyperframes 逐幀 seek 確定性的 HTML Canvas 場景。|FFmpeg 對齊六段配音並編碼最終 MP4。","打開三個引擎檔案追蹤責任，不需要逐行講程式。"),
  ("六個鏡頭，每鏡五秒。","點火 → 入軌 → 轉移 → 接近 → 下降 → 抵達。|每鏡記錄 title、narration、caption、duration。|同一文字源產生旁白、燒錄字幕與字幕檔。","先審模型草稿再渲染；改一句話，預測哪些產物會改變。"),
  ("科學，也是設計約束。","推進交換動量；入軌要橫向速度；可以熄火滑行。|地月平均 384,400 km；真實旅程需要數天。|真空不傳聲；月面重力約地球六分之一。","質量不會變小。假想登月採時間壓縮與非比例幾何。引用 NASA Moon facts。"),
  ("Copilot SDK／製作協調層。","查詢支援的模型，明確指定 gemini-4-neon。|要求六鏡 JSON，機器檢查結構。|草稿階段關閉工具，保存來源並人工審稿。","執行 npm run plan -- --project science --lang zh-TW；模型不可用或 JSON 無效會明確失敗。"),
  ("Hyperframes／畫格引擎。","HTML、CSS、Canvas 是可編輯的構圖原始碼。|任何可見狀態都由時間軸時間決定。|可 seek 時間軸渲染成 540×960、24 fps 影片。","不用真實時鐘或無種子的亂數；本地字型保留跨機器中文字形。"),
  ("EdgeTTS／同一故事，三種聲音。","簡中 Xiaoxiao；繁中 HsiaoChen；英文 Aria。|每鏡生成一段語音，再補齊至五秒。|旁白過長先縮短，不直接切掉句子。","EdgeTTS 是非官方網路用戶端，不等於有 SLA；不可用靜音假裝成功。"),
  ("驗收，要能量測。","30 秒、540×960、H.264 畫面、AAC 聲音。|六段字幕對齊，重要文字在安全區內。|逐語檢查並記錄真實引擎與配音來源。","ffprobe 和格式檢查不能代替人類聆聽與科學審稿。"),
  ("任務 04／觀看 NASA 參考。","Artemis II to the Moon: Launch to Splashdown 是繞月參考。|它不是登月；本課登月始終是假想。|不能實際觀看或聆聽，就不捏造逐鏡或配樂分析。","開啟 https://www.youtube.com/watch?v=Ke6XX8FHOHM；倉庫製作僅核實中繼資料與官方資料。"),
  ("參考，不是複製。","實際觀看後記錄時間碼、鏡頭、節奏與留白。|獨立方向：章節、冷色 HUD、寧靜滑行、抵達。|不複製原片順序、影像、旁白或標誌。","style brief 區分實際觀察、已確認資料與新創作決定。"),
  ("原創配樂，不是抓取音軌。","本課自行合成和弦與琶音的氛圍配樂。|滑行時音樂漸弱，旁白保持清晰。|外部音樂先記錄授權，才能公開發佈。","NASA 頻道不代表第三方音樂已獲授權；不擷取 YouTube 原音軌。"),
  ("任務 05／早安，2046。","軌道站密封咖啡；月面低重力跳躍。|假想溫室；單程約 1.3 秒的光程。|標記科幻想像，不當作必然實現的技術路線。","以 2026 為故事基準的二十年後是 2046；區分軌道微重力與月面低重力。"),
  ("任務完成／把工作室帶走。","交付影片、字幕、已審分鏡與來源證據。|透過三語教材與網站重製流程。|人的判斷，讓生成素材成為負責任的故事。","每隊說出一個仍需真人審核的風險；課後延伸不計入六十分鐘。"),
 ],
 "zh-CN": [
  ("MOONSHOT.","用 GitHub Copilot App 组建 AI 视频制作团队。|60 分钟，五个动手任务。|一个故事、三种语言、真正可播放的交付物。","先打开放映室看成品，再介绍工具。"),
  ("今天交付视频，不只交付承诺。","30 秒竖屏登月短片，包含旁白与字幕。|完成科学审稿，升级为电影感版本。|留下可复现引擎，想象 2046 太空生活。","请学员定义完成：必须能指出并播放真实文件。"),
  ("什么是 GitHub Copilot App？","在仓库或本机文件夹工作的桌面 AI 代理工作台。|描述结果，代理可读文件、提出修改、执行获准工具。|把上下文、产物与迭代放在同一会话。","展示官方入门文档；功能与界面因账号和版本而异。"),
  ("不只是另一个聊天窗口。","网页聊天适合讨论；本课需要持久文件和执行。|IDE 工具以编程为中心；App 可组织完整制作任务。|CLI／SDK 支持自动化；App 是人协作的工作台。","不同界面互补，不声称某个产品取代所有编辑器。"),
  ("不只属于程序员。","教育工作者：把查证知识变成解说视频。|设计师：调整运动、节奏与文字排版。|传播工作者：本地化旁白并交付可看的作品。","代码是制作手段；专业、判断和验收仍然属于人。"),
  ("认识你的制作团队。","制片与导演：观众、目标、时限、视角。|科学编辑与编剧：可信事实和清楚故事。|动效、配音与质检：画面、语言和交付证据。","一个人可兼任角色；分工不等于必须开启多个代理。"),
  ("人 → 模型 → 工具 → 证据。","人定义需求、限制和验收条件。|Gemini 起草和修改，SDK 让互动可重复。|Hyperframes、EdgeTTS、FFmpeg 真正产出文件。","不把代理自信地说完成当作真的完成。"),
  ("60 分钟飞行计划。","00–10 准备；10–18 首个 Prompt；18–35 科学引擎。|35–50 参考与原创配乐；50–60 太空生活。|安装和服务等待超时就切换预制成品。","首次下载、账号审批不能保证十分钟完成；记录哪些现场重制。"),
  ("任务 01／准备工作室。","安装登录 Copilot App，打开仓库根目录。|确认 Python 3.11+、Node 22.19+、ffmpeg、Chrome、CLI。|安装锁定依赖，列出 SDK 真正可用模型。","命令由 App 执行；Windows 使用 .venv\\Scripts\\python.exe。"),
  ("权限，也是制片决定。","审核系统安装、依赖下载与命令。|不贴 Token、私人媒体或未授权声音。|SDK 发送分镜；EdgeTTS 发送旁白到网络服务。","视频实验无需 Microsoft 365；不能静默换模型或供应商。"),
  ("任务 01／环境验收。","执行 engine/doctor.py，看真实结果。|确认账号确实可用 gemini-4-neon。|找到聊天、模型、文件、权限和内置浏览器。","截图为真实产物检查页，不是伪造的 App 控件。"),
  ("任务 02／原始 Prompt。","生成一個火箭發射登月的 30 秒視頻，用第一視覺的方式構建一個火箭登月過程的動畫版本9: 16視頻|选择 Gemini 4 Neon，保存首次回复。|必要时要求实际执行本机动画并保存 MP4。","保留原始文本；不要提前加入后续科学与配音约束。"),
  ("模型回复，不等于视频文件。","代码、分镜和渲染 MP4 是不同产物。|Gemini 规划修改，本机工具绘制动画。|不声称调用不存在的原生视频生成端点。","首轮卡住用明确标注的基准配方，不伪造原生生成。"),
  ("第一次评片。","检查 30 秒、9:16、第一人称舷窗。|分清观察、假设、待核实问题。|将“更好看”改为科学、语音、字幕与语言要求。","低约束 Prompt 用于说明制作简报和质量门槛的价值。"),
  ("任务 03／组建视频引擎。","JSON 分镜 → 科学审稿 → 本地化旁白。|Hyperframes 逐帧 seek 确定性 HTML Canvas 场景。|FFmpeg 对齐六段配音并编码 MP4。","打开三个引擎文件追踪职责，不必逐行教代码。"),
  ("六个镜头，每镜五秒。","点火 → 入轨 → 转移 → 接近 → 下降 → 抵达。|每镜有 title、narration、caption、duration。|同一文本源生成语音、烧录字幕和字幕文件。","先审稿再渲染；改一句话，预测产物变化。"),
  ("科学，也是设计约束。","推进交换动量；入轨需要横向速度；可熄火滑行。|地月平均 384,400 km；真实旅程需要数天。|真空不传声；月面重力约地球六分之一。","质量不变；虚构登月采用时间压缩与非比例几何。引用 NASA Moon facts。"),
  ("Copilot SDK／制作协调层。","查询模型，显式指定 gemini-4-neon。|要求六镜 JSON，机器检查结构。|草稿阶段禁用工具，保存来源并人工审稿。","执行 npm run plan -- --project science --lang zh-CN；不可用或无效 JSON 明确失败。"),
  ("Hyperframes／画帧引擎。","HTML、CSS、Canvas 是可编辑构图源。|每个可见状态由时间轴时间决定。|可 seek 时间轴生成 540×960、24 fps 视频。","不使用实时时钟或无种子随机；本地字体确保跨机器中文。"),
  ("EdgeTTS／同一故事，三种声音。","简中 Xiaoxiao；繁中 HsiaoChen；英文 Aria。|逐镜语音后补齐五秒。|旁白太长先缩短，不直接切掉句子。","非官方网络客户端不等于有 SLA，不能用静音假装成功。"),
  ("验收，要能测量。","30 秒、540×960、H.264、AAC。|六段对齐字幕，重要文字在安全区。|每语检查并记录引擎和声音来源。","ffprobe 与格式检查不能代替真人聆听和科学审稿。"),
  ("任务 04／观看 NASA 参考。","Artemis II to the Moon: Launch to Splashdown 是绕月参考。|它不是登月；本课登月是虚构。|不能观看聆听就不捏造镜头或音乐分析。","打开 https://www.youtube.com/watch?v=Ke6XX8FHOHM；仓库制作仅核实元数据与官方资料。"),
  ("参考，不是复制。","观看后记录时间码、镜头、节奏和留白。|独立方向：章节、冷色 HUD、安静滑行、抵达。|不复制顺序、画面、旁白或标志。","风格简报区分观察、已确认信息和新创作。"),
  ("原创配乐，不是提取音轨。","本课自行合成和弦、琶音的氛围配乐。|滑行时音乐减弱，旁白保持清晰。|外部音乐需先记录许可再发布。","NASA 频道不自动授权第三方音乐；不提取 YouTube 音轨。"),
  ("任务 05／早安，2046。","轨道站密封咖啡；月面低重力跳跃。|假想温室；单程约 1.3 秒光程。|标注科幻，不当成必然实现的技术路线。","以 2026 为基准，二十年后是 2046；轨道微重力不是月面低重力。"),
  ("任务完成／把工作室带走。","交付影片、字幕、已审分镜和来源。|用三语教材和网站重制流程。|人的判断让生成素材成为负责任的故事。","每队说明仍需真人审核的风险；课后延伸不属于一小时必做。"),
 ]
}
TECHNICAL = {
 "en": [
  ("Architecture / from brief to encoded file.","Copilot SDK returns a draft; a human approves the scientific story.|Hyperframes renders Canvas frames; EdgeTTS synthesizes narration separately.|FFmpeg joins frames, voice and original music; verification inspects the actual MP4.","Trace engine/director.mjs → engine/render.py → engine/player.js. The model does not directly generate video pixels."),
  ("SDK contract / fail before rendering.","Require six scenes, each with title, narration, caption and duration=5.|Model discovery and JSON validation fail explicitly; no silent model fallback.|Record the requested model and draft provenance, then review the story.","Explain listModels, createSession, sendAndWait and disconnect. Draft-session tools are disabled; JSON structure is not a science guarantee."),
  ("Deterministic timing / 720 frames.","30 seconds × 24 fps = 720 frames; each five-second shot contains 120 frames.|The hf-seek event determines Canvas state from timeline time, not wall-clock timers.|A repeatable timeline lets reviewers seek, compare and rerender exact frames.","The chart shows the specified six equal shot durations, not fabricated measured performance. Inspect player.js and the paused GSAP timeline."),
  ("Audio graph / align without cutting words.","EdgeTTS generates one clip per scene in the selected language at +15%.|Reject required atempo speed above 1.4; shorten copy, then pad each clip to five seconds.|Mix the project's original score with narration, and encode AAC.","Explain voice selection, duration inspection, atempo and apad. Network speech failure is an explicit error, not silent audio."),
  ("Delivery proof / inspect the real artifact.","ffprobe checks 30 seconds, 540×960, 24 fps, H.264 and AAC.|Compare the six SRT/VTT cues, narration and burned-in captions in every language.|Store storyboard/video SHA-256 hashes; human playback still checks scientific accuracy.","Use the real science inspection screenshot and docs/evidence/verification.json. Hash equality proves provenance, not artistic or scientific quality."),
 ],
 "zh-CN": [
  ("技术架构／从需求到实际视频。","Copilot SDK 返回草稿，由人审核科学内容。|Hyperframes 渲染 Canvas 画格；EdgeTTS 独立生成旁白。|FFmpeg 合并画格、配音与原创音乐；验证实际 MP4。","追踪 director.mjs → render.py → player.js。模型没有直接生成视频像素。"),
  ("SDK 契约／渲染之前明确失败。","必须六镜，每镜包含 title、narration、caption、duration=5。|模型发现与 JSON 检查明确失败，不静默替换模型。|记录请求模型与草稿来源，再由人审稿。","解释 listModels、createSession、sendAndWait、disconnect。草稿阶段关闭工具；结构正确不等于科学正确。"),
  ("确定性时间轴／720 帧。","30 秒 × 24 fps = 720 帧；每个五秒镜头有 120 帧。|hf-seek 根据时间轴时间决定 Canvas 状态，不使用真实时钟。|可重复时间轴允许定位、比较、重制同一帧。","图表展示规定的六段等长镜头，不是虚构的性能测量。查看 player.js 与暂停的 GSAP 时间轴。"),
  ("音频流程／对齐而不切断词句。","EdgeTTS 按所选语言、+15% 语速逐镜生成语音。|需要 atempo 超过 1.4 就报错并缩短文本；每段补齐五秒。|将项目原创配乐与旁白混合，最后编码 AAC。","解释 voice、时长检测、atempo、apad。网络合成失败必须显式报错，不能用静音伪装成功。"),
  ("交付证据／检查真实文件。","ffprobe 检查 30 秒、540×960、24 fps、H.264 和 AAC。|逐语检查六段 SRT/VTT、旁白与烧录字幕是否一致。|保存分镜和视频 SHA-256；人仍要检查科学内容。","展示科学版真实检查截图与 verification.json。哈希只能确认来源，不保证科学或艺术质量。"),
 ],
 "zh-TW": [
  ("技術架構／從需求到實際影片。","Copilot SDK 回傳草稿，由人審核科學內容。|Hyperframes 渲染 Canvas 畫格；EdgeTTS 獨立生成旁白。|FFmpeg 合併畫格、配音與原創音樂；驗證實際 MP4。","追蹤 director.mjs → render.py → player.js。模型沒有直接生成影片像素。"),
  ("SDK 契約／渲染之前明確失敗。","必須六鏡，每鏡包含 title、narration、caption、duration=5。|模型探索與 JSON 檢查明確失敗，不默默替換模型。|記錄請求模型與草稿來源，再由人審稿。","解釋 listModels、createSession、sendAndWait、disconnect。草稿階段關閉工具；結構正確不等於科學正確。"),
  ("確定性時間軸／720 幀。","30 秒 × 24 fps = 720 幀；每個五秒鏡頭有 120 幀。|hf-seek 根據時間軸時間決定 Canvas 狀態，不使用真實時鐘。|可重複時間軸允許定位、比較、重製同一幀。","圖表展示規定的六段等長鏡頭，不是虛構效能量測。查看 player.js 與暫停的 GSAP 時間軸。"),
  ("音訊流程／對齊而不切斷詞句。","EdgeTTS 按所選語言、+15% 語速逐鏡生成語音。|需要 atempo 超過 1.4 就報錯並縮短文字；每段補齊五秒。|將專案原創配樂與旁白混合，最後編碼 AAC。","解釋 voice、時長檢查、atempo、apad。網路合成失敗必須明確報錯，不能用靜音偽裝成功。"),
  ("交付證據／檢查真實檔案。","ffprobe 檢查 30 秒、540×960、24 fps、H.264 和 AAC。|逐語檢查六段 SRT/VTT、旁白與燒錄字幕是否一致。|保存分鏡和影片 SHA-256；人仍要檢查科學內容。","展示科學版真實檢查截圖與 verification.json。雜湊只能確認來源，不保證科學或藝術品質。"),
 ],
}
for language in DECKS:
    DECKS[language] = DECKS[language][:-1] + TECHNICAL[language] + DECKS[language][-1:]
SCREENSHOTS = {9: 1, 12: 2, 16: 3, 22: 4, 25: 5, 30: 3}


def main():
    out = ROOT / "docs/slides"
    out.mkdir(parents=True, exist_ok=True)
    for lang, rows in DECKS.items():
        count = len(rows)
        assert count == 31
        pages, source = [], []
        for i, (title, raw, notes) in enumerate(rows, 1):
            bullets = raw.split("|")
            source.append(f"# {i:02} · {title}\n\n" + "\n".join(f"- {b}" for b in bullets) +
                          f"\n\n**Presenter notes / 講師備註 / 讲师备注:** {notes}\n")
            image = ""
            if i in SCREENSHOTS:
                image = f'<img src="../assets/screenshots/lab-{SCREENSHOTS[i]:02}.{lang}.png" alt="Real workshop output inspection screenshot">'
            pages.append(f"""<section class="slide {'visual' if image else ''}" id="slide-{i}">
<div class="top">MOONSHOT / GITHUB COPILOT APP <span>{lang.upper()} / {i:02}—{count}</span></div>
<div class="content"><div><div class="kicker">MISSION BRIEFING / {i:02}</div><h1>{html.escape(title)}</h1>
<ul>{''.join('<li>'+html.escape(b)+'</li>' for b in bullets)}</ul></div>{image}</div>
<details><summary>Presenter notes / 講師備註 / 讲师备注</summary>{html.escape(notes)}</details>
<div class="bottom">ONE PROMPT. A WHOLE PRODUCTION CREW.<span>{i:02}</span></div></section>""")
        (out / f"moonshot.{lang}.md").write_text("\n---\n\n".join(source))
        (out / f"moonshot.{lang}.html").write_text(f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>MOONSHOT / {lang} / {count} slides</title>
<link rel="stylesheet" href="../assets/fonts.css"><style>
*{{box-sizing:border-box}}html{{scroll-snap-type:y mandatory;background:#050910;color:#f2f1e9}}
body{{margin:0;font-family:LabSans,Arial,sans-serif}}.slide{{min-height:100vh;padding:4vh 6vw;scroll-snap-align:start;display:flex;flex-direction:column;border-bottom:1px solid #293847}}
.top,.bottom{{display:flex;justify-content:space-between;font:11px monospace;letter-spacing:2px;color:#99b9c9}}.top{{border-bottom:1px solid #293847;padding-bottom:20px}}.bottom{{margin-top:auto;padding-top:20px}}
.content{{flex:1;display:grid;align-items:center;padding:35px 0;gap:4vw}}.visual .content{{grid-template-columns:1fr .85fr}}h1{{font-size:clamp(28px,4vw,60px);font-weight:500;line-height:1.3;letter-spacing:-1px;margin:20px 0 30px}}.kicker{{font:11px monospace;letter-spacing:3px;color:#f18861}}
ul{{padding-left:22px;margin:0}}li{{font-size:clamp(16px,1.7vw,27px);line-height:1.7;margin-bottom:16px;color:#c2d2db}}
img{{width:100%;border:1px solid #344450}}details{{font-size:12px;color:#91acbd;max-width:900px}}summary{{cursor:pointer}}
.controls{{position:fixed;right:20px;bottom:15px;z-index:5;display:flex;gap:8px}}button,a.home{{background:#12202e;color:#b1e6d6;border:1px solid #3c5264;padding:9px 13px;font:12px monospace;text-decoration:none;cursor:pointer}}button:focus-visible,a:focus-visible{{outline:2px solid #b1e6d6}}
@media(max-width:700px){{.visual .content{{grid-template-columns:1fr}}.slide{{min-height:100svh;padding:25px 22px 65px}}.visual img{{max-height:35vh;object-fit:contain}}.top,.bottom{{font-size:8px}}}}
@media print{{html{{scroll-snap-type:none}}.slide{{height:190mm;min-height:190mm;page-break-after:always}}.controls,details{{display:none}}@page{{size:A4 landscape;margin:5mm}}}}
</style></head><body>{''.join(pages)}<nav class="controls" aria-label="Slide controls">
<a class="home" href="../{lang}/index.html">HOME</a><a class="home" href="../ppt/moonshot.{lang}.pptx" download>PPTX ↓</a><button id="prev" aria-label="Previous slide">←</button><button id="next" aria-label="Next slide">→</button></nav>
<script>let n=1;function go(d){{n=Math.min({count},Math.max(1,n+d));document.getElementById('slide-'+n).scrollIntoView();}}
document.querySelector('#prev').onclick=()=>go(-1);document.querySelector('#next').onclick=()=>go(1);
document.addEventListener('keydown',e=>{{if(['ArrowRight','PageDown'].includes(e.key)){{e.preventDefault();go(1);}}if(['ArrowLeft','PageUp'].includes(e.key)){{e.preventDefault();go(-1);}}}});
const observer=new IntersectionObserver(entries=>{{for(const e of entries)if(e.isIntersecting)n=Number(e.target.id.split('-')[1]);}},{{threshold:.6}});
document.querySelectorAll('.slide').forEach(s=>observer.observe(s));</script></body></html>""")
    (out / "README.md").write_text("""# MOONSHOT teaching decks / 三語教學簡報

Each language contains **31 fully written slides and presenter notes**, including a technical appendix.
每種語言均有 31 頁完整內容與技術附錄。每种语言均有 31 页完整内容与技术附录。

| Language | Browser presentation | PowerPoint | Editable source |
|---|---|---|---|
| English (default) | [31 slides](moonshot.en.html) | [PPTX](../../ppt/moonshot.en.pptx?raw=true) | [Markdown](moonshot.en.md) |
| 简体中文 | [31 slides](moonshot.zh-CN.html) | [PPTX](../../ppt/moonshot.zh-CN.pptx?raw=true) | [Markdown](moonshot.zh-CN.md) |
| 繁體中文 | [31 slides](moonshot.zh-TW.html) | [PPTX](../../ppt/moonshot.zh-TW.pptx?raw=true) | [Markdown](moonshot.zh-TW.md) |

Use the arrow keys or on-screen controls. The HTML decks can be printed from a browser.
**Download the redesigned AI Genius PowerPoints from [`ppt/`](../../ppt/README.md)**,
with 31 slides, editable technical diagrams,
native duration charts, six real experiment screenshots and native fade transitions,
speaker notes, the requested Kinfey Lo / Solution Engineer cover and the supplied photo.
The original template, masters, themes and classification metadata are preserved.
Content pages use the template's original **DARK MODE** text/image layouts and AI Genius artwork,
not a separate plain-white design. Both Chinese PPTX decks explicitly use **Microsoft YaHei**
for slide text, chart labels and presenter notes. The local Mac preview substitutes an existing
CJK font when YaHei is unavailable; no system font software has been installed.
The revised deck uses three-card teaching layouts, consistent title/section spacing and a
dedicated screenshot column. Screenshot placement is applied after placeholder insertion,
so the template's full-page picture geometry cannot reappear and cover the text.
Product-introduction and architecture pages use [first-party product marks](../assets/brands/SOURCES.md);
key technical terms remain editable, with selective emphasis rather than rasterized text.
The generated decks are published at the user's direction, retaining the supplied
template's classification metadata. Neither the original template nor the standalone
speaker photo is committed to this repository.

AI Genius 三語 PPTX 已放入 `ppt/` 並提供下載，包含主講人資訊、照片、官方標誌與實驗截圖。
AI Genius 三语 PPTX 已放入 `ppt/` 并提供下载，包含主讲人信息、照片、官方标志与实验截图。

## Local rebuild

Use an authorized local template and speaker photo. No Microsoft sign-in or upload is required.

```bash
.venv/bin/python tools/export_pptx.py --template /path/to/AIGenius-ShipWithAI.pptx \\
  --portrait /path/to/speaker.jpg --output ppt
```

Pages stages copies from the canonical `ppt/` directory; no duplicate binaries are committed in `docs/`.
""")
    print("Built 3 × 31-slide source/HTML presentations.")


if __name__ == "__main__":
    main()
