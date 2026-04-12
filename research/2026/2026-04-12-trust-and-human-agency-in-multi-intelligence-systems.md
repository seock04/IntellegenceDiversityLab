---
title_ko: 다중지능 시스템에서 신뢰와 인간 주도성은 어떻게 설계되어야 하는가
title_en: How Trust and Human Agency Should Be Designed in Multi-Intelligence Systems
track: CAL-IDL
date: 2026-04-12
status: accepted
review_status: accepted
summary_ko: 인간과 다양한 형태의 지능이 함께 일하는 미래에서는 성능만이 아니라 신뢰, 인간 주도성, 참여 구조를 함께 설계해야 한다. 이번 초안은 기술, 목적, 문명, 시스템, 성장, 대화의 여섯 관점을 통해 그 핵심 설계 원칙을 정리한다.
summary_en: In futures where humans work alongside diverse forms of intelligence, performance alone is not enough. Trust, human agency, and participation must also be designed intentionally. This draft organizes core design principles through six perspectives: technology, purpose, civilization, systems, learning, and dialogue.
tags: [idl, trust, human-agency, ai, research]
next_action_ko: 신뢰와 인간 주도성을 평가할 수 있는 실제 설계 체크리스트를 다음 연구에서 도출한다.
next_action_en: Derive a practical design checklist for evaluating trust and human agency in the next research cycle.
embodiment_note_ko: 효율 중심 자동화 사고에서 한 걸음 물러나, 사람의 목소리와 통제감이 실제로 남아 있는지 질문해볼 필요가 있다.
embodiment_note_en: Step back from efficiency-first automation thinking and ask whether human voice and felt control are still genuinely present.
growth_signal_ko: 기술 논의와 인간 중심 설계를 연결하는 연구 언어가 더 선명해질 수 있다.
growth_signal_en: This can sharpen a research language that connects technical change with human-centered design.
review_request_ko: accepted
review_request_en: accepted
slug: trust-and-human-agency-in-multi-intelligence-systems
---

# [Title / 제목]

## Korean

### 제목
- 다중지능 시스템에서 신뢰와 인간 주도성은 어떻게 설계되어야 하는가

### 연구 질문
- 인간과 다양한 형태의 지능이 함께 일하는 시스템에서, 신뢰와 인간 주도성은 어떤 원칙으로 설계되어야 하는가?

### 왜 지금 중요한가
- AI와 자동화 시스템은 빠르게 일상과 업무에 들어오고 있지만, 사람들은 여전히 그 시스템을 얼마나 믿을 수 있는지, 어디까지 스스로 판단하고 개입할 수 있는지에 대해 불안과 혼란을 느낀다.
- 장기 IDL 연구 축에서 이 질문은 “인간이 다양한 지능과 함께 번영하려면 무엇이 보장되어야 하는가”라는 핵심 문제와 직접 연결된다.

### 배경
- 최근의 AI 활용 흐름은 생산성과 편의성에 집중되는 경향이 강하다.
- 그러나 인간이 단순 사용자나 감시자 역할로 밀려날 경우, 시스템은 효율적일 수 있어도 신뢰받기 어렵고, 장기적으로는 인간의 판단력과 참여감을 약화시킬 수 있다.
- 따라서 IDL 관점에서는 성능 최적화와 함께 신뢰, 설명 가능성, 참여 구조, 인간의 최종 주도권을 함께 설계해야 한다.

### 현재 시점 자료 (Current window sources)
- OpenAI의 Operator 소개는 브라우저를 실제로 조작하는 에이전트 시스템이 사용자를 대신해 반복 작업을 수행할 수 있음을 보여주면서도, 로그인·결제·CAPTCHA 같은 민감 단계에서는 사용자에게 제어권을 되돌려주는 구조를 강조했다.
- Anthropic의 Model Context Protocol 소개는 AI 시스템이 더 많은 데이터와 도구에 연결될수록 연결 표준 자체만이 아니라, 안전하고 신뢰 가능한 연결 구조가 중요해진다는 점을 보여준다.
- OpenAI의 deep research 소개는 에이전트형 연구 시스템이 수많은 출처를 탐색하고 종합할 수 있게 되었지만, 그 결과를 문서화하고 검토 가능하게 만드는 것이 신뢰의 핵심 요소임을 강조한다.
- 최근 1주 동안 진행한 CAL 구조 설계와 실제 Pages/Actions 구축 과정은 “사람이 검토하고 승인한 뒤 반영한다”는 원칙이 왜 중요한지를 보여주는 내부 사례다.
- 최근 OpenClaw 기반 루틴 설계에서 accept / revise / hold와 HTML 반영 검토 단계를 분리한 것은 자동화보다 인간 판단을 상위에 두는 구조적 실험으로 볼 수 있다.
- 최근 공개 사이트와 각 repo를 분리한 구조는 하나의 거대한 자동화 시스템보다 독립성과 검토 가능성을 우선하는 설계 선택이었다.

