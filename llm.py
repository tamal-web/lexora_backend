from typing import List

import config as cfg
from agent_tools import tools
from langchain_core.messages import AnyMessage
from langchain_openai import ChatOpenAI

# from openai import OpenAI

# update: Moved from OpenAI to ChatOpenAI: this lead to usage of (AnyMessage, HumanMessage, AIMessage as interface) and reduced code in the llm_client code to connect to the llm

# Although i Could have made the same parameters like the old chat function (like using user:str) which could have avoided me using the AnyMessage, it was still required to the invoke() method in the openaiClient

# old client
# openaiClient = OpenAI(base_url=cfg.LM_STUDIO_BASE_URL, api_key=cfg.LM_STUDIO_API_KEY)
openaiClient = ChatOpenAI(
    base_url=cfg.LM_STUDIO_BASE_URL,
    api_key=cfg.LM_STUDIO_API_KEY,
    model="qwen2.5:0.5b",
    temperature=0.8,
)
openaiClientTools = openaiClient.bind_tools(tools)


def chat(messages: List[AnyMessage]):
    return openaiClient.invoke(messages)


# def chat(
#     user: str,
#     system: str = "You are an helpful AI assistant",
#     temperature: float = 0.8,
#     max_tokens: int = 4096,
# ) -> str:
#     result = openaiClient.chat.completions.create(
#         model="qwen2.5:0.5b",
#         messages=[
#             {"role": "system", "content": system},
#             {"role": "user", "content": user},
#         ],
#         temperature=temperature,
#         max_tokens=max_tokens,
#     )
#     return result.choices[0].message.content or ""
