import os
from dotenv import load_dotenv
from openai import OpenAI
from dataclasses import asdict
import json

# 加载项目根目录的.env
load_dotenv()

client = OpenAI(
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("LLM_BASE_URL")
)

# 测试函数
def test_connection():
    response = client.responses.create(
        model=os.getenv("LLM_MODEL"),
        input="请用一句话介绍你自己。"
    )
    
    print(response.output_text)

# JSON化函数
def prepare_network_data(device,check_results) -> str:
    device_data = asdict(device)
    data = {
        "device": device_data,
        "check_results": check_results
    }

    return json.dumps(data,ensure_ascii=False,indent=2)

# JSON校验函数
def validate_ai_result(response_text: str) -> dict | None:
    required_fields = {"hostname",
                       "summary",
                       "issues",
                       "recommendations"}
    
    issue_fields = {"severity",
                    "description",
                    "impact",
                    "recommendation"}
    try:
        result = json.loads(response_text)
        
        if not isinstance(result, dict):
            raise ValueError(f"AI返回的数据不是字典: {type(result)}")
        
        missing = required_fields - set(result.keys())
        if missing:
            raise ValueError(f"AI返回的数据缺少必要字段: {missing}")
        
        if not isinstance(result["hostname"], str):
            raise ValueError("hostname 必须是字符串")

        if not isinstance(result["summary"], str):
            raise ValueError("summary 必须是字符串")

        if not isinstance(result["issues"], list):
            raise ValueError("issues 必须是列表")

        if not isinstance(result["recommendations"], list):
            raise ValueError("recommendations 必须是列表")
        
        # 检查 issues 内部结构
        for issue in result["issues"]:
            if not isinstance(issue, dict):
                raise ValueError("issues 中的每个元素必须是字典")

            missing_issue_fields = issue_fields - set(issue.keys())

            if missing_issue_fields:
                raise ValueError(
                    f"问题描述缺少字段: {missing_issue_fields}"
                )
        return result
    except (json.JSONDecodeError,TypeError) as e:
        print(f"JSON解析失败:{e}")
        return None
    except ValueError as e:
        print(e)
        return None
    
    
# 大模型分析函数
def analyze_network(device_json: str) -> dict:
    prompt = f"""
    你是一名资深网络工程师，请分析以下网络设备数据。

    设备数据：
    {device_json}

    请从以下几个方面分析：
    1. 设备基本信息
    2. 接口状态
    3. BGP配置
    4. 配置问题及风险
    5. 优化建议

    输出格式要求：
    1. 只输出合法 JSON。
    2. 不要输出 Markdown 代码块标记(例如 ```json)。
    3. 固定输出 hostname、summary、issues、recommendations 四个字段。
    4. 每个问题包含 severity、description、impact、recommendation。
    5. 不得把推测当作已经确认的事实，缺少数据时明确标注。
    """
    response = client.responses.create(
        model=os.getenv("LLM_MODEL"),
        input=prompt
    )    

    response_text = response.output_text
    result = validate_ai_result(response_text)
    return result



if __name__ == "__main__":
    test_connection()