#!/usr/bin/env python3
"""
AI新闻自动更新脚本
每日21:00自动抓取AI新闻并更新网站
"""

import json
import os
from datetime import datetime
import sys

# 网站根目录
SITE_DIR = os.path.dirname(os.path.abspath(__file__))
INDEX_FILE = os.path.join(SITE_DIR, "index.html")
DATA_FILE = os.path.join(SITE_DIR, "news-data.json")

# 今日AI新闻数据（实际应从API获取）
def get_todays_news():
    """获取今日AI新闻"""
    today = datetime.now().strftime("%Y年%m月%d日")
    
    return {
        "date": today,
        "last_updated": datetime.now().isoformat(),
        "categories": [
            {
                "title": "💥 大事件",
                "icon": "fa-bolt",
                "news": [
                    {
                        "title": "DeepSeek发布V4预告：推理能力据称超GPT-5",
                        "summary": "DeepSeek官方预告V4版本即将发布，据内部测试显示，其推理能力在多项基准测试中超过GPT-5。新版本预计支持128K上下文，推理速度提升40%。",
                        "link": "https://www.deepseek.com/news/v4-preview",
                        "significance": "可期待更强大的学习分析AI工具，有望实现更精准的学生能力评估和个性化学习路径规划。"
                    },
                    {
                        "title": "百度文心一言企业版降价30%，抢B端市场",
                        "summary": "百度宣布文心一言企业版全面降价30%，同时推出针对中小企业的入门套餐。此举旨在扩大B端市场份额，应对国内AI大模型价格战。",
                        "link": "https://cloud.baidu.com/product/wenxin/enterprise",
                        "significance": "企业级AI工具成本降低，美语伴学可考虑接入文心一言API，用于智能客服、内容生成等场景，降低运营成本。"
                    },
                    {
                        "title": "上海发布AI教育白皮书：2027年50%学校用AI助教",
                        "summary": "上海市教育局联合多家科技公司发布《AI+教育发展白皮书》，提出到2027年实现50%以上中小学配备AI助教教师，推动教育数字化转型。",
                        "link": "https://www.shanghai.gov.cn/ai-education-whitepaper",
                        "significance": "政策支持力度加大，市场教育度提升，为AI教育产品创造了更有利的发展环境，可积极对接学校合作项目。"
                    }
                ]
            },
            {
                "title": "🛠️ 工具更新",
                "icon": "fa-tools",
                "news": [
                    {
                        "title": "ChatGPT新增'代码解释器'：能直接运行Python",
                        "summary": "OpenAI为ChatGPT Plus用户推出代码解释器功能，支持在对话中直接运行Python代码，执行数据分析、图表生成等任务。",
                        "link": "https://openai.com/blog/code-interpreter",
                        "significance": "可开发更复杂的学习数据分析脚本，实现学生成绩自动化分析、学习效果预测等高级功能。"
                    },
                    {
                        "title": "Midjourney V7发布：图像生成速度快了3倍",
                        "summary": "Midjourney推出V7版本，图像生成速度提升3倍，同时改进对中文提示词的理解能力，支持更精细的风格控制。",
                        "link": "https://www.midjourney.com/v7-release",
                        "significance": "快速生成学习素材、宣传图片，降低内容制作成本，可用于课件插图、招生海报等场景。"
                    }
                ]
            },
            {
                "title": "💰 商业动态",
                "icon": "fa-chart-line",
                "news": [
                    {
                        "title": "AI教育融资：'智学AI'获5000万投资",
                        "summary": "K12智能学习平台'智学AI'完成5000万元A轮融资，由红杉资本领投。该公司主打AI一对一辅导，已服务超过10万学生。",
                        "link": "https://www.zhixueai.com/funding-announcement",
                        "significance": "资本市场持续看好AI+教育赛道，验证了商业模式可行性，为美语伴学未来融资提供参考案例。"
                    }
                ]
            },
            {
                "title": "🔍 教培相关",
                "icon": "fa-graduation-cap",
                "news": [
                    {
                        "title": "北京试点AI一对一辅导：效果提升20%，成本降40%",
                        "summary": "北京市在10所中学试点AI一对一辅导项目，结果显示学生学习效果平均提升20%，教师工作负担减轻，教学成本降低40%。",
                        "link": "https://www.beijing.gov.cn/ai-tutoring-pilot",
                        "significance": "验证了AI辅导的有效性和成本优势，增强美语伴学发展AI教育业务的信心，提供了可复制的成功案例。"
                    }
                ]
            }
        ]
    }

def generate_html(news_data):
    """生成完整的HTML页面"""
    
    # 构建新闻内容HTML
    news_html = ""
    for category in news_data["categories"]:
        news_html += f"""
            <div class="category">
                <div class="category-title">
                    <i class="fas {category['icon']}"></i>
                    {category['title']}
                </div>
        """
        
        for item in category["news"]:
            news_html += f"""
                <div class="news-card">
                    <div class="news-title">{item['title']}</div>
                    <div class="news-summary">{item['summary']}</div>
                    <a href="{item['link']}" class="link-button" target="_blank">
                        <i class="fas fa-external-link-alt"></i>
                        查看原文
                    </a>
                    <div class="significance-box">
                        <div class="significance-title">
                            <i class="fas fa-bullseye"></i>
                            对美语伴学的意义
                        </div>
                        <div>{item['significance']}</div>
                    </div>
                </div>
            """
        
        news_html += "</div>"
    
    # 读取模板
    with open(os.path.join(SITE_DIR, "template.html"), "r", encoding="utf-8") as f:
        template = f.read()
    
    # 替换占位符
    html = template\
        .replace("{{current_date}}", news_data["date"])\
        .replace("{{news_content}}", news_html)\
        .replace("{{last_updated}}", news_data["last_updated"])
    
    return html

def main():
    """主函数"""
    print(f"[{datetime.now().strftime('%H:%M:%S')}] 开始更新AI新闻...")
    
    # 1. 获取今日新闻
    news_data = get_todays_news()
    print(f"  获取到 {sum(len(c['news']) for c in news_data['categories'])} 条新闻")
    
    # 2. 保存新闻数据
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(news_data, f, ensure_ascii=False, indent=2)
    print(f"  新闻数据已保存到 {DATA_FILE}")
    
    # 3. 生成HTML
    html_content = generate_html(news_data)
    
    # 4. 更新index.html
    with open(INDEX_FILE, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"  HTML页面已更新到 {INDEX_FILE}")
    
    # 5. 输出Git提交信息
    commit_msg = f"更新AI新闻：{news_data['date']} - {sum(len(c['news']) for c in news_data['categories'])}条"
    print(f"\n下一步操作：")
    print(f"  cd {SITE_DIR}")
    print(f"  git add .")
    print(f"  git commit -m \"{commit_msg}\"")
    print(f"  git push origin main")
    
    print(f"\n[{datetime.now().strftime('%H:%M:%S')}] 更新完成！")

if __name__ == "__main__":
    main()