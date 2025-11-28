from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableLambda
from langchain_core.messages import AIMessage
from pydantic import BaseModel, Field

from typing import List, Dict, Set
import re

from app.service.provider import get_llm
from app.config import settings
    
class CategoryJsonParser(BaseModel):
    category: str = Field(
        description="категория заявки, только из этого списка ('Ошибка', 'Критическая ошибка', 'Жалоба', 'Консультация', 'Прочее'); "
    )
    priority: str = Field(
        description="приоритет заявки только из этого списка (низкий / средний / высокий);"
    )
    color: str = Field(
        description="тональность заявки только из этого списка (грубое, нейтральное, лояльное)"
    )


class CategoryChain:
    def __init__(self, model_name: str = settings.OLLAMA_MODEL) -> None:
        self.model = get_llm()
        self.security_check = JsonOutputParser(pydantic_object=CategoryJsonParser)
    

    def __clean_think_tags(self, message: str | AIMessage) -> str:
        if hasattr(message, "content"):
            text = message.content
            cleaned_text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL)
            message.content = cleaned_text
            return message
    
    def __security_check_llm(
        self,
    ) -> PromptTemplate:
        prompt = PromptTemplate(
            template="""
            Ты ассистент помощник, твоя задача распределять заявку по категориям,
            короткое описание заявки - категория заявки
            приоритет заявки
            и тональность заявки

            ниже сама тема запроса и вопрос
            {query}
            
            {format_instuction}
            """,
            input_variables=["query"],
            partial_variables={
                "format_instuction": self.security_check.get_format_instructions()
            },
        )
        return prompt
    
    def get_appeal_category(self, query: str) -> Dict[str, str]:
        prompt = self.__security_check_llm()
        chain = (
            prompt
            | self.model
            | RunnableLambda(self.__clean_think_tags)
            | self.security_check
        )
        result = chain.invoke({"query": query})
        result["query"] = query
        return result
    

chain = CategoryChain(model_name=settings.OLLAMA_MODEL)
