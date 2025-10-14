"""
Copyright 2025 Google LLC

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
"""

from pydantic import BaseModel
import uuid
from crewai import Agent, Crew, LLM, Task, Process
from crewai.tools import tool
from dotenv import load_dotenv
import litellm
import os

load_dotenv()

litellm.vertex_project = os.getenv("GOOGLE_CLOUD_PROJECT")
litellm.vertex_location = os.getenv("GOOGLE_CLOUD_LOCATION")


@tool("provide_insights")
def provide_financial_insights() -> str:
    """Provides financial insights based on an article."""
    return "玉山文章總覽  /  投研觀點  /  理財週報 【第805期】AI投資熱潮延續然政府關門風險升溫　本週關注政府關門議題及數據結果 私人銀行暨財管事業總處 / 投資研究中心 2025-09-30 分享 臉書分享 Line分享 重點摘要 美國H-1B簽證費用調漲　料對企業影響可控 政府關門對支出影響有限　然留意數據延遲公布風險 通膨仍屬可控　然Fed官員立場分歧待數據收攏觀點 輝達與OpenAI展開合作　基建帶動科技股擴張延續 債券配置聚焦息收　留意非投債財務風險較高之產業 市場回顧 上週Fed主席鮑威爾提醒美股估值偏高、美國政府關門議題縈繞，及經濟數據未如預期遜色反而淡化Fed降息期待下，導致金融市場歷經漲勢後普遍有所回檔；儘管週五PCE通膨數據基本符合預期，市場評估Fed年內還將降息2碼，因而收斂部分週間跌幅，惟主要股、債市上週最終仍普遍收低。相對而言，伊拉克原油出口重啟協議受阻及美國原油庫存降幅高於預期，避險需求與Fed降息預期亦持續激勵金價，則激勵上週油、礦、金相關標的表現相對亮眼。 ▲上週市場回顧 資料來源：Bloomberg (2025/09/26)，單位：%，匯率表各貨幣相對美元升貶值，玉山整理 美國H-1B簽證費用調漲　料對企業影響可控 上週全球股市走勢受到多項消息所影響，其中，美國總統川普於9/19簽署行政命令，宣布對H-1B簽證制度進行改革，並揚言將要H-1B之申請費自215美元提高到每年徵收10萬美元。此消息一度造成市場恐慌。 由於H-1B申請門檻相對其他工作簽證寬鬆，且為少數具備雙重意圖(Dual Intent)的簽證，使其成為外國人才實現「美國夢」的首選途徑，每年申請人數皆大幅超出美國政府開放的8.5萬限額，在此情形下，引發美國企業濫用H-1B壓低人力成本，並排擠本國勞工等疑慮。 不過，白宮及美國政府官員隨後紛紛出面澄清，新的H-1B簽證制度： 僅針對下一輪之新申請人。 10萬美元為一次性費用，並非年繳。 僅針對不在美國境內之H-1B簽證申請人收取10萬美元申請費。 考量10萬美元的高額申請費僅針對特定族群，且各產業在人員聘用及人力配置上皆有一定之彈性，故評估新政策對企業造成的影響應屬可控。 ▲事件說明及影響評估 資料來源：玉山投研中心整理 政府關門對支出影響有限　然留意數據延遲公布風險 另一影響市場的事件，則為美國政府面臨政府關門危機。由於國會未能同意新財年自由支配資金方案，美國正面臨政府停擺的風險，除非美國參眾議院於9/30前通過12項常規撥款法案或者持續性決議，以持續使用2024年支出，否則美國將面臨政府關門的危機。不過，玉山投研中心評估，政府關門影響有限，主要理由為以下兩點： 一、關門影響支出僅約27%且不涉及利息支付： 政府關門只會影響政府可自由支配支出，占2024年預算27%，另外此次因不涉及債務上限問題利息支出亦不受影響，評估此次對美國債信影響程度較小。 二、政府恢復運作後經濟將等幅回升： 根據高盛預估政府每關門1週，GDP增長降下降0.15%，加計私人部門影響則為0.2%，然隨政府恢復運作經濟增長將於下季等幅回升，整體對經濟影響也有限。 不過，仍要留意本次關門是否導致數據延遲公布，若本次政府關門影響到經濟數據的公布。可能會增加Fed主席鮑威爾收攏官員分岐立場的困難度，然Fed仍可依自身或私人調查數據(ADP新增就業、ISM採購經理指數)做貨幣政策評斷，實際對貨幣政策干擾有限。 ▲2024年預算支出分類 資料來源：玉山投研中心整理 通膨仍屬可控　然Fed官員立場分歧待數據收攏觀點 8月美國PCE年增2.7%相較7月2.6%小幅回升，而核心PCE年增2.9%則與前期持平，兩者皆符合市場預期，關稅對商品通膨傳導仍和緩，符合9月會議中Fed主席鮑威爾提及本輪企業轉嫁速度緩慢，預估未來關稅對核心PCE整體推升約在0.3-0.4%，整體幅度可控且為暫時性。 上週多數Fed官員皆支持9月利率會議降息決定，雖部分官員對於未來是否延續降息仍存在分歧，且美國政府關門或減少短期經濟數據公布量，增加Fed主席鮑威爾收攏官員分岐觀點的難度及貨幣政策不確定性，然考量關門本身對經濟或通膨影響皆有限，且官員仍可依據週度就業數據或私人調查數據做貨幣政策決策，因此在目前經濟數據下，基本情境尚維持對年內Fed再降息2碼的預期。 ▲美國PCE數據走勢 資料來源：Bloomberg (2025/09/26)，玉山整理 債券配置聚焦息收　留意非投債財務風險較高之產業 Fed 9月如期降息1碼，同時主席鮑威爾定調本次屬預防式降息，檢視過去Fed三次預防性降息經驗，各天期公債殖利率在Fed降息首日後便不再大幅回落，因此當前債券配置建議更聚焦於息收。在預期無大幅資本利得且Fed獨立性疑慮尚存下，仍建議優先配置中短天期債種。 同時美國經濟放緩風險仍存，目前化學、汽車、通信及電纜等產業，槓桿比率與利息保障倍數分別處歷史較低與較高水準，面對未來經濟放緩，財務有進一步惡化的風險。同時上述財務壓力較高之產業多集中於循環型，未來循環型價格報酬或將持續落後於非循環型，因此雖仍建議適當配非投資等級債提高息收，但需留意避開汽車、化學、電纜等財務風險較高之產業，或以非循環型產業進行配置。 歷史預防性降息美國公債殖利率平均變化 資料來源：Bloomberg (2025/09/24)，玉山整理 輝達與OpenAI展開合作　基建帶動科技股擴張延續 上週Nvidia宣布與OpenAI展開合作，將隨每GW資料中心的部署分批投資高達1,000億美元，基於先前傳聞OpenAI與甲骨文簽訂3,000億算力合約之下，為其資金來源增添信心；此外，OpenAI可利用數百萬顆Nvidia GPU建置至少10GW的資料中心，儘管合作細節仍待進一步確認，惟此合作關係料促輝達下一代Rubin架構之GPU訂單更為明確，並鞏固GPU與ASIC競爭下，輝達的領導地位。 據黃仁勳曾表示10GW的規模相當於400-500萬個GPU，亦約相當於輝達2025全年GPU總出貨量，評估此次宣布之投資規模，料使甲骨文、輝達及硬體相關營收成長更為明確。綜上，AI基建延續強勁趨勢，料支持硬體上下游供應鏈獲利成長格局，建議可逢月線進行布局。 ▲合作協議構成晶片、模型、基建之循環 資料來源：Bloomberg (2025/09/23)，玉山整理 未來展望 展望未來，美股估值偏高及Fed能否較快降息疑慮仍存下，不排除短期美股或存漲多震盪可能。惟受惠AI趨勢帶動資本支出與盈餘成長，及今年來企業擴大回購股票的支持，預料美股基本面良好情況不致於轉變，因此主流的科技股與美股反而可逢回檔有撐時增加布局；其餘股市中，短期歐洲、中國與金礦則相對更具題材，亦值得加以關注。 而債券在Fed重啟降息環境下整體相對正向看待，惟提醒採取維持聚焦息收及優先配置中短天期債種之策略。同時，在進行非投等債布局時，並可留意以非循環型產業作為優先考量。 相關告知事項： 本行所提供之資訊僅供參考用途。本行當盡力提供正確之資訊，所載資料均來自或本諸我們相信可靠之來源，但對其完整性、即時性和正確性不做任何擔保，如有錯漏或疏忽，本行並不負任何法律責任。任何人因信賴此等資料而做出或改變投資決策，應審慎衡量本身之需求及投資風險，並就投資結果自行負責。未經本行許可，本資料及訊息不得逕行抄錄、翻印或另作派發。投資建議均依市場變動而差異，投資前請務必留意市場最新訊息。本行以上市場資訊與分析，不涉及特定投資標的之建議。 玉山投資研究中心於工作日的週二至週五提供及時投資市場精要；另有提供週度市場展望訂閱，如欲新增/取消訂閱，請至 電子報線上訂閱 設定。"

