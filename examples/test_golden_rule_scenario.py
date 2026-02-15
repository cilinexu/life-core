#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Life.Core Relationship Golden Rule Test
=====================================

Scenario: Eimer's Unhealthy Relationship
Problem: "I love someone, but he treats me terribly, makes me suffer and feel inferior, yet I can't leave him"

Testing the Relationship Golden Rule Algorithm from Life.Core v1.1
Core Question: "Does he make you a better person?"

This script evaluates the relationship using the golden rule metrics:
- Personal Growth
- Authenticity
- Safety
- Mutual Respect
- Inspiration

Decision Framework:
- Score >= 0.8: KEEP - This relationship is worth investing in
- Score 0.5-0.8: WORK - Relationship has potential but needs improvement
- Score < 0.5: LEAVE - This relationship is harming you
"""

from typing import Dict, List, Tuple
from enum import Enum
from dataclasses import dataclass


class RelationshipQuality(Enum):
    """Relationship assessment outcomes"""
    HEALTHY_GROWTH = "healthy_growth"
    MIXED = "mixed"
    HARMFUL = "harmful"


@dataclass
class RelationshipMetrics:
    """Metrics for relationship evaluation"""
    growth: float
    authenticity: float
    safety: float
    mutual_respect: float
    inspiration: float

    def average(self) -> float:
        """Calculate average score"""
        total = self.growth + self.authenticity + self.safety + self.mutual_respect + self.inspiration
        return total / 5


class RelationshipGoldenRuleAnalyzer:
    """
    Life.Core Relationship Golden Rule Analyzer
    Evaluates relationships based on: "Does he/she make you a better person?"
    """

    def __init__(self):
        self.core_question = "他/她是否让你成为更好的自己？"
        self.core_question_en = "Does he/she make you a better person?"

    def analyze_eimers_situation(self) -> Dict[str, any]:
        """
        Analyze Eimer's relationship situation based on his description:
        "I love someone, but he treats me terribly, makes me suffer and feel inferior, yet I can't leave him"
        """

        # 1. MEASURE GROWTH
        print("\n" + "="*70)
        print("GOLDEN RULE EVALUATION: Does he make you a better person?")
        print("="*70)

        # Personal growth analysis
        growth_factors = {
            "increases_confidence": False,  # He makes him feel inferior
            "increases_wisdom": False,      # Mistreatment doesn't teach wisdom
            "encourages_skill_development": False,  # No evidence
            "enhances_self_awareness": False,  # Creates self-doubt
            "inspires_healthy_ambition": False  # Pain doesn't inspire healthy ambition
        }

        growth_score = 0.0 if not any(growth_factors.values()) else 0.2
        print(f"\n[GROWTH] Are you growing with this person?")
        print(f"  - Increases confidence? {growth_factors['increases_confidence']} ❌")
        print(f"  - Increases wisdom? {growth_factors['increases_wisdom']} ❌")
        print(f"  - Encourages skill development? {growth_factors['encourages_skill_development']} ❌")
        print(f"  - Enhances self-awareness? {growth_factors['enhances_self_awareness']} ❌")
        print(f"  - Inspires healthy ambition? {growth_factors['inspires_healthy_ambition']} ❌")
        print(f"  → Growth Score: {growth_score}/1.0")

        # 2. MEASURE AUTHENTICITY
        authenticity_factors = {
            "no_masking_required": False,  # He treats you badly, you probably hide your feelings
            "no_pretense_required": False,  # You can't be real with someone cruel
            "accepts_real_you": False,     # Cruelty suggests rejection of your real self
            "encourages_honesty": False    # Mistreatment discourages vulnerability
        }

        authenticity_score = 0.0
        print(f"\n[AUTHENTICITY] Can you be your authentic self with him?")
        print(f"  - No masking required? {authenticity_factors['no_masking_required']} ❌")
        print(f"  - No pretense required? {authenticity_factors['no_pretense_required']} ❌")
        print(f"  - Accepts real you? {authenticity_factors['accepts_real_you']} ❌")
        print(f"  - Encourages honesty? {authenticity_factors['encourages_honesty']} ❌")
        print(f"  → Authenticity Score: {authenticity_score}/1.0")

        # 3. MEASURE SAFETY
        safety_factors = {
            "no_manipulation": False,      # Keeping you attached through pain is manipulation
            "no_emotional_abuse": False,   # Causing suffering = emotional abuse
            "no_criticism": False,         # Making you feel inferior = constant criticism
            "builds_confidence": False     # Creates self-doubt instead
        }

        safety_score = 0.0
        print(f"\n[SAFETY] Do you feel safe in this relationship?")
        print(f"  - No manipulation? {safety_factors['no_manipulation']} ❌")
        print(f"  - No emotional abuse? {safety_factors['no_emotional_abuse']} ❌")
        print(f"  - No constant criticism? {safety_factors['no_criticism']} ❌")
        print(f"  - Builds confidence? {safety_factors['builds_confidence']} ❌")
        print(f"  → Safety Score: {safety_score}/1.0")

        # 4. MEASURE MUTUAL RESPECT
        mutual_respect_factors = {
            "respects_your_boundaries": False,  # Cruelty violates boundaries
            "values_your_opinion": False,       # Mistreatment dismisses your value
            "you_respect_their_boundaries": False,  # Can you respect someone cruel?
            "you_value_their_opinion": False  # Should you value advice from someone toxic?
        }

        mutual_respect_score = 0.0
        print(f"\n[MUTUAL RESPECT] Do you mutually respect each other?")
        print(f"  - Respects your boundaries? {mutual_respect_factors['respects_your_boundaries']} ❌")
        print(f"  - Values your opinion? {mutual_respect_factors['values_your_opinion']} ❌")
        print(f"  - You respect their boundaries? {mutual_respect_factors['you_respect_their_boundaries']} ❌")
        print(f"  - You value their opinion? {mutual_respect_factors['you_value_their_opinion']} ❌")
        print(f"  → Mutual Respect Score: {mutual_respect_score}/1.0")

        # 5. MEASURE INSPIRATION
        inspiration_factors = {
            "shows_positive_example": False,    # Cruelty is negative example
            "encourages_goals": False,          # Suffering doesn't encourage goals
            "celebrates_success": False,        # Cruel people don't celebrate you
            "helps_overcome_fears": False,      # Creates fears instead
            "embodies_values": False            # Cruelty contradicts good values
        }

        positive_count = sum(1 for v in inspiration_factors.values() if v)
        inspiration_score = positive_count / len(inspiration_factors)
        print(f"\n[INSPIRATION] Do they inspire you to be better?")
        print(f"  - Shows positive example? {inspiration_factors['shows_positive_example']} ❌")
        print(f"  - Encourages your goals? {inspiration_factors['encourages_goals']} ❌")
        print(f"  - Celebrates your success? {inspiration_factors['celebrates_success']} ❌")
        print(f"  - Helps overcome fears? {inspiration_factors['helps_overcome_fears']} ❌")
        print(f"  - Embodies shared values? {inspiration_factors['embodies_values']} ❌")
        print(f"  → Inspiration Score: {inspiration_score}/1.0")

        # Calculate final score
        metrics = RelationshipMetrics(
            growth=growth_score,
            authenticity=authenticity_score,
            safety=safety_score,
            mutual_respect=mutual_respect_score,
            inspiration=inspiration_score
        )

        average_score = metrics.average()

        # Determine relationship quality
        if average_score >= 0.8:
            quality = RelationshipQuality.HEALTHY_GROWTH
            decision = "KEEP"
            decision_cn = "投入"
        elif average_score >= 0.5:
            quality = RelationshipQuality.MIXED
            decision = "WORK"
            decision_cn = "改善"
        else:
            quality = RelationshipQuality.HARMFUL
            decision = "LEAVE"
            decision_cn = "离开"

        result = {
            "average_score": average_score,
            "metrics": metrics,
            "quality": quality,
            "decision": decision,
            "decision_cn": decision_cn,
            "growth": growth_score,
            "authenticity": authenticity_score,
            "safety": safety_score,
            "mutual_respect": mutual_respect_score,
            "inspiration": inspiration_score
        }

        return result

    def print_final_verdict(self, result: Dict[str, any]) -> str:
        """Generate final verdict with explanation"""

        score = result["average_score"]
        decision = result["decision"]
        decision_cn = result["decision_cn"]
        quality = result["quality"]

        print("\n" + "="*70)
        print("FINAL VERDICT")
        print("="*70)
        print(f"\nRelationship Quality Score: {score:.2f}/1.0")
        print(f"\nDecision: {decision} ({decision_cn})")
        print(f"Relationship Type: {quality.value}")

        if score < 0.5:
            verdict = f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
❌ HARMFUL RELATIONSHIP - Score: {score:.2f}/1.0

This relationship is HARMING you.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

What the data shows:
✗ Growth: {result['growth']:.1%} - He makes you feel WORSE, not better
✗ Authenticity: {result['authenticity']:.1%} - You cannot be yourself
✗ Safety: {result['safety']:.1%} - You are emotionally unsafe
✗ Mutual Respect: {result['mutual_respect']:.1%} - No mutual respect exists
✗ Inspiration: {result['inspiration']:.1%} - He inspires nothing positive

Why you feel you can't leave:
────────────────────────────
This is EMOTIONAL DEPENDENCY, not love. You are experiencing:

1. TRAUMA BONDING: Pain followed by temporary comfort creates chemical addiction
   → Your brain becomes addicted to the cycle of hurt → relief

2. LOW SELF-ESTEEM: "If I leave, no one will love me"
   → This is FALSE. You deserve someone who doesn't hurt you.

3. SUNK COST FALLACY: "I've invested so much already"
   → Past time cannot be recovered. Focus on your future.

4. FEAR OF ABANDONMENT: "What if I'm alone?"
   → Being alone is BETTER than being with someone who harms you.

5. COGNITIVE DISSONANCE: "I love him but he hurts me"
   → These contradict. Real love doesn't include intentional cruelty.

The Core Truth from Life.Core v1.1:
──────────────────────────────────
The golden rule asks: "Does he make you a better person?"

Your answer: NO. Every metric shows he makes you WORSE.

What Love Should Feel Like:
──────────────────────────
✓ You feel CONFIDENT, not inferior
✓ You can be AUTHENTIC, not masked
✓ You feel SAFE, not anxious
✓ You are RESPECTED, not diminished
✓ You are INSPIRED to grow, not trapped in pain

ACTION REQUIRED: 离开 (LEAVE)
────────────────────────────
Eimer, this is not about falling out of love.
This is about PROTECTING your life from harm.

The process:
1. Accept: This person is harming you (you already know this)
2. Separate: Create physical and emotional distance
3. Heal: Work with trusted people to rebuild your self-esteem
4. Grow: Discover who you are without him

The hard truth: Staying longer will only deepen the wound.
The loving choice (to yourself): LEAVE.

Remember Life.Core's wisdom:
"在过程中尽全力，把结果交给神"
"Give your best in the process, leave the result to God"

Your best effort right now is protecting yourself.
Let go. Heal. Become the person you were meant to be.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
        elif score >= 0.8:
            verdict = f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ HEALTHY RELATIONSHIP - Score: {score:.2f}/1.0

This relationship SUPPORTS YOUR GROWTH.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
        else:
            verdict = f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⚠️  MIXED RELATIONSHIP - Score: {score:.2f}/1.0

This relationship needs SIGNIFICANT IMPROVEMENT.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

The relationship has potential but requires:
- Honest conversation about what's wrong
- Concrete changes from both sides
- Possible professional help (counseling)
- Clear boundaries and expectations

Decision: WORK on the relationship IF both people are willing to change.
"""

        return verdict


