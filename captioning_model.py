from transformers import (
    PaliGemmaProcessor, 
    PaliGemmaForConditionalGeneration,
    Qwen2_5_VLForConditionalGeneration,
    Qwen2_5_VLProcessor,
    StopStringCriteria,
    StoppingCriteriaList,
    BitsAndBytesConfig
)
import torch
from PIL import Image
import requests
from typing import List, Optional, Union
import cv2
import imageio.v3 as iio
import os
from time import time
try:
    from vllm import LLM, SamplingParams, RequestOutput
except ImportError as e:
    print("VLLM not installed, ignoring dependency.")

class CaptioningModel:
    def __init__(self):
        pass

    def generate_captions(self, images: Union[List[torch.Tensor], torch.Tensor]) -> List[str]:
        pass

    @staticmethod
    def split_into_batches(lst, batch_size: int):
        for i in range(0, len(lst), batch_size):
            yield lst[i:i + batch_size]


class PaliGemmaHFBackend(CaptioningModel):
    def __init__(
            self,
            model_id = "google/paligemma2-3b-ft-docci-448",
            quantization: Optional[str] = "int4",
            batch_size: Optional[int] = 16
            ):

        self.model_id = model_id
        self.batch_size = batch_size
        
        if quantization == "int8":
            bnb_config = BitsAndBytesConfig(
                load_in_8bit=True,
            )
        elif quantization == "int4":
            bnb_config = BitsAndBytesConfig(
                load_in_4bit=True,
                bnb_4bit_quant_type="nf4",
            )
        elif quantization is None:
            bnb_config = None
        else:
            raise ValueError('Invalid quantization. Must either be int8, int4, or None.')


        self.processor = PaliGemmaProcessor.from_pretrained(model_id)
        self.model = PaliGemmaForConditionalGeneration.from_pretrained(
            model_id, 
            torch_dtype=torch.bfloat16, 
            device_map="auto",
            quantization_config=bnb_config,
            attn_implementation="flash_attention_2"
            )

        self.stopping_criteria = StoppingCriteriaList([StopStringCriteria(self.processor.tokenizer, '.')])

        self.prompt = "<image>caption en "

    def generate_captions(self, images):

        captions = []

        for batch in self.split_into_batches(images, self.batch_size): 

            start_time = time()  

            inputs = self.processor(
                batch, 
                [self.prompt]*len(batch), 
                self.prompt,
                return_tensors="pt").to("cuda")


            output = self.model.generate(
                **inputs, 
                # max_new_tokens=200
                stopping_criteria=self.stopping_criteria
                )

            caption_batch = self.processor.batch_decode(output, skip_special_tokens=True)
            caption_batch = [caption[len("caption en \n"):] for caption in caption_batch]

            captions.extend(caption_batch)


        return captions


class QwenHFBackend(CaptioningModel):
    def __init__(
            self,
            model_id = "Qwen/Qwen2.5-VL-3B-Instruct-AWQ",
            quantization: Optional[str] = "int4",
            batch_size: Optional[int] = 16
            ):

        self.model_id = model_id
        self.batch_size = batch_size


        self.processor = Qwen2_5_VLProcessor.from_pretrained(
            'Qwen/Qwen2.5-VL-3B-Instruct', 
            padding_side="left",
            )
        

  
        self.model = Qwen2_5_VLForConditionalGeneration.from_pretrained(
            "Qwen/Qwen2.5-VL-3B-Instruct",
            torch_dtype="auto",  # uses FP16 if possible
            device_map="auto",
            trust_remote_code=True,
        )

        self.stopping_criteria = StoppingCriteriaList([StopStringCriteria(self.processor.tokenizer, '.')])

        self.prompt = "Describe the {obj} in this image, using properties like type of object, color, material, shape, affordances, and other meaningful attributes. Provide the response in this format: “The <object name> is <type of object>, <color>, <material>, <shape>."

    def generate_captions(self, images, names: list[str]):

        messages = [[
            {
                "role": "user",
                "content": [
                    {
                        "type": "image",
                        "image": image,
                    },
                    {"type": "text", "text": self.prompt.format(obj=name)},
                ],
            }
        ] for image, name in zip(images, names)]

        prompts = [self.processor.apply_chat_template(
            message, tokenize=False, add_generation_prompt=True
        ) for message in messages]

        captions = []

        torch.backends.cuda.matmul.allow_tf32 = True
        for batch in self.split_into_batches(list(zip(images, prompts)), self.batch_size): 

            image_batch = [b[0] for b in batch]
            prompt_batch = [b[1] for b in batch]

            inputs = self.processor(
                images=image_batch, 
                text=prompt_batch,
                padding=True, 
                return_tensors="pt").to("cuda")
            
            output = self.model.generate(
                **inputs, 
                max_new_tokens=200
                )
            caption_batch = self.processor.batch_decode(output, skip_special_tokens=True)
            caption_batch = [caption.split('\nassistant\n')[1] for caption in caption_batch]

            captions.extend(caption_batch)


        return captions


class PaliGemmaVLLMBackend(CaptioningModel):
    def __init__(
            self,
            model_id="google/paligemma2-3b-ft-docci-448"
            ):
        self.model_id = model_id

        self.llm = LLM(
            model=model_id, 
            dtype=torch.bfloat16,
            cpu_offload_gb=16)

        self.prompt = "<image>caption en "

        self.sampling_params = self.llm.get_default_sampling_params()
        self.sampling_params.stop = '.'

    def generate_captions(self, images):
    
        inputs = [{
            "prompt": self.prompt,
            "multi_modal_data": {
                "image": image
            }
        } for image in images]

        outputs: List[RequestOutput] = self.llm.generate(inputs, sampling_params=self.sampling_params)

        for o in outputs:
            generated_text = o.outputs[0].text
            print(generated_text)


if __name__ == "__main__":
    
    images = []
    names = []

    image = Image.open('/home/pranav/Talk2Car/captioning/crops/5.jpg')
    images.append(image)
    names.append('vehicle')
    qwen = QwenHFBackend()

    captions = qwen.generate_captions(images, names)
    print(captions)