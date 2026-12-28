from pathlib import Path

from dotenv import load_dotenv
from langchain.messages import HumanMessage, SystemMessage
from langchain_upstage import ChatUpstage

from prompts.templates import PROMPTS

load_dotenv(Path(__file__).resolve().parents[2] / ".env")


def convert_tone(text: str, target_audience: str) -> str:
    """Upstage solar-pro4 모델을 호출해 수신 대상에 맞는 말투로 변환합니다."""
    system_prompt = PROMPTS[target_audience]
    chat = ChatUpstage(model="solar-pro4")
    response = chat.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=text),
    ])
    return str(response.content).strip()