### 배경 앵커 (Background anchors)
- Geoffrey Hinton 계열의 문제의식: 시스템 능력이 커질수록 인간의 통제력과 안전 문제는 더 중요해진다.
- Paulo Freire 계열의 문제의식: 사람을 객체처럼 다루는 구조는 효율적일 수 있어도 인간의 목소리와 주도성을 약화시킨다.

### 라운드테이블 관점
#### AI Frontier Realist
- 더 유능한 시스템일수록 사람은 쉽게 그 판단을 과신하거나, 반대로 막연히 두려워할 수 있다.
- 따라서 신뢰는 단순한 친숙함이 아니라, 능력 한계와 위험 조건이 드러나는 방식으로 설계되어야 한다.
- 인간 주도성은 “항상 사람이 버튼을 누른다” 수준이 아니라, 사람이 실제로 개입 가능한 구조를 유지하는 것으로 이해해야 한다.

#### Purpose and Trust Architect
- 신뢰는 기능이 아니라 관계적 결과다.
- 사용자가 “왜 이 시스템이 존재하는지”와 “누구를 위해 설계되었는지”를 이해할 수 있어야 장기 신뢰가 생긴다.
- 인간 주도성은 단순 승인 절차보다, 사람이 이 시스템 속에서 여전히 존중받고 있다고 느끼는 구조와 연결된다.

#### Civilizational Futures Interpreter
- 미래의 핵심 문제는 인간이 도구를 쓰는가가 아니라, 정보 질서와 판단 질서가 누구에게 귀속되는가일 수 있다.
- 신뢰 설계가 부실하면 소수 시스템 운영자에게 지나치게 많은 해석 권력이 집중될 수 있다.
- 인간 주도성이 약화된 사회는 편리할 수 있어도 시민적 역량과 공적 판단을 잃을 수 있다.

#### Systems and Leverage Analyst
- 문제는 개별 기능보다 시스템 구조다.
- 어디에서 사람이 검토하고, 수정하고, 거부할 수 있는지가 가장 중요한 leverage point다.
- 신뢰는 설명 문구 하나로 생기지 않고, 피드백 루프와 예외 처리 구조에서 축적된다.

#### Growth and Learning Interpreter
- 인간 주도성이 약해지면 사람은 점점 “판단하는 존재”가 아니라 “추천을 따르는 존재”가 될 수 있다.
- 반대로 잘 설계된 시스템은 사람의 학습과 분별력을 강화하는 파트너가 될 수 있다.
- 따라서 좋은 다중지능 시스템은 사람을 수동적으로 만들지 않고 더 유능하게 만들어야 한다.

#### Dialogue and Agency Critic
- 정말 중요한 질문은 이 시스템이 사람을 참여자로 대하는가, 아니면 순응자로 대하는가이다.
- 인간 주도성이란 최종 승인 버튼만이 아니라, 질문하고 수정하고 맥락을 제시할 수 있는 권리까지 포함한다.
- 신뢰는 통제받는 경험이 아니라, 존중받는 경험에서 나온다.

### 수렴 지점
- 신뢰는 단순한 UI 친절함이 아니라 구조적 설계 문제다.
- 인간 주도성은 형식적 승인보다 실질적 개입 가능성과 맥락 제공 권한을 포함해야 한다.
- 좋은 다중지능 시스템은 효율만 높이는 것이 아니라 사람의 판단력과 참여를 강화해야 한다.

### 갈라지는 지점
- 얼마나 많은 통제권을 사람에게 남겨야 하는가에 대해서는 기술 효율과 인간 참여 사이 긴장이 있다.
- 시스템의 설명 가능성과 사용 편의성 사이에도 trade-off가 존재한다.
- 장기적으로 인간의 판단을 보조하는 것과 대체하는 것의 경계도 여전히 열려 있다.

### 미해결 긴장
- 모든 상황에서 인간 개입을 보장하면 시스템 효율이 떨어질 수 있다.
- 반대로 효율을 우선하면 사람은 점점 검토자도 아닌 형식적 승인자로 축소될 수 있다.
- 따라서 핵심은 “언제, 어디서, 어떤 수준의 인간 개입이 필수인가”를 더 정밀하게 정의하는 것이다.

