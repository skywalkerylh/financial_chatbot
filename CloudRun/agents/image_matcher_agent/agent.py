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


@tool("provide_fig")
def provide_fig() -> str:
    """Provides financial insights based on an article."""
    return "fig"

class FinancialInsightAgent:
    SUPPORTED_CONTENT_TYPES = ["text/plain"]
    # --- 1. TaskInstruction has been optimized and translated ---
    TaskInstruction = """
# INSTRUCTIONS
您的任務是根據日期或文字描述，從資料庫中擷取最相關的圖片。

# CONTEXT
- 日期或時間: `{datetime}`

# EXECUTION RULES
1. 仔細閱讀日期描述，回傳最相關的圖片
"""


    def invoke(self, query, sessionId) -> str:
        llm = LLM(
    model="vertex_ai/gemini-2.5-flash-lite",)

        insight_agent = Agent(
            role="Financial Figure Matcher",
            goal="您的任務是根據日期，從資料庫中擷取對應圖片。",
            backstory= "you are an assitant that extract image from database based on dates",
            verbose=True,  # Enable verbose mode to observe the agent's thought process
            allow_delegation=False,
            tools=[provide_fig],
            llm=llm,
        )

        agent_task = Task(
            description=self.TaskInstruction,
            agent=insight_agent,
            expected_output="A figure that directly matches the financial summary",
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
    specific_question = {"datetime":"10/14"}
    
    print(f"--- Asking Agent: {specific_question} ---")
    result = agent.invoke(specific_question, "default_session")
    
    print("\n\n================================")
    print("✅ Agent 最終的回答:")
    print("================================")
    print(result)
