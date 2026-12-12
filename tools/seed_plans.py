"""Editable, human-reviewed storyboards. No live model call is made by this file."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = {
    "baseline": {
        "zh-TW": [
            ("點火", "繫好安全帶，月球之旅開始了。", "第一人稱動畫 · 虛構任務"),
            ("穿過雲層", "從舷窗看出去，天空漸漸變黑。", "這是程式動畫，不是實拍"),
            ("回望地球", "我們繞著地球，準備前往月球。", "軌道不是停在空中"),
            ("奔向月球", "把數天旅程，壓縮成幾秒鐘。", "時間壓縮 · 距離不按比例"),
            ("準備下降", "月面越來越近，我們減速下降。", "假想登月 · 非 Artemis II"),
            ("你好，月球", "第一個版本完成，接著讓科學上船。", "下一站：從好看走向可信"),
        ],
        "zh-CN": [
            ("点火", "系好安全带，月球之旅开始了。", "第一人称动画 · 虚构任务"),
            ("穿过云层", "从舷窗看出去，天空渐渐变黑。", "这是程序动画，不是实拍"),
            ("回望地球", "我们绕着地球，准备前往月球。", "轨道不是停在空中"),
            ("奔向月球", "把数天旅程，压缩成几秒钟。", "时间压缩 · 距离不按比例"),
            ("准备下降", "月面越来越近，我们减速下降。", "假想登月 · 非 Artemis II"),
            ("你好，月球", "第一个版本完成，接着让科学上船。", "下一站：从好看走向可信"),
        ],
        "en": [
            ("IGNITION", "Strap in. Our journey to the Moon begins.", "FIRST-PERSON ANIMATION / FICTIONAL MISSION"),
            ("ABOVE THE CLOUDS", "Beyond the window, the sky fades to black.", "PROGRAMMATIC ANIMATION / NOT LIVE FOOTAGE"),
            ("EARTH IN THE WINDOW", "We circle Earth before departing for the Moon.", "ORBIT IS NOT HOVERING"),
            ("LUNAR TRANSFER", "Days of travel become seconds in this animation.", "TIME COMPRESSED / DISTANCES NOT TO SCALE"),
            ("POWERED DESCENT", "The surface approaches as our imagined lander slows.", "FICTIONAL LANDING / NOT ARTEMIS II"),
            ("HELLO, MOON", "First cut complete. Now let science join the crew.", "NEXT: FROM IMPRESSIVE TO TRUSTWORTHY"),
        ],
    },
    "science": {
        "zh-TW": [
            ("推進，不是魔法", "火箭向後噴氣，換來向前的動量。", "推進原理：動量守恆"),
            ("軌道，是持續下落", "飛得夠快，就能不斷繞地球下落。", "進入軌道需要足夠的橫向速度"),
            ("把航向交給引力", "引擎點火後，飛船能滑行很久。", "地月轉移 · 並非一直全速燃燒"),
            ("三十八萬公里", "月球平均距離，約三十八萬公里。", "平均 384,400 km · 數天旅程壓縮呈現"),
            ("安靜的下降", "真空不傳聲，下降仍要引擎減速。", "聲音是艙內旁白 · 月面幾乎沒有大氣"),
            ("六分之一的重量", "月球重力約為地球的六分之一。", "質量不變 · 重量減少 · 假想登月"),
        ],
        "zh-CN": [
            ("推进，不是魔法", "火箭向后喷气，换来向前的动量。", "推进原理：动量守恒"),
            ("轨道，是持续下落", "飞得够快，就能不断绕地球下落。", "进入轨道需要足够的横向速度"),
            ("把航向交给引力", "引擎点火后，飞船能滑行很久。", "地月转移 · 并非一直全速燃烧"),
            ("三十八万公里", "月球平均距离，约三十八万公里。", "平均 384,400 km · 数天旅程压缩呈现"),
            ("安静的下降", "真空不传声，下降仍要引擎减速。", "声音是舱内旁白 · 月面几乎没有大气"),
            ("六分之一的重量", "月球重力约为地球的六分之一。", "质量不变 · 重量减少 · 假想登月"),
        ],
        "en": [
            ("THRUST, NOT MAGIC", "Exhaust moves backward. The rocket gains forward momentum.", "PROPULSION / CONSERVATION OF MOMENTUM"),
            ("ORBIT IS FALLING", "With enough sideways speed, we keep falling around Earth.", "ORBIT REQUIRES SIDEWAYS VELOCITY"),
            ("LET GRAVITY GUIDE US", "After a burn, a spacecraft can coast for long stretches.", "LUNAR TRANSFER / NOT A CONTINUOUS FULL-POWER BURN"),
            ("384,400 KILOMETRES", "The Moon averages about three hundred eighty-four thousand kilometres away.", "AVERAGE 384,400 km / DAYS COMPRESSED TO SECONDS"),
            ("A QUIET DESCENT", "Vacuum carries no sound. Engines still slow a landing.", "VOICEOVER IS CABIN AUDIO / ALMOST NO LUNAR ATMOSPHERE"),
            ("ONE-SIXTH THE WEIGHT", "Lunar surface gravity is about one-sixth of Earth's.", "SAME MASS / LESS WEIGHT / FICTIONAL LANDING"),
        ],
    },
    "cinematic": {
        "zh-TW": [
            ("從地球開始的登月任務", "引擎噴氣交換動量，我們離開地球。", "01 / 點火 · 假想登月 · 推力來自動量交換"),
            ("把藍色地球留在身後", "加速切入軌道，是繞地球持續下落。", "02 / 入軌 · 橫向速度形成軌道 · 並非懸停"),
            ("在真空寂靜中遠航", "艙外真空不傳聲，熄火後靜靜滑行。", "03 / 轉移 · 原創配樂漸弱 · 平均 384,400 km"),
            ("數日後的新地平線", "真實航程需時數天，月球在眼前放大。", "04 / 接近 · 真實轉移需數天 · 時間壓縮非比例"),
            ("低重力下的動力下降", "反向點火減速，迎向六分之一重力。", "05 / 下降 · 月球重力約地球 1/6 · 真空不傳聲"),
            ("靜靜觸碰假想月面", "這是假想登月，獻給真實的探月航程。", "06 / 抵達 · 虛構登月 · Artemis II 繞月非登月"),
        ],
        "zh-CN": [
            ("任务，从地球开始", "向上，带着人类最古老的好奇心。", "01 / 离开 · 假想登月任务"),
            ("把世界留在窗外", "横向速度，让我们进入环绕轨道。", "02 / 入轨 · 不是悬停"),
            ("在寂静中远航", "熄火滑行，安静也是旅程的一部分。", "03 / 转移 · 原创配乐渐弱"),
            ("下一个地平线", "几天之后，月球迎面而来。", "04 / 接近 · 时间压缩、距离非比例"),
            ("不是坠落，是抵达", "精准减速，让下降变成安全抵达。", "05 / 动力下降 · 真空不传声"),
            ("为下一步留白", "这是想象的登月，不是绕月的重演。", "06 / 抵达 · Artemis II 是绕月任务"),
        ],
        "en": [
            ("EVERY MISSION STARTS HERE", "Upward, carrying humanity's oldest curiosity.", "01 / DEPARTURE / FICTIONAL LUNAR LANDING"),
            ("A WORLD OUTSIDE THE WINDOW", "Sideways speed carries us into orbit.", "02 / ORBIT / NOT HOVERING"),
            ("THE COURAGE TO COAST", "Engines off. Silence belongs in the journey too.", "03 / TRANSFER / ORIGINAL SCORE RECEDES"),
            ("ANOTHER HORIZON", "Days later, a new horizon fills the window.", "04 / APPROACH / TIME COMPRESSED / NOT TO SCALE"),
            ("ARRIVAL, NOT A FALL", "A controlled burn turns descent into arrival.", "05 / POWERED DESCENT / VACUUM CARRIES NO SOUND"),
            ("ROOM FOR WHAT COMES NEXT", "Our imagined landing is not a replay of Artemis Two.", "06 / ARRIVAL / ARTEMIS II IS A LUNAR FLYBY"),
        ],
    },
    "future": {
        "zh-TW": [
            ("早安，2046", "假如二十年後，我們住進月球基地。", "2046 科幻短片 · 並非技術預測"),
            ("咖啡，不准逃跑", "在軌道站，咖啡得待在密封杯裡。", "切換至軌道站 · 微重力，不是沒有引力"),
            ("月球上的跳躍", "回到月球，你仍會落地，只是更慢。", "月面低重力 ≠ 軌道微重力"),
            ("今天誰洗菜", "溫室需要水、光，還有可靠的循環。", "假想加壓溫室 · 資源必須管理"),
            ("外賣延遲一秒多", "光速很快，地月通話仍然有延遲。", "單程約 1.3 秒 · 不含網路處理"),
            ("地球，晚安", "技術可以想像，照顧彼此不能省略。", "故事結束 · 未來仍由我們共同選擇"),
        ],
        "zh-CN": [
            ("早安，2046", "假如二十年后，我们住进月球基地。", "2046 科幻短片 · 并非技术预测"),
            ("咖啡，不准逃跑", "在轨道站，咖啡得待在密封杯里。", "切换至轨道站 · 微重力，不是没有引力"),
            ("月球上的跳跃", "回到月球，你仍会落地，只是更慢。", "月面低重力 ≠ 轨道微重力"),
            ("今天谁洗菜", "温室需要水、光，还有可靠的循环。", "假想加压温室 · 资源必须管理"),
            ("外卖延迟一秒多", "光速很快，地月通话仍然有延迟。", "单程约 1.3 秒 · 不含网络处理"),
            ("地球，晚安", "技术可以想象，照顾彼此不能省略。", "故事结束 · 未来仍由我们共同选择"),
        ],
        "en": [
            ("GOOD MORNING, 2046", "Imagine living on the Moon twenty years from now.", "SCIENCE FICTION / NOT A TECHNOLOGY FORECAST"),
            ("COFFEE, STAY IN YOUR CUP", "At an orbital station, coffee needs a sealed cup.", "CUT TO ORBIT / MICROGRAVITY IS NOT NO GRAVITY"),
            ("THE LUNAR COMMUTE", "Back on the Moon, you still fall, just more slowly.", "LOW LUNAR GRAVITY IS NOT ORBITAL MICROGRAVITY"),
            ("WHO WASHES THE LETTUCE?", "Our imagined greenhouse needs light, water, and reliable recycling.", "FICTIONAL PRESSURISED GREENHOUSE / RESOURCES MATTER"),
            ("YOUR DELIVERY IS DELAYED", "Even light takes over a second to travel from Earth.", "ABOUT 1.3 SECONDS ONE WAY / BEFORE NETWORK DELAYS"),
            ("GOOD NIGHT, EARTH", "We can imagine technology. We must also care for each other.", "THE FUTURE IS A STORY WE CHOOSE TOGETHER"),
        ],
    },
}


def main():
    folder = ROOT / "content/plans"
    folder.mkdir(parents=True, exist_ok=True)
    for project, languages in SCRIPTS.items():
        for lang, rows in languages.items():
            plan = {"project": project, "lang": lang, "scenes": [
                {"duration": 5, "title": title, "narration": narration, "caption": caption}
                for title, narration, caption in rows
            ]}
            (folder / f"{project}.{lang}.json").write_text(
                json.dumps(plan, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
