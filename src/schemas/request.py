from pydantic import BaseModel, Field
from typing import Optional

class ResearchRequest(BaseModel):
    user_id: str = Field(..., description="合法的用户ID", min_length=2)
    topic: str = Field(..., description="调研的核心业务主题", min_length=2)
    new_preference: Optional[str] = Field(None, description="动态注入的用户个性化偏好约束，例如：'喜欢表格排版'")