from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # 强制要求的云端粮草
    TAVILY_API_KEY: str
    HUGGINGFACEHUB_API_TOKEN: str
    
    # 本地端侧默认配置（如果 .env 没写，就用这个默认值）
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    
    # 隐私保护开关
    OTEL_SDK_DISABLED: str = "true"

    # 绑定根目录的 .env 文件
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

# 实例化全局配置对象，供整个 src 目录下的微服务调用
settings = Settings()