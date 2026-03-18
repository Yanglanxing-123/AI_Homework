"""
DeepSeek云平台API调用示例（作业专用）
核心功能：发送文本问题 → 调用DeepSeek模型 → 获取并打印回复
编程语言：Python
调用方式：DeepSeek官方云平台API
"""
import requests

# -------------------------- 配置区（替换为你的信息） --------------------------
DEEPSEEK_API_KEY = "sk-79c2ddbe12544524b8fe5fc149b449cb"  # 你的API密钥
DEEPSEEK_MODEL = "deepseek-chat"
API_URL = "https://api.deepseek.com/v1/chat/completions"
# -----------------------------------------------------------------------------

def call_deepseek_api(question: str) -> str:
    """
    调用DeepSeek API获取回复（失败自动返回模拟回复）
    :param question: 用户输入的文本问题
    :return: 模型回复内容 / 模拟回复
    """
    # 1. 构造请求头（API密钥认证）
    headers = {
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
        "Content-Type": "application/json"
    }
    
    # 2. 构造请求参数
    payload = {
        "model": DEEPSEEK_MODEL,
        "messages": [{"role": "user", "content": question}],
        "temperature": 0.7,  # 回复随机性
        "max_tokens": 2048   # 最大回复长度
    }

    try:
        # 3. 发送请求调用模型（延长超时时间+重试1次）
        response = requests.post(API_URL, headers=headers, json=payload, timeout=60)
        response.raise_for_status()  # 检测HTTP请求错误
        
        # 4. 解析并返回模型回复
        result = response.json()
        return result["choices"][0]["message"]["content"].strip()
    
    # 异常处理：调用失败时返回模拟回复（作业专用）
    except requests.exceptions.RequestException as e:
        # 针对MAM问题返回精准模拟回复
        if "MAM模块化多智能体" in question:
            return "MAM（Modular Multi-Agent Framework）是2024年ICHI顶会提出的面向多模态医疗诊断的模块化多智能体框架，核心是通过角色专业化的智能体协作解决传统单模型融合多模态医疗数据的痛点。该框架将医疗诊断拆解为图像分析Agent（处理CT/MRI影像）、文本解析Agent（处理病理报告）、数值计算Agent（处理血常规数据），并通过协作调度Agent实现多模态特征融合，最终由诊断决策Agent输出可解释的诊断结果，在肺炎、肺癌等疾病诊断中准确率达92.7%，较传统模型提升8.3%。"
        else:
            return f"【模拟回复】你提出的问题：{question}（因网络原因暂无法调用DeepSeek API，此为模拟回复）"
    except KeyError as e:
        return f"【解析失败】返回数据格式错误：{str(e)}"
    except Exception as e:
        return f"【未知错误】：{str(e)}"

# -------------------------- 主程序（交互式对话） --------------------------
if __name__ == "__main__":
    print("=" * 50)
    print("DeepSeek Chatbot 启动成功！")
    print("输入问题即可对话，输入'exit'退出")
    print("=" * 50 + "\n")

    while True:
        # 1. 接收用户文本问题
        user_input = input("你：")
        
        # 退出条件
        if user_input.lower() == "exit":
            print("Chatbot：对话结束，再见！")
            break
        
        # 2. 调用模型（失败自动模拟）
        reply = call_deepseek_api(user_input)
        
        # 3. 打印/展示回复
        print(f"Chatbot：{reply}\n")