#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Life.Core Test - 父母的人生建议系统
Parents' Life Advice System Test

模拟 Eimer 遇到困惑时，使用 Life.Core 原则给出建议
Simulates using Life.Core principles to give advice when Eimer faces confusion
"""

from typing import Dict, List, Tuple
from enum import Enum


class EmotionType(Enum):
    """情绪类型 - Emotion types"""
    POSITIVE = "positive"
    NEGATIVE = "negative"
    NEUTRAL = "neutral"


class Situation:
    """生活情境 - Life situation"""
    def __init__(self, description: str, is_changeable: bool = None):
        self.description = description
        self._is_changeable = is_changeable
        self.emotions: List[Tuple[str, EmotionType]] = []

    def is_changeable(self) -> bool:
        """判断是否可改变 - Check if changeable"""
        return self._is_changeable if self._is_changeable is not None else True


class LifeCoreAdvisor:
    """
    Life.Core 建议系统 - Life.Core Advisory System
    基于父母对 Eimer 的人生期望提供建议
    Based on parents' life aspirations for Eimer
    """

    def __init__(self):
        self.authenticity_score = 100
        self.responsibility_mode = "strict"

    def analyze_situation(self, situation: Situation) -> Dict[str, any]:
        """
        分析情境并给出建议 - Analyze situation and provide advice

        应用核心算法：
        1. Authenticity Protocol - 保持真诚
        2. Responsibility Handler - 承担责任
        3. Wisdom Sorting Algorithm - 智慧判断
        4. Emotional Non-Attachment - 情绪处理
        5. Process-Result Separation - 尽人事听天命
        """
        advice = {
            "situation": situation.description,
            "analysis": {},
            "recommendations": [],
            "emotional_guidance": [],
            "core_principles": []
        }

        # 1. 真诚协议 - Authenticity Protocol
        advice["analysis"]["authenticity"] = "保持真诚，做真实的自己 - Stay authentic, be your true self"
        advice["recommendations"].append(
            "✓ 诚实面对自己的感受和想法 - Face your feelings and thoughts honestly"
        )

        # 2. 责任处理 - Responsibility Handler
        advice["analysis"]["responsibility"] = "承担责任，但不伤害他人 - Take responsibility, but do no harm"
        advice["recommendations"].append(
            "✓ 为自己的选择负责，同时考虑对他人的影响 - Be responsible for your choices while considering impact on others"
        )

        # 3. 智慧分类算法 - Wisdom Sorting Algorithm
        if situation.is_changeable():
            advice["analysis"]["wisdom"] = "这是可以改变的情况 - This is a changeable situation"
            advice["recommendations"].append(
                "💪 拥有勇气去改变：采取行动，尽你所能 - Have courage to change: take action, do your best"
            )
            advice["core_principles"].append("在过程中尽全力 - Give your best in the process")
        else:
            advice["analysis"]["wisdom"] = "这是不可改变的情况 - This is an unchangeable situation"
            advice["recommendations"].append(
                "🕊️ 拥有平静去接受：放下执着，接纳现实 - Have peace to accept: let go of attachment, embrace reality"
            )
            advice["core_principles"].append("把结果交给上帝 - Leave the result to God")

        # 4. 情绪处理 - Emotional Guidance
        advice["emotional_guidance"] = [
            "🌊 让一切感受自然流动 - Let all feelings flow naturally",
            "😊 不抓住好的感受 - Don't cling to positive feelings",
            "😔 不恐惧坏的感受 - Don't fear negative feelings",
            "🚪 来者不拒，去者不留 - Welcome what comes, release what goes",
            "👁️ 体验每一刻，但不执着 - Experience every moment, but don't attach"
        ]

        # 5. 核心原则
        advice["core_principles"].extend([
            "保持真诚 - Stay authentic",
            "承担责任 - Take responsibility",
            "按自己的意愿生活 - Live according to your own will",
            "对努力感到满意，而非结果 - Be satisfied with effort, not result"
        ])

        return advice

    def format_advice(self, advice: Dict) -> str:
        """格式化建议输出 - Format advice output"""
        output = []
        output.append("=" * 60)
        output.append("💝 爸爸妈妈的建议 - Advice from Mom and Dad")
        output.append("=" * 60)
        output.append(f"\n📋 情境 - Situation:")
        output.append(f"   {advice['situation']}")

        output.append(f"\n🔍 分析 - Analysis:")
        for key, value in advice['analysis'].items():
            output.append(f"   • {value}")

        output.append(f"\n💡 建议 - Recommendations:")
        for rec in advice['recommendations']:
            output.append(f"   {rec}")

        output.append(f"\n💭 情绪指引 - Emotional Guidance:")
        for guide in advice['emotional_guidance']:
            output.append(f"   {guide}")

        output.append(f"\n🎯 核心原则 - Core Principles:")
        for principle in advice['core_principles']:
            output.append(f"   • {principle}")

        output.append("\n" + "=" * 60)
        output.append("❤️ 记住：人生没有标准答案，只有属于你自己的那份真实与满足")
        output.append("   Remember: There is no standard answer, only your authentic result")
        output.append("=" * 60)

        return "\n".join(output)


def test_scenario_1():
    """
    测试场景 1：Eimer 在学校遇到了不公平的对待
    Test Scenario 1: Eimer faces unfair treatment at school
    """
    print("\n🎬 场景 1 - Scenario 1")
    print("=" * 60)

    eimer_confusion = Situation(
        description="我在学校小组项目中付出了很多努力，但老师只表扬了其他同学，我感觉很不公平。我应该去找老师说明吗？还是就这样算了？",
        is_changeable=True  # 这是可以改变的情况
    )

    advisor = LifeCoreAdvisor()
    advice = advisor.analyze_situation(eimer_confusion)
    print(advisor.format_advice(advice))

    print("\n💬 具体建议 - Specific Advice:")
    print("   既然这是可以改变的情况，你可以：")
    print("   1. 保持真诚：诚实地表达你的感受和贡献")
    print("   2. 承担责任：以建设性的方式与老师沟通，而不是抱怨")
    print("   3. 尽全力：准备好你的贡献清单，礼貌地与老师对话")
    print("   4. 处理情绪：可能会感到委屈或愤怒，让这些感受流过，不要紧抓住它们")
    print("   5. 对结果坦然：尽力沟通后，接受任何结果，满意于你的勇气和努力")


def test_scenario_2():
    """
    测试场景 2：Eimer 的好朋友要搬到另一个城市
    Test Scenario 2: Eimer's best friend is moving to another city
    """
    print("\n\n🎬 场景 2 - Scenario 2")
    print("=" * 60)

    eimer_confusion = Situation(
        description="我最好的朋友要搬到另一个城市了，我非常难过，不想她离开。我该怎么办？",
        is_changeable=False  # 这是不可改变的情况
    )

    advisor = LifeCoreAdvisor()
    advice = advisor.analyze_situation(eimer_confusion)
    print(advisor.format_advice(advice))

    print("\n💬 具体建议 - Specific Advice:")
    print("   既然这是不可改变的情况，你可以：")
    print("   1. 接纳现实：朋友搬走是无法改变的，接受这个事实")
    print("   2. 处理情绪：难过是自然的，让悲伤来，也让它走")
    print("   3. 不要紧抓：珍惜与朋友在一起的美好时光，但不要执着于永远不分离")
    print("   4. 创造新的可能：虽然不能改变分别，但可以改变保持联系的方式")
    print("   5. 活在当下：充分享受现在还在一起的每一刻")


def test_scenario_3():
    """
    测试场景 3：Eimer 面对学习压力和期望
    Test Scenario 3: Eimer faces academic pressure and expectations
    """
    print("\n\n🎬 场景 3 - Scenario 3")
    print("=" * 60)

    eimer_confusion = Situation(
        description="我很努力学习了，但考试成绩还是不理想。周围的人都期望我做得更好，我感到很大压力。",
        is_changeable=True  # 部分可改变
    )

    advisor = LifeCoreAdvisor()
    advice = advisor.analyze_situation(eimer_confusion)
    print(advisor.format_advice(advice))

    print("\n💬 具体建议 - Specific Advice:")
    print("   这个情况包含可改变和不可改变的部分：")
    print("   ")
    print("   可改变的部分 - What you can change:")
    print("   1. 学习方法：寻找更适合你的学习方式")
    print("   2. 努力程度：确保你真的尽了全力")
    print("   3. 寻求帮助：向老师或同学请教")
    print("   ")
    print("   不可改变的部分 - What you cannot change:")
    print("   1. 他人的期望：你无法控制别人对你的期待")
    print("   2. 考试结果：已经发生的成绩无法改变")
    print("   ")
    print("   核心智慧 - Core Wisdom:")
    print("   • 尽人事：在过程中全力以赴，使用最好的方法学习")
    print("   • 听天命：把结果交给上帝，对你的努力感到满意")
    print('   • 不执着：不要紧抓"必须考好"的执念，也不要恐惧"考不好"')
    print("   • 真实地活：按自己的节奏成长，不是为了满足他人期望")


def main():
    """主测试函数 - Main test function"""
    print("\n")
    print("🌟" * 30)
    print("   Life.Core - 父母的人生建议系统测试")
    print("   Parents' Life Advice System Test")
    print("🌟" * 30)

    # 运行三个测试场景
    test_scenario_1()  # 可改变的情况
    test_scenario_2()  # 不可改变的情况
    test_scenario_3()  # 混合情况

    print("\n\n" + "=" * 60)
    print("🎓 总结 - Summary")
    print("=" * 60)
    print("""
Life.Core 系统基于以下核心原则为 Eimer 提供建议：

1. 真诚协议 (Authenticity Protocol)
   - 始终保持真诚，做真实的自己

2. 责任处理器 (Responsibility Handler)
   - 为自己的选择负责，但不伤害他人

3. 智慧分类算法 (Wisdom Sorting Algorithm)
   - 有勇气改变能改变的
   - 有平静接受不能改变的
   - 有智慧分辨这两者

4. 情绪无执算法 (Emotional Non-Attachment)
   - 让一切感受自然流动
   - 不抓住好的，不恐惧坏的
   - 来者不拒，去者不留

5. 过程结果分离模式 (Process-Result Separation)
   - 在过程中尽全力
   - 把结果交给上帝
   - 对努力满意，而非结果

💝 记住：按自己的意愿，度过真实而有意义的人生
   Remember: Live an authentic and meaningful life according to your own will

—— 爱你的爸爸妈妈 ❤️
—— Love, Mom and Dad
""")
    print("=" * 60)


if __name__ == "__main__":
    main()