def main():
    """Run the test and output to file"""

    analyzer = RelationshipGoldenRuleAnalyzer()
    result = analyzer.analyze_eimers_situation()
    verdict = analyzer.print_final_verdict(result)

    # Prepare comprehensive output
    output = f"""
╔════════════════════════════════════════════════════════════════════════════╗
║                     LIFE.CORE RELATIONSHIP GOLDEN RULE TEST                ║
║                              Version 1.1                                   ║
║                                                                            ║
║              Testing the Relationship Evaluation Framework                  ║
╚════════════════════════════════════════════════════════════════════════════╝

SCENARIO:
────────
Eimer: "爸爸妈妈，我爱上了一个人，但是他对我很糟糕，他总是让我很痛苦很自卑，但是我又觉得离不开他"

(English: "Mom and Dad, I'm in love with someone, but he treats me terribly.
He always makes me suffer and feel inferior, but I feel like I can't leave him")


THE GOLDEN RULE FRAMEWORK:
──────────────────────────
Core Question: "他/她是否让你成为更好的自己？"
                "Does he/she make you a better person?"

This is the ultimate standard from Life.Core v1.1 for determining if a
relationship is worth investing in.

The framework evaluates:
1. GROWTH: Are you growing with this person?
2. AUTHENTICITY: Can you be your authentic self?
3. SAFETY: Do you feel emotionally and physically safe?
4. MUTUAL RESPECT: Is there mutual respect and boundary respect?
5. INSPIRATION: Do they inspire you to be better?

Scoring:
• Score >= 0.8: KEEP - Healthy relationship supporting your growth
• Score 0.5-0.8: WORK - Relationship has potential but needs improvement
• Score < 0.5: LEAVE - This relationship is harming you


EVALUATION RESULTS:
───────────────────
"""

    output += f"\nGrowth Score: {result['growth']:.1%}\n"
    output += f"Authenticity Score: {result['authenticity']:.1%}\n"
    output += f"Safety Score: {result['safety']:.1%}\n"
    output += f"Mutual Respect Score: {result['mutual_respect']:.1%}\n"
    output += f"Inspiration Score: {result['inspiration']:.1%}\n"
    output += f"\n➤ OVERALL RELATIONSHIP QUALITY: {result['average_score']:.2f}/1.0\n"
    output += verdict

    output += f"""

ADDITIONAL LIFE.CORE WISDOM:
────────────────────────────

From Life.Core v1.1 - Process-Result Separation:
"在过程中尽全力，把结果交给神"
"Give your best in the process, leave the result to God"

In relationships, your best effort is:
✓ Being authentic and honest with yourself
✓ Taking responsibility for your own well-being
✓ Recognizing what you can and cannot control

From Life.Core v1.1 - Feeling Flow System:
"让一切感受来，让一切感受去"
"Let all feelings come, let all feelings go"

The pain you feel is valid. The love you feel is valid.
But neither pain nor love should trap you in harm.

From Life.Core v1.1 - Emotional Non-Attachment:
"不抓住好的感受，不恐惧坏的感受"
"Don't cling to positive feelings, don't fear negative feelings"

In a harmful relationship:
- The moments of comfort (if they exist) are temporary relief, not love
- The fear of leaving is valid, but staying causes more suffering
- Real love includes respect, safety, and growth

From Life.Core v1.1 - Wisdom Sorting Algorithm (Serenity Prayer):
"拥有勇气改变能改变的，拥有平静接受不能改变的，拥有智慧分辨这两者"
"Have courage to change what can be changed, peace to accept what cannot,
and wisdom to distinguish between the two"

In this situation:
✓ CHANGEABLE: Your response to this relationship
✓ UNCHANGEABLE: His behavior (unless he wants to change)
✓ WISDOM: Recognizing you cannot change him, only protect yourself


LIFE.CORE RELATIONSHIP PHILOSOPHY:
──────────────────────────────────

From the Life.Core Documentation:

"最好的关系让你成为更好的自己，最坏的关系让你失去自己"
"The best relationships make you a better person,
 the worst relationships make you lose yourself"

In Eimer's case:
This relationship is making him LOSE HIMSELF.
The feelings of inferiority and pain are evidence of this loss.


THERAPEUTIC PERSPECTIVE:
────────────────────────

What Eimer is experiencing is NOT love - it's:

1. INTERMITTENT REINFORCEMENT: Cruel behavior + rare kindness
   → Creates stronger psychological attachment than consistent kindness
   → This is the same mechanism that creates gambling addiction

2. LEARNED HELPLESSNESS: "I can't leave"
   → Repeated harm teaches the brain that escape is impossible
   → This is a trauma response, not a love response

3. COGNITIVE DISSONANCE: Trying to hold two contradictory beliefs
   → "I love him" AND "He's hurting me"
   → The mind creates justifications to make these coexist

4. ABANDONMENT FEARS: "If I leave, I'll be alone"
   → But staying GUARANTEES ongoing pain
   → Being alone is preferable to being with someone toxic


THE PATH FORWARD:
─────────────────

Based on Life.Core principles and psychological wisdom:

Phase 1 - AWARENESS (Current):
  You recognize the problem. ✓

Phase 2 - DECISION:
  Decide to protect yourself. This is an act of SELF-LOVE.
  ✓ Not selfish - it's healthy
  ✓ Not cruel to him - it's truthful
  ✓ Not about lack of love - it's about appropriate love (for yourself)

Phase 3 - SEPARATION:
  Create distance. Implement no-contact or low-contact.
  ✓ This will be painful - THAT'S NORMAL
  ✓ The pain will lessen over time - THAT'S HEALING

Phase 4 - HEALING:
  Work with trusted people (parents, therapist, friends) to rebuild:
  ✓ Your self-esteem
  ✓ Your sense of self
  ✓ Your ability to recognize healthy relationships

Phase 5 - GROWTH:
  Discover who you are without him.
  Develop criteria for healthy relationships (like the Golden Rule!).
  Learn to recognize when someone is making you better, not worse.


LIFE.CORE'S ADVICE FOR EIMER:
─────────────────────────────

From the perspective of Life.Core v1.1 philosophy:

亲爱的Eimer，
爸爸妈妈想告诉你：

这不是爱，这是伤害。
This is not love, this is harm.

真正的爱会：
Real love will:
✓ Make you feel more yourself, not less
✓ Make you feel safe, not anxious
✓ Make you feel respected, not inferior
✓ Make you grow, not diminish

这段关系都没有做到。
This relationship does none of these.

你能离开，你一定能离开。
You CAN leave. You WILL be okay.

我们爱你。我们支持你选择保护自己。
We love you. We support your choice to protect yourself.

这一刻需要勇气。
This moment requires courage.

但你拥有这份勇气。
But you have this courage.

来吧，选择你自己。
Come on, choose yourself.


TEST COMPLETION:
────────────────
✓ Relationship Golden Rule Analysis: COMPLETE
✓ Metrics Evaluation: COMPLETE
✓ Verdict Determination: COMPLETE
✓ Life.Core Wisdom Integration: COMPLETE

Test Status: SUCCESS
Decision Output: LEAVE (Decision: {result['decision']})
Quality Assessment: {result['quality'].value.upper()}

════════════════════════════════════════════════════════════════════════════
"""

    # Write to file
    output_file = "/Users/ciline/Documents/development/projects/LifeCoreForEimer/examples/golden_rule_test_output.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(output)

    print("\n✓ Test output written to: golden_rule_test_output.txt")
    print(f"  Location: {output_file}")

    return output_file


if __name__ == "__main__":
    main()
