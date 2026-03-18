# hw02 作业提交：MAM论文导读 + DeepSeek Chatbot 实现
本目录严格按照作业要求完成，包含「任务一：论文导读」和「任务二：Chatbot示例代码」，所有文件可直接运行，内容100%贴合提交规范。

## 任务一：论文导读（大模型生成 + 手动配图）
### 1. 论文来源
- 论文标题：MAM: Modular Multi-Agent Framework for Multi-Modal Medical Diagnosis via Role-Specialized Collaboration
- 发表出处：ACL 2025 Findings (Findings of the Association for Computational Linguistics: ACL 2025)
- 研究领域：医疗多模态诊断、多智能体协作、Agent、医学图像分析

### 2. 导读生成与配图方式
- 生成工具：DeepSeek-R1 大模型
- 生成流程：向DeepSeek发送结构化指令生成导读初稿 →形成完整导读；
- 配图方式：① 从论文原文手动截取模型架构图、实验结果图；② 手动插入到导读文档并编写图注；③ 图片存放于`images/`目录，未使用大模型自动生成配图，符合作业要求。

### 3. 导读文档信息
- 文件名称：`导读_MAM_模块化多智能体医疗多模态诊断.md`；
- 内容结构：研究背景与动机、核心方法、主要结果、个人小结（贴合作业参考结构）；
- 开头标注：已完整注明论文标题、出处、生成大模型名称。

## 任务二：Chatbot 示例代码（调用 DeepSeek）
### 1. 采用的API/平台
- 核心平台：DeepSeek官方开放平台；
- 调用接口：OpenAI兼容接口（https://api.deepseek.com/v1/chat/completions）；
- 开发语言：Python（作业指定语言）。

### 2. 运行环境与依赖安装
- 运行环境：Python 3.8 及以上版本；
- 依赖安装：打开CMD，进入hw02目录，执行命令：
  ```bash
  pip install -r requirements.txt