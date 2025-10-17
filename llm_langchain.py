import numpy as np
from enum import Enum
from typing import List, Dict, Any, Optional
from pprint import pprint
import warnings
import traceback
from langchain.prompts import ChatPromptTemplate
from langchain.schema import StrOutputParser
from langchain.schema.runnable import RunnablePassthrough
import re
import sys
import os
from time import time, sleep
from pydantic import SecretStr
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_core.rate_limiters import InMemoryRateLimiter

from langchain_mistralai import ChatMistralAI
from prompt import get_query_prompt, get_query_prompt_original

def get_object_extraction_prompt():
    prompt = '''You are an AI assistant that extracts referenced objects that are relevant to a natural language request. You will be given ONE natural language command at a time. The command will contain references to objects in the environment. Your task is to extract and list all objects referenced in the command in a bracket format. If there are no object references, output an empty list. Do not enclose your response with triple backticks. You should not have repeated objects in the output, unless they have different meaningful attributes such as color and size. Some objects must be inferred from the sentence structure and are indirectly referenced; if that is the case, generate direct object references from the indirect ones. The output objects should only belong to objects in this list [truck, car, bus, motorcycle, barrier, construction, ambulance, construction_worker, child, adult, police_officer, police, stroller, wheelchair, debris, trafficcone, bicycle_rack, trailer]. Here are some examples of the input and outputs:
Examples:
"""
Input: "park in front of the truck"
Output: ["truck"]

Input: "when the light turns green , park up behind that truck"
Output: ["truck"]

Input: "we need to park on the other side of the road behind that black car"
Output: ["car"]

Input: "see if there is more parking over there , near that white utility van , second from right to left in that row of parked cars"
Output: ["van", "car"]

Input: "Park next to the van"
Output: ["car"]

Input: "find a parking spot near the white truck"
Output: ["truck"]

Input: "that is rogers car over there , the blue one on the left . please find a parking spot nearby",
output: ["car"]

# Comment: The example below has plural cars, but go for singular.
Input: "park next to the white cars on the left up ahead",
output: ["car"]

Input: "park near that police officer standing further down the road"
Output: ["police_officer", "police"]

Input: "looks like there is an available parking spot on the other side of the street .   make a you - turn and park in front of the first car"
Output: ["car"]

"""
End Examples
'''
    return prompt

class LLMQueryHandler:

    def __init__(
            self):

        self.rate_limiter = InMemoryRateLimiter(
                requests_per_second=0.18, #1.2, # 5 seconds between requests
                check_every_n_seconds=0.1,
            )
        
        
        self.llm = ChatMistralAI(
            model="mistral-large-latest",
            mistral_api_key = SecretStr("Kt3ZYNObdESO7L0hoKjsJhBXzlbvvTqU"),
            temperature=0.0,
            random_seed=0,
            rate_limiter = self.rate_limiter,
            max_retries=10
        )

        self._setup_chains()


    def _set_up_thinking(self):
        
        return RunnablePassthrough()

    def _setup_chains(self):
        think = self._set_up_thinking()


        nav_prompt = ChatPromptTemplate.from_messages([
            ("system", "{prompt}"),
            ("human", "User Input: \n {query}")
        ])

        self.nav_chain = (
            nav_prompt 
            | self.llm 
            | think
            | StrOutputParser()
        )

        extract_prompt = ChatPromptTemplate.from_messages([
            ("system", "{prompt}"),
            ("human", "{query}")
        ])


        self.extract_chain = (
            extract_prompt 
            | self.llm 
            | think
            | StrOutputParser()
        )


    def generate_query(
            self,
            objects,
            input_query: str,
        ) -> str:
        prompt = get_query_prompt_original(objects)
        response = self.nav_chain.invoke({"prompt": prompt, "query": input_query})
        return response
     
    def extract_objects(self, input_query: str) -> List[str]:
        """Extract objects from natural language query"""

        result = None
        tries = 3
        while tries > 0:
            try:
                result = self.extract_chain.invoke({"prompt": get_object_extraction_prompt(), "query": input_query})
                return eval(result)
            except Exception as e:
                warnings.warn(f"Error extracting objects for statement '{input_query}': {e}")
                print("Retrying...")
                pprint(result)
                sleep(1)
                tries -= 1
        
        return []

    def __call__(self, *args, **kwargs):
        """Allow direct calling of generate_query"""
        return self.generate_query(*args, **kwargs)
    