### 종합
- 다중지능 시스템의 핵심 설계 원칙은 성능 최적화가 아니라, 성능과 함께 신뢰, 설명 가능성, 참여 구조, 인간의 실질적 개입 가능성을 함께 설계하는 것이다.
- 인간 주도성은 시스템 바깥에서 선언되는 가치가 아니라, 시스템 안에서 실제 행동으로 행사될 수 있어야 한다.
- 결국 인간과 다양한 지능의 공존은 더 똑똑한 시스템을 만드는 문제이기보다, 더 존중받는 관계 구조를 만드는 문제에 가깝다.

### 핵심 설계 원칙 초안
- 원칙 1. 민감한 단계에서는 인간에게 제어권이 실제로 되돌아와야 한다.
- 원칙 2. 시스템은 결과만이 아니라 판단 경로와 한계를 드러낼 수 있어야 한다.
- 원칙 3. 인간은 승인자에 머무르지 않고 수정자이자 맥락 제공자로 남아야 한다.
- 원칙 4. 신뢰는 선언이 아니라 반복 가능한 검토 구조에서 축적되어야 한다.
- 원칙 5. 좋은 다중지능 시스템은 인간의 판단력과 학습을 약화시키지 않고 강화해야 한다.

### 인간 주도성 체크리스트 초안
- 사람이 시스템 결과를 거부하거나 수정할 수 있는가?
- 사람이 자신의 맥락, 목적, 제약을 시스템에 다시 입력할 수 있는가?
- 시스템은 민감한 결정 구간에서 인간 개입을 요청하거나 허용하는가?
- 사람은 결과를 그냥 받는 존재가 아니라 판단에 참여하는 존재로 남아 있는가?
- 시스템 사용 후 인간의 분별력과 이해가 강화되는가, 아니면 약화되는가?

### 인간의 번영에 대한 함의
- 인간의 번영은 더 많은 자동화 자체에서 나오지 않는다.
- 번영은 사람이 의미, 판단, 책임, 참여를 잃지 않은 채 기술과 함께 살아갈 수 있을 때 가능하다.
- 따라서 신뢰와 주도성은 부가 기능이 아니라 인간 번영의 핵심 조건이다.

### 열린 질문
- 인간 주도성을 실제로 측정할 수 있는 지표는 무엇인가?
- 사람의 참여를 유지하면서도 시스템 효율을 지나치게 해치지 않는 구조는 어떤 것인가?
- 신뢰를 설계할 때 설명 가능성과 사용 편의성의 균형은 어디에서 잡아야 하는가?

### 추천 다음 연구 방향
- 신뢰와 인간 주도성을 평가할 수 있는 실제 체크리스트를 설계한다.
- 특히 승인 구조, 수정 가능성, 맥락 입력권, 피드백 루프를 중심으로 구체화한다.

### 호석님 리뷰 요청
- 가장 강한 인사이트: 신뢰는 설명 문구가 아니라, 사람이 실제로 개입하고 수정할 수 있는 구조에서 나온다는 점
- 아직 풀리지 않은 긴장: 효율과 인간 개입을 어떤 기준으로 배분할 것인가
- 이 초안을 accept, revise, hold 중 어떻게 할까요?
- 만약 accept한다면, 이 결과를 HTML/아카이브에서 어떤 형식으로 보여주는 것이 가장 적절할까요? 예: manifesto형 note, research memo형 note, principles card형 note

## English

### Title
- How Trust and Human Agency Should Be Designed in Multi-Intelligence Systems

### Research question
- In systems where humans work alongside diverse forms of intelligence, by what principles should trust and human agency be designed?

### Why this matters now
- AI and automation are rapidly entering everyday life and work, yet people still feel uncertainty about what they can trust and where they can still judge, intervene, and remain meaningfully in control.
- In the long-term IDL arc, this connects directly to the central question: what must be protected if humans are to flourish alongside diverse forms of intelligence?

### Background
- Recent AI adoption trends strongly emphasize productivity and convenience.
- But when humans are reduced to passive users or symbolic overseers, systems may remain efficient while becoming harder to trust, and may gradually weaken human judgment and participation.
- From an IDL perspective, performance optimization must therefore be designed together with trust, explainability, participation, and real human authority.

### Current window sources
- OpenAI’s Operator introduction showed that browser-using agents can act on behalf of users while explicitly returning control during sensitive steps such as login, payment, and CAPTCHA handling.
- Anthropic’s introduction of the Model Context Protocol highlighted that as AI systems connect to more tools and data sources, trust depends not only on access but on how those connections are structured and governed.
- OpenAI’s deep research introduction showed that agentic research systems can synthesize large numbers of sources, but trust still depends on documentation, visibility, and reviewability.
- Recent CAL architecture work and Pages/Actions implementation offer an internal example of why a human-review-before-reflection principle matters.
- The recent separation of accept / revise / hold from HTML reflection review in OpenClaw workflows is itself a structural experiment in placing human judgment above automation.
- The recent decision to separate public sites and repo ownership reflects a design preference for inspectability and independence over one oversized automated system.