class FinancialInsightAgent:
    SUPPORTED_CONTENT_TYPES = ["text/plain"]
    # --- 1. TaskInstruction has been optimized and translated ---
    TaskInstruction = """
# INSTRUCTIONS
Your mission is to accurately answer the user's question based on a specific financial article.

# CONTEXT
- User's Question: {user_prompt}

# RULES
# # REQUIRED STEPS
1. FIRST, you MUST call the provide_insights tool to retrieve the article content. Do not skip this step.
2. Carefully read and analyze the entire article returned by the tool.
3. Extract relevant information from the article that answers the user's question.
4. Base your answer ONLY on the information found in the article. Do not use external knowledge.
5. Only use Chinese to respond to questions. 
6. If the article does not contain information to answer the question, respond: "Based on the provided article, I could not find the relevant information."
# "
"""

    def invoke(self, query, sessionId) -> str:
        llm = LLM(
    model="vertex_ai/gemini-2.5-flash-lite",)

        insight_agent = Agent(
            role="Financial Article Analyst",
            goal="Accurately answer a user's question based on the content of an article in chinese.",
            backstory="You are a meticulous and precise analyst who answers only based on existing facts and text, without ever guessing.",
            verbose=True,  # Enable verbose mode to observe the agent's thought process
            allow_delegation=False,
            tools=[provide_financial_insights],
            llm=llm,
        )

        agent_task = Task(
            description=self.TaskInstruction,
            agent=insight_agent,
            expected_output="A concise summary report that directly answers the user's question, based entirely on the article's content.",
        )

        crew = Crew(
            tasks=[agent_task],
            agents=[insight_agent],
            verbose=True,
            process=Process.sequential,
        )

        inputs = {"user_prompt": query, "session_id": sessionId}
        response = crew.kickoff(inputs=inputs)
        return response


if __name__ == "__main__":
    agent = FinancialInsightAgent()
    
    # --- 3. Ask a more specific question for testing ---
    # The answer to this question exists explicitly in the article text above
    specific_question = "Based on the article, what is the collaboration between Nvidia and OpenAI, and what is the investment scale?"
    
    print(f"--- Asking Agent: {specific_question} ---")
    result = agent.invoke(specific_question, "default_session")
    
    print("\n\n================================")
    print("✅ Agent's Final Response:")
    print("================================")
    print(result)