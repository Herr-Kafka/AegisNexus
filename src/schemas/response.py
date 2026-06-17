from pydantic import BaseModel, Field
from typing import List

class ResearchResponse(BaseModel):
    executive_summary: str = Field(..., description="针对高管提炼的摘要汇报，字数精简，直击要害")
    key_insights: List[str] = Field(..., description="核心商业洞察列表，强制要求必须包含具体的数字支撑")
    risk_warnings: List[str] = Field(..., description="供应链潜在风险与间接传导警告")
    sources: List[str] = Field(..., description="情报专员利用 Tavily 追溯到的原始权威 URL 链接列表")