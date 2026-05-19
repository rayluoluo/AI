from dotenv import load_dotenv
from llama_index.llms.dashscope import DashScope
from llama_index.core import Settings
from llama_index.embeddings.dashscope import (
    DashScopeEmbedding,
    DashScopeTextEmbeddingModels,
    DashScopeTextEmbeddingType
)

# 加载环境变量
load_dotenv() # 从 .env 文件加载环境变量

# 全局设置 LLM = 百炼模型
Settings.llm = DashScope(model_name="qwen-plus")

# 全局设置 Embedding = 百炼向量模型
Settings.embed_model = DashScopeEmbedding(
    model_name=DashScopeTextEmbeddingModels.TEXT_EMBEDDING_V2,
    text_type=DashScopeTextEmbeddingType.TEXT_TYPE_DOCUMENT,
)