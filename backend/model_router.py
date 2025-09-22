import os
from typing import Dict, Tuple

from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableLambda

try:
    from langchain_openai import ChatOpenAI
except Exception:
    ChatOpenAI = None  # optional


TREND_TO_PROMPT_AND_MODEL: Dict[str, Tuple[str, str]] = {
    "90s Saree": (
        "Edit the person in the uploaded photo to wear a classic 1990s Indian saree style. Keep identity, pose, and background natural. Emphasize soft draping, pastel tones, and subtle vintage film look.",
        os.environ.get("REPLICATE_MODEL_ID", "stability-ai/sdxl"),
    ),
    "Gemini Trend": (
        "Transform attire to a trendy Bollywood 'Gemini' look with vibrant dual-tone outfit, modern accessories, and soft studio lighting. Preserve face and scene realism.",
        os.environ.get("REPLICATE_MODEL_ID", "stability-ai/sdxl"),
    ),
    "Modern Lehenga": (
        "Replace clothing with a contemporary Indian lehenga, elegant embroidery, rich colors, realistic fabric texture, and cinematic lighting. Keep identity and environment intact.",
        os.environ.get("REPLICATE_MODEL_ID", "stability-ai/sdxl"),
    ),
}


def build_prompt(trend: str) -> Tuple[str, str]:
    base_prompt, model_id = TREND_TO_PROMPT_AND_MODEL.get(trend, TREND_TO_PROMPT_AND_MODEL["Modern Lehenga"])  # type: ignore[index]

    openai_key = os.environ.get("OPENAI_API_KEY")
    if openai_key and ChatOpenAI is not None:
        llm = ChatOpenAI(model=os.environ.get("OPENAI_MODEL", "gpt-4o-mini"), temperature=0.2)
        prompt_template = PromptTemplate(
            template=(
                "You are refining prompts for an image editing model.\n"
                "Input trend description: {trend_prompt}\n"
                "Return a single sentence, concise but detailed, suitable for an image-to-image edit preserving identity."
            ),
            input_variables=["trend_prompt"],
        )
        chain = prompt_template | llm | RunnableLambda(lambda x: x.content if hasattr(x, "content") else str(x))
        try:
            refined = chain.invoke({"trend_prompt": base_prompt})
            if isinstance(refined, str) and len(refined) > 0:
                base_prompt = refined.strip()
        except Exception:
            pass

    return base_prompt, model_id 