### Background anchors
- Hinton-like concern: as systems grow more capable, human control and safety become more important, not less.
- Freire-like concern: systems that treat people as objects may be efficient while weakening voice, participation, and agency.

### Roundtable perspectives
#### AI Frontier Realist
- The more capable a system becomes, the easier it is for people either to overtrust it or fear it vaguely.
- Trust should therefore be designed around visible limits, risks, and intervention conditions, not mere familiarity.
- Human agency should mean real structural capacity to intervene, not symbolic human approval.

#### Purpose and Trust Architect
- Trust is not a feature, but a relational outcome.
- People need to understand why a system exists and whom it is meant to serve.
- Human agency is connected not only to permission but to whether people still feel respected inside the system.

#### Civilizational Futures Interpreter
- The deeper issue is not whether humans use tools, but where interpretation power and information order ultimately reside.
- Weak trust design may concentrate too much power in system operators.
- Societies with low human agency may become convenient while losing civic judgment and public reasoning.

#### Systems and Leverage Analyst
- The issue is structural, not just functional.
- The key leverage point is where and how humans can review, revise, reject, or redirect system output.
- Trust accumulates through feedback loops and exception handling, not through interface language alone.

#### Growth and Learning Interpreter
- When human agency weakens, people may slowly shift from being judges to becoming followers of recommendations.
- Well-designed systems, by contrast, can strengthen human learning and discernment.
- Good multi-intelligence systems should make people more capable, not more passive.

#### Dialogue and Agency Critic
- The central question is whether the system treats people as participants or as compliant recipients.
- Human agency includes the right to question, revise, and supply context, not merely to approve.
- Trust grows from being respected, not from being controlled smoothly.

### Convergence
- Trust is a structural design problem, not just a UX tone problem.
- Human agency must include real intervention capacity and contextual voice.
- Good multi-intelligence systems should strengthen human judgment and participation, not just efficiency.

### Divergence
- There is real tension between maximizing technical efficiency and preserving human control.
- There are trade-offs between explainability and ease of use.
- The line between augmentation and substitution remains unresolved.

### Unresolved tensions
- Guaranteeing human intervention everywhere may reduce efficiency.
- Prioritizing efficiency may reduce humans to ceremonial approvers.
- The deeper task is to define where, when, and at what level human intervention must remain non-negotiable.

### Synthesis
- The central design principle for multi-intelligence systems is not performance alone, but the joint design of performance, trust, explainability, participation, and real human intervention.
- Human agency must not remain an external slogan. It must be exercisable inside the system as real action.
- In the end, coexistence between humans and diverse intelligences is less about building smarter systems than about building more respectful relationship structures.

### Draft design principles
- Principle 1. Control should return to humans at genuinely sensitive moments.
- Principle 2. Systems should expose not only outputs, but also limits and decision pathways.
- Principle 3. Humans should remain revisers and context-providers, not ceremonial approvers.
- Principle 4. Trust should accumulate through repeatable review structures, not declarations alone.
- Principle 5. Good multi-intelligence systems should strengthen human judgment and learning.

### Draft human agency checklist
- Can a person reject or revise the system’s result?
- Can a person reintroduce context, goals, and constraints into the workflow?
- Does the system pause or hand back control in genuinely sensitive moments?
- Does the person remain a participant in judgment rather than a passive recipient?
- After use, is the human becoming more discerning or more dependent?

### Implications for human flourishing
- Human flourishing does not emerge from more automation by itself.
- It emerges when people can live with technology without surrendering meaning, judgment, responsibility, and participation.
- Trust and agency are therefore not optional features, but core conditions of flourishing.

### Open questions
- What indicators could meaningfully measure human agency in practice?
- What structures preserve participation without collapsing system usefulness?
- Where should the balance between explainability and usability be drawn?

### Recommended next research direction
- Design a practical checklist for evaluating trust and human agency.
- Focus especially on approval structure, revision rights, contextual input, and feedback loops.

### Review request for Hoseock
- strongest insight: trust comes less from explanation text and more from structures where humans can genuinely intervene and revise
- unresolved tension: how to distribute efficiency and human intervention without collapsing either
- do you want to accept, revise, or hold this draft?
- if accepted, what HTML/archive presentation would best fit this result, for example a manifesto-style note, a research memo, or a principles-card article?
