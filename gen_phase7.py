#!/usr/bin/env python3
"""Phase 7: 실전 시나리오 & 마스터리 (Day 85-100) - 대폭 확장판"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from template import write_days

DAYS = [
    {
        "day": 85, "phase": 7,
        "title_en": "Salary Negotiation",
        "title_kr": "연봉 협상",
        "desc": "면접 또는 연봉 협상에서 내 가치를 당당하게 요구하기",
        "sections": [
            {"title": "📌 기대 연봉 제시 (Setting expectations)", "pairs": [
                ("Based on my experience and market research, I'm looking for around $120K.", "제 경험과 시장 조사를 바탕으로, 저는 12만 달러 정도를 원합니다."),
                ("My salary expectations are in the range of $110K to $130K.", "제 기대 연봉은 11만 달러에서 13만 달러 사이입니다."),
                ("I am somewhat flexible, depending on the entire compensation package.", "전체 보상 패키지(스톡옵션 등)에 따라 어느 정도 유연하게 조율 가능합니다."),
                ("I would like to focus on whether there is a mutual fit first.", "먼저 서로가 잘 맞는지(Fit)에 집중하고 싶습니다."),
            ]},
            {"title": "📌 낮은 제안 방어 및 카운터 오퍼 (Counter-offer)", "pairs": [
                ("Thank you for the offer. I'm very excited about the role.", "제안해 주셔서 감사합니다. 이 직무가 매우 기대됩니다."),
                ("However, the base salary is slightly lower than what I had in mind.", "하지만, 기본급이 제가 생각했던 것보다 약간 낮습니다."),
                ("Would there be any room to bump the base salary up to $130K?", "기본급을 13만 달러로 올려주실(Bump up) 여지가 있을까요?"),
                ("If we can agree on $125K, I am ready to sign today.", "만약 12만 5천 달러에 합의할 수 있다면, 오늘 바로 서명할 준비가 되어 있습니다."),
            ]},
            {"title": "📌 재직 중 연봉 인상 요구 (Asking for a raise)", "pairs": [
                ("I'd like to discuss my compensation and career progression.", "제 보상과 커리어 발전에 대해 논의하고 싶습니다."),
                ("Over the past year, I've taken on significantly more responsibilities.", "지난 1년 동안, 저는 훨씬 더 많은 책임을 맡아왔습니다."),
                ("I led the migration project which saved the company $50K annually.", "저는 회사의 연간 5만 달러를 절약한 마이그레이션 프로젝트를 이끌었습니다."),
                ("I believe a 15% salary increase accurately reflects my current value to the team.", "15% 연봉 인상이 현재 팀에 대한 저의 가치를 정확히 반영한다고 믿습니다."),
            ]},
        ],
        "tip": '"Compensation package"는 연봉뿐 아니라 보너스, 스톡옵션, 휴가, 복지 등을 모두 합친 총 보상을 뜻합니다. 서구권에서는 Base salary(기본급) 외에도 이 패키지로 협상을 많이 합니다.\n연봉을 올려달라고 할 때 raise보다 "Bump up"이라는 표현을 쓰면 훨씬 원어민스럽습니다.',
    },
    {
        "day": 86, "phase": 7,
        "title_en": "Quitting & Resigning",
        "title_kr": "퇴사 & 사직 의사 밝히기",
        "desc": "프로페셔널하고 매너 있게 퇴사 통보하기",
        "sections": [
            {"title": "📌 상사에게 사직 의사 통보 (1-on-1 미팅)", "pairs": [
                ("I asked for this meeting to let you know that I'll be resigning.", "제가 사직하게 될 것임을 알려드리기 위해 이 미팅을 요청했습니다."),
                ("I've decided to accept an offer from another company.", "다른 회사로부터의 오퍼를 수락하기로 결정했습니다."),
                ("Please accept this as my formal two weeks' notice.", "이것을 제 공식적인 2주 퇴사 통보로 받아주시기 바랍니다."),
                ("This was not an easy decision to make.", "이건 결코 내리기 쉬운 결정이 아니었습니다."),
            ]},
            {"title": "📌 인수인계 및 마무리 약속 (Handover)", "pairs": [
                ("My last day will be Friday, the 24th.", "제 마지막 근무일은 24일 금요일이 될 것입니다."),
                ("I'm fully committed to ensuring a smooth transition.", "원활한 인수인계(전환)가 되도록 최선을 다하겠습니다."),
                ("I'll wrap up all my current projects before I leave.", "제가 떠나기 전에 현재 맡은 프로젝트들을 모두 마무리하겠습니다."),
                ("I'll draft a detailed handover document for the team.", "팀을 위해 상세한 인수인계 문서를 작성해 두겠습니다."),
            ]},
            {"title": "📌 감사와 작별 인사", "pairs": [
                ("I'm incredibly grateful for the opportunities I've had here.", "제가 이곳에서 얻은 기회들에 대해 엄청나게 감사하고 있습니다."),
                ("I've grown a lot professionally during my time here.", "이곳에 있는 동안 직업적으로 정말 많이 성장했습니다."),
                ("I wish the company and the team nothing but continued success.", "회사와 팀에 오직 지속적인 성공만이 있기를 빕니다."),
            ]},
        ],
        "tip": '미국 등 서구권에서는 퇴사 시 법적이진 않더라도 매너상 최소 "Two weeks\' notice" (2주 전 통보)를 주는 것이 불문율입니다.\n"Handover" 또는 "Transition"은 내가 맡던 업무를 남에게 넘겨주는 "인수인계"를 뜻하는 완벽한 비즈니스 단어입니다.',
    },
    {
        "day": 87, "phase": 7,
        "title_en": "Handling Cultural Differences",
        "title_kr": "문화적 차이 다루기",
        "desc": "다국적 팀에서 발생하는 오해와 문화적 차이 조율",
        "sections": [
            {"title": "📌 소통 방식의 차이 언급", "pairs": [
                ("In my culture, we tend to be a bit more indirect.", "제 문화권에서는 저희가 좀 더 간접적으로(돌려서) 말하는 경향이 있어요."),
                ("Please don't take this personally, but...", "이걸 기분 나쁘게(개인적으로) 받아들이지 않으셨으면 좋겠는데..."),
                ("I hope my directness doesn't come off as rude.", "제 직설적인 화법이 무례하게 들리지(비춰지지) 않았으면 좋겠습니다."),
                ("I'm still getting used to the communication style here.", "저는 아직 이곳의 커뮤니케이션 스타일에 적응하고 있는 중입니다."),
            ]},
            {"title": "📌 업무 관행의 차이", "pairs": [
                ("Back in Korea, we usually handle things a bit differently.", "한국에서는 보통 일을 조금 다르게 처리합니다."),
                ("Hierarchy is a bit more rigid in my previous company.", "제 이전 직장에서는 위계질서가 조금 더 엄격(딱딱)했습니다."),
                ("I noticed that meetings here are much more casual.", "이곳의 회의는 훨씬 더 캐주얼하다는 걸 깨달았어요."),
                ("What is the general consensus on taking long lunches?", "점심을 길게 먹는 것에 대한 이쪽의 일반적인 암묵적 룰(합의)은 어떤가요?"),
            ]},
            {"title": "📌 존중과 조율", "pairs": [
                ("I really appreciate the diverse perspectives in this team.", "저는 이 팀의 다양한 관점들을 정말 높게 평가합니다."),
                ("Let's try to find a middle ground that works for both of us.", "우리 둘 모두에게 통하는 중간 지점(타협점)을 찾아봅시다."),
                ("I'm open to adopting the local way of doing things.", "저는 이곳(현지)의 업무 방식을 기꺼이 수용할(채택할) 마음이 열려 있습니다."),
            ]},
        ],
        "tip": '"Come off as ~"는 내가 의도치 않았지만 다른 사람에게 "~한 이미지로 비치다/보이다"라는 뜻으로, 오해를 방지할 때 쓰는 방패막이 표현입니다.\n"Find a middle ground"는 이견이 있을 때 중간 타협점을 찾는다는 뜻의 매우 성숙한 비즈니스 관용어입니다.',
    },
    {
        "day": 88, "phase": 7,
        "title_en": "Giving a Project Post-mortem",
        "title_kr": "프로젝트 사후 분석 (포스트모템)",
        "desc": "프로젝트 종료 후 성과와 실패 원인 회고하기",
        "sections": [
            {"title": "📌 포스트모템 시작", "pairs": [
                ("Thanks for joining the post-mortem for Project X.", "프로젝트 X 사후 분석(회고) 회의에 참석해 주셔서 감사합니다."),
                ("The goal today is not to point fingers, but to learn.", "오늘의 목표는 누구를 탓하려(손가락질)는 게 아니라, 배우기 위함입니다."),
                ("Let's review the timeline of events that led to the outage.", "장애로 이어진 사건들의 타임라인을 검토해 봅시다."),
            ]},
            {"title": "📌 잘된 점 (Wins)", "pairs": [
                ("One huge win was how quickly the infrastructure scaled.", "하나의 큰 수확(성공)은 인프라가 얼마나 빠르게 확장되었나 하는 점입니다."),
                ("The initial user feedback was overwhelmingly positive.", "초기 유저 피드백이 압도적으로 긍정적이었습니다."),
                ("We successfully mitigated the DDoS attack within minutes.", "우리는 수분 내에 DDoS 공격을 성공적으로 완화해(방어해) 냈습니다."),
            ]},
            {"title": "📌 실패 원인 분석 (Root Causes)", "pairs": [
                ("Where exactly did things go wrong?", "도대체 정확히 어디서부터 일이 잘못된 걸까요?"),
                ("The root cause was a misconfigured environment variable.", "근본 원인은 잘못 설정된 환경 변수였습니다."),
                ("We overlooked the memory constraints of the legacy system.", "우리가 레거시 시스템의 메모리 제약을 간과했습니다."),
                ("There was a clear breakdown in communication between the two teams.", "두 팀 사이에 명백한 소통 단절(Breakdown)이 있었습니다."),
            ]},
            {"title": "📌 향후 개선책 (Actionable Takeaways)", "pairs": [
                ("Moving forward, we must mandate code reviews for all config changes.", "앞으로는 모든 설정 변경 시 코드 리뷰를 의무화(Mandate)해야 합니다."),
                ("Let's set up tighter alerting thresholds on Datadog.", "데이터독(모니터링)에 더 타이트한 알림 임계값을 설정합시다."),
                ("We will update the runbook to reflect these new procedures.", "이 새로운 절차들을 반영하여 런북(대응 매뉴얼)을 업데이트하겠습니다."),
            ]},
        ],
        "tip": '"Post-mortem"은 원래 시체를 해부해 사인을 밝히는 부검이라는 뜻이지만, IT 업계에서는 프로젝트나 장애가 끝난 뒤 원인을 파고들어 배우는 회고 미팅을 뜻합니다.\n"Runbook"은 시스템에 문제가 발생했을 때 엔지니어들이 즉시 보고 따라 할 수 있게 만들어둔 체크리스트나 조치 매뉴얼입니다.',
    },
    {
        "day": 89, "phase": 7,
        "title_en": "Defending Your Design (Code/System)",
        "title_kr": "내 설계 및 구조 방어하기",
        "desc": "왜 이렇게 코드를 짰는지 아키텍처 방어하기",
        "sections": [
            {"title": "📌 설계 철학 설명", "pairs": [
                ("The guiding principle behind this design is separation of concerns.", "이 설계의 핵심 원칙은 관심사의 분리(Separation of concerns)입니다."),
                ("I prioritized maintainability over raw performance here.", "여기선 단순 성능(Raw performance)보다 유지보수성을 우선시했습니다."),
                ("We deliberately chose a loosely coupled architecture.", "우리는 의도적으로 느슨하게 결합된(Loosely coupled) 아키텍처를 선택했습니다."),
                ("This approach minimizes the blast radius if one component fails.", "이 접근법은 한 컴포넌트가 죽었을 때 폭발 반경(피해 범위)을 최소화합니다."),
            ]},
            {"title": "📌 타인의 지적에 대한 합리적 방어", "pairs": [
                ("I see why you'd think that, but let me explain the edge cases.", "왜 그렇게 생각하시는지 알겠지만, 엣지 케이스들을 설명해 드릴게요."),
                ("Using a microservice here would introduce unnecessary network overhead.", "여기서 마이크로서비스를 쓰면 불필요한 네트워크 오버헤드가 발생할 겁니다."),
                ("It might look a bit repetitive, but it removes circular dependencies.", "약간 반복적으로 보일 수 있지만, 순환 참조 오류를 제거해 줍니다."),
                ("We benchmarked both options, and this one was 30% faster.", "두 옵션 모두 벤치마크해 보았고, 이것이 30% 더 빨랐습니다."),
            ]},
            {"title": "📌 절충안 및 퓨처 프루핑 (Future-proofing)", "pairs": [
                ("This is a trade-off we decided to accept for faster time-to-market.", "이건 더 빠른 출시(Time-to-market)를 위해 우리가 감수하기로 한 트레이드오프입니다."),
                ("We've designed the interface to be future-proof.", "우리는 인터페이스를 미래의 변화에 대비할 수 있게(Future-proof) 설계했습니다."),
                ("It's not perfect, but it gets the job done for now.", "완벽하진 않지만, 당장 우리의 목표를 달성해 줄 코어 기능은 해냅니다."),
            ]},
        ],
        "tip": '"Future-proof"는 비가 와도 끄떡없는 방수(water-proof)처럼 미래의 기술 변화나 요구사항 변경에도 끄떡없이 유지보수가 가능한 설계를 뜻합니다.\n"Time-to-market"은 아이디어가 실제 시장에 제품으로 나오기까지 걸리는 시간으로, 스타트업에서 기술 부채를 감수하면서까지 코드를 빨리 짜는 가장 큰 명분입니다.',
    },
    {
        "day": 90, "phase": 7,
        "title_en": "Pitching to Y Combinator / Accelerators",
        "title_kr": "글로벌 엑셀러레이터 피칭",
        "desc": "YC 등 실리콘밸리 투자자들에게 우리 아이템 어필",
        "sections": [
            {"title": "📌 1문장 요약 (The One-liner)", "pairs": [
                ("We are building Stripe for the African market.", "우리는 아프리카 시장을 위한 스트라이프(결제 시스템)를 만들고 있습니다."),
                ("We make it effortless for developers to deploy machine learning models.", "저희는 개발자들이 머신러닝 모델을 배포하는 것을 힘들이지 않게(Effortless) 만듭니다."),
                ("We provide an API that unifies all banking data into one dashboard.", "저희는 모든 은행 데이터를 하나의 대시보드로 통합하는 API를 제공합니다."),
            ]},
            {"title": "📌 트랙션(Traction)과 속도 어필", "pairs": [
                ("Since our beta launch last month, we've grown 50% week-over-week.", "지난달 베타 출시 이후, 저희는 주당(WoW) 50%씩 성장하고 있습니다."),
                ("We have 10,000 users on the waitlist with zero marketing spend.", "마케팅 비용을 0원 쓰고도 대기자 명단(Waitlist)에 1만 명의 유저가 있습니다."),
                ("Our churn rate is exceptionally low, sitting at just 1%.", "저희 이탈률(Churn rate)은 고작 1%로 예외적으로 낮습니다."),
                ("We already have a letter of intent (LOI) from a major enterprise.", "저희는 이미 대기업 한 곳으로부터 투자의향서(LOI)를 받아 두었습니다."),
            ]},
            {"title": "📌 왜 지금인가? 왜 우리인가? (Why Now? Why Us?)", "pairs": [
                ("The timing is perfect because regulations just changed last month.", "지난달 막 규제가 변경되었기 때문에 지금이 완벽한 타이밍입니다."),
                ("Legacy players are too slow to adapt to the generative AI shift.", "레거시(기존) 플레이어들은 생성형 AI의 변화에 적응하기엔 너무 느립니다."),
                ("We are the best team to build this because we've felt this pain ourselves.", "저희 스스로 이 고통을 겪어봤기 때문에 이걸 만들 최고의 팀입니다."),
            ]},
        ],
        "tip": '실리콘밸리식 피칭의 정석은 "X for Y" (Y 시장을 위한 X 회사) 형태로 누구나 아는 성공한 모델에 빗대어 한 줄로 직관적으로 설명하는 것입니다. (예: We are Uber for pets)\n"Traction"은 원래 바퀴의 마찰력/구동력을 뜻하지만, 스타트업 씬에서는 "초기 유저 반응이나 실제 매출 등의 숫자로 증명된 성장세"를 뜻하는 0순위 필수 단어입니다.',
    },
    {
        "day": 91, "phase": 7,
        "title_en": "Emergency Crisis Management",
        "title_kr": "위기 관리 및 대외 소통",
        "desc": "데이터 유출 등 심각한 사고 발생 시 대외 대처법",
        "sections": [
            {"title": "📌 사고 발생 공지 (투명성)", "pairs": [
                ("We want to be fully transparent with our users.", "저희는 사용자 여러분께 완전한 투명성을 유지하고자 합니다."),
                ("We have detected unauthorized access to one of our databases.", "저희 데이터베이스 중 한 곳에 대한 무단 접근을 감지했습니다."),
                ("There was a massive data breach involving user passwords.", "유저 비밀번호가 포함된 대규모 데이터 유출(Data breach)이 있었습니다."),
                ("We are currently investigating the full scope of the incident.", "현재 사건의 전체 범위를 철저히 조사하고 있습니다."),
            ]},
            {"title": "📌 피해 최소화 조치", "pairs": [
                ("As a precautionary measure, we have reset all user passwords.", "예방적 조치(Precautionary measure)로서, 모든 유저의 비밀번호를 강제 초기화했습니다."),
                ("We immediately shut down the compromised servers.", "저희는 침해당한(털린) 서버들을 즉각 셧다운 시켰습니다."),
                ("No financial data or credit card information was exposed.", "어떠한 금융 데이터나 신용카드 정보도 노출되지 않았습니다."),
                ("We are working closely with external cybersecurity experts.", "외부 사이버 보안 전문가들과 긴밀히 협력하고 있습니다."),
            ]},
            {"title": "📌 사과와 보상", "pairs": [
                ("We take your privacy and security incredibly seriously.", "저희는 귀하의 프라이버시와 보안을 엄청나게 심각하게 생각합니다."),
                ("We sincerely apologize for the stress and inconvenience this has caused.", "이 일로 인해 발생한 스트레스와 불편에 대해 진심으로 사과드립니다."),
                ("We will be offering a free year of identity theft protection.", "신분 도용 방지 서비스를 1년간 무료로 제공해 드릴 예정입니다."),
            ]},
        ],
        "tip": '"Data breach"는 해킹 등으로 인해 민감한 데이터가 외부로 뚫린(유출된) 치명적 보안 사고를 뜻합니다.\n"Compromised"는 원래 타협했다는 뜻이지만, IT 보안에서는 서버나 계정이 해커에게 "털렸다/침해당했다"는 뜻으로 쓰입니다.\n"Precautionary measure" (사전 예방 조치)는 사고가 터졌을 때 유저들을 안심시키기 위해 가장 먼저 발표하는 방어 조치 멘트입니다.',
    },
    {
        "day": 92, "phase": 7,
        "title_en": "Mentoring & Coaching Juniors",
        "title_kr": "주니어 멘토링 & 코칭",
        "desc": "신입이나 주니어를 격려하고 성장을 돕는 대화법",
        "sections": [
            {"title": "📌 신뢰 형성 및 가이드", "pairs": [
                ("There are no stupid questions. Ask me anything.", "세상에 바보 같은 질문은 없어. 무엇이든 물어봐."),
                ("I remember struggling with this exact same thing when I started.", "내가 처음 시작할 때 나도 똑같은 걸로 엄청 고생했던 게 기억나."),
                ("Don't be afraid to break things in the staging environment.", "스테이징 환경에서는 뭔가 부수는(망가뜨리는) 걸 두려워하지 마."),
                ("I'm not here to micromanage you; I'm here to support you.", "난 널 감시(사사건건 간섭)하려고 여기 있는 게 아냐. 널 지원하려고 있는 거야."),
            ]},
            {"title": "📌 스스로 생각하게 유도 (Socratic method)", "pairs": [
                ("Before I give you the answer, what do you think is the best approach?", "내가 답을 주기 전에, 너는 어떤 접근법이 가장 좋다고 생각하니?"),
                ("What have you tried so far?", "지금까지 어떤 방법들을 시도해봤어?"),
                ("Walk me through your logic step by step.", "네 논리를 단계별로 한 번 나한테 설명해 봐."),
                ("What happens if the user inputs a negative number here?", "만약 유저가 여기에 음수를 입력하면 무슨 일이 일어날까?"),
            ]},
            {"title": "📌 칭찬과 커리어 코칭", "pairs": [
                ("You've shown tremendous growth over the last three months.", "지난 3개월 동안 넌 엄청난 성장을 보여줬어."),
                ("I'm assigning you this ticket because I know you can handle it.", "네가 해낼 수 있을 거라 믿기 때문에 이 티켓을 너한테 맡기는 거야."),
                ("Where do you want to take your career in the next two years?", "앞으로 2년 안에 네 커리어를 어떤 방향으로 이끌고 가고 싶어?"),
                ("I'll make sure you get the visibility you deserve.", "네가 당연히 받아야 할 조명(인정/가시성)을 받을 수 있게 내가 확실히 밀어줄게."),
            ]},
        ],
        "tip": '"Visibility"는 직역하면 가시성이지만, 회사에서는 윗사람들이나 타 부서에 "내 존재감과 기여도가 드러나는 것"을 뜻합니다. 멘토가 주니어의 Visibility를 높여준다는 건 큰 성장의 기회를 열어준다는 최고의 약속입니다.\n"Walk me through"는 상대방의 생각이나 과정을 "내 손을 잡고 걸어가며 하나씩 설명해달라"는 따뜻한 요청입니다.',
    },
    {
        "day": 93, "phase": 7,
        "title_en": "Pitching a New Feature Internally",
        "title_kr": "사내 아이디어 제안 피칭",
        "desc": "팀원과 상사에게 내가 기획한 새 기능을 설득하기",
        "sections": [
            {"title": "📌 문제 인식 (The Pain)", "pairs": [
                ("I've noticed a recurring pattern in our customer support tickets.", "우리 고객 지원 티켓에서 반복적으로 발생하는 패턴을 발견했습니다."),
                ("Users are dropping off exactly at the payment step.", "유저들이 정확히 결제 단계에서 이탈(Drop off)하고 있습니다."),
                ("We're losing hours of engineering time on manual deployments.", "우리는 수동 배포 작업에 수 시간의 엔지니어링 리소스를 버리고 있습니다."),
            ]},
            {"title": "📌 아이디어 제안 (The Solution)", "pairs": [
                ("I'd like to pitch a new feature that tackles this problem head-on.", "이 문제를 정면으로(Head-on) 돌파할 새로운 기능을 제안(Pitch)하고 싶습니다."),
                ("What if we built a lightweight dashboard for internal use?", "내부적으로 쓸 아주 가벼운 대시보드를 하나 만들면 어떨까요?"),
                ("It's a low-hanging fruit that will yield an immediate ROI.", "이건 쉽게 딸 수 있는 열매(적은 노력으로 큰 성과)라서 즉각적인 투자 효과(ROI)를 줄 겁니다."),
                ("The implementation should take no more than a week.", "개발(구현)하는 데 1주일도 채 안 걸릴 겁니다."),
            ]},
            {"title": "📌 반대 의견 방어 및 승인 요청", "pairs": [
                ("I know our roadmap is packed, but this is a quick win.", "우리 로드맵이 꽉 찬 건 알지만, 이건 아주 빠르게 성과를 낼 수 있는 일(Quick win)입니다."),
                ("Let me build a quick prototype over the weekend to show you.", "주말 동안 빠르게 프로토타입을 만들어서 보여드리겠습니다."),
                ("If we get the green light, I can start on Monday.", "승인(Green light)만 떨어진다면 월요일부터 바로 시작할 수 있습니다."),
            ]},
        ],
        "tip": '"Low-hanging fruit"은 나무의 가장 낮은 곳에 열려 있어 까치발을 안 들어도 쉽게 딸 수 있는 열매를 뜻합니다. 즉, 비즈니스에서 "가장 적은 시간과 비용을 들이고도 즉각적이고 큰 성과를 낼 수 있는 쉬운 타겟"을 의미합니다. 설득할 때 마법 같은 단어입니다.\n"Quick win" 역시 비슷한 뉘앙스로, 무거운 프로젝트 대신 빠르고 쉽게 쟁취할 수 있는 작은 성공을 뜻합니다.',
    },
    {
        "day": 94, "phase": 7,
        "title_en": "Working with Cross-Functional Teams",
        "title_kr": "타 부서와의 협업 (Cross-functional)",
        "desc": "기획, 디자인, 마케팅 등 타 부서와 조율하고 협상하기",
        "sections": [
            {"title": "📌 타 부서와의 업무 조율", "pairs": [
                ("We need to align with the marketing team on the launch date.", "출시일에 대해 마케팅 팀과 의견을 조율(Align)해야 합니다."),
                ("Can we get the design assets by Tuesday?", "화요일까지 디자인 에셋(리소스)들을 좀 받을 수 있을까요?"),
                ("This is a cross-functional effort, so communication is key.", "이건 여러 부서가 얽힌 십자형(Cross-functional) 작업이므로 소통이 핵심입니다."),
                ("We have overlapping priorities. Let's sync up.", "우리의 우선순위가 겹치네요. 회의(Sync up) 좀 합시다."),
            ]},
            {"title": "📌 개발 범위 타협 (Pushback)", "pairs": [
                ("The design looks amazing, but it's an engineering nightmare to build.", "디자인은 기가 막히게 예쁜데, 개발하기엔 완전 악몽(초고난도)이네요."),
                ("Can we simplify this animation for the MVP (Minimum Viable Product)?", "MVP(최소 기능 제품) 버전을 위해 이 애니메이션을 좀 단순화할 수 있을까요?"),
                ("If we include all these features, we will definitely miss the deadline.", "이 기능들을 전부 다 넣으면, 우린 무조건 마감일을 못 맞춥니다."),
                ("Let's push this complex feature to phase 2.", "이 복잡한 기능은 2차 배포(Phase 2)로 미룹시다."),
            ]},
            {"title": "📌 정보 공유 및 공감", "pairs": [
                ("I just want to give you guys some context from the engineering side.", "저희 엔지니어링 측면에서의 맥락(Context)을 여러분께 좀 공유하고 싶어서요."),
                ("I see where the product team is coming from.", "프로덕트(기획) 팀이 왜 그런 주장을 하는지(어디서부터 비롯됐는지) 이해합니다."),
                ("Let's find a compromise that satisfies both tech and business.", "기술과 비즈니스 양쪽을 모두 만족시킬 타협점(Compromise)을 찾아봅시다."),
            ]},
        ],
        "tip": '"Cross-functional team" (범기능 팀)은 개발자, 디자이너, 마케터 등 각기 다른 직무의 사람들이 모여 하나의 프로젝트를 수행하는 조직 형태를 말합니다. 실리콘밸리식 애자일 조직의 기본 형태입니다.\n"MVP (Minimum Viable Product)"는 스타트업에서 가장 흔히 쓰는 말로, 부가 기능을 다 빼고 오직 핵심 가치만 돌아가게끔 만든 최소 기능 제품을 뜻합니다.',
    },
    {
        "day": 95, "phase": 7,
        "title_en": "Performance Review",
        "title_kr": "인사 평가 (퍼포먼스 리뷰)",
        "desc": "연말 인사 평가에서 내 성과를 포장하고 방어하기",
        "sections": [
            {"title": "📌 내 성과 강조하기 (Self-evaluation)", "pairs": [
                ("I consistently exceeded my KPIs for the last three quarters.", "저는 지난 3분기 동안 꾸준히 제 핵심 성과 지표(KPI)를 초과 달성했습니다."),
                ("I took the initiative to optimize our cloud infrastructure.", "저는 클라우드 인프라를 최적화하기 위해 자발적으로 주도권(Initiative)을 쥐고 나섰습니다."),
                ("The features I developed directly contributed to a 5% revenue increase.", "제가 개발한 기능들이 수익 5% 증가에 직접적으로 기여했습니다."),
                ("I also mentored two junior developers on the team.", "저는 또한 팀 내 두 명의 주니어 개발자들을 멘토링했습니다."),
            ]},
            {"title": "📌 단점 및 약점 방어 (Reframing weaknesses)", "pairs": [
                ("I recognize that my communication could have been better in Q1.", "1분기에 제 소통 능력이 다소 부족했음을 인지하고 있습니다."),
                ("However, I actively worked on it and improved significantly by Q3.", "하지만 저는 적극적으로 노력했고 3분기에는 눈에 띄게 개선되었습니다."),
                ("One area I want to focus on growing next year is system architecture.", "제가 내년에 성장시키고(집중하고) 싶은 분야는 시스템 아키텍처입니다."),
                ("I see this not as a weakness, but as an area for development.", "저는 이것을 약점이 아니라 발전할 수 있는 영역이라고 생각합니다."),
            ]},
            {"title": "📌 매니저의 피드백 수용", "pairs": [
                ("Thank you for the constructive feedback. I agree with your assessment.", "건설적인 피드백 감사합니다. 매니저님의 평가에 동의합니다."),
                ("I appreciate you pointing that out. I'll make it a priority.", "그 점을 짚어주셔서 감사합니다. 제 최우선 과제로 삼겠습니다."),
                ("How can I better align my goals with the company's vision next year?", "내년에 제 목표를 회사의 비전과 더 잘 맞추려면(조율하려면) 어떻게 해야 할까요?"),
            ]},
        ],
        "tip": '"Take the initiative"는 누가 시키지 않았는데도 주도적으로 일을 찾아서 이끄는 리더십을 뜻하며, 서양 인사 평가에서 가장 사랑받는(높은 점수를 받는) 키워드 중 하나입니다.\n자신의 단점을 인정할 때는 "Weakness"라는 직접적인 단어보다는 "Area for development" (발전이 필요한 영역)이라고 돌려 말해 프레임을 긍정적으로 씌우는 것이 중요합니다.',
    },
    {
        "day": 96, "phase": 7,
        "title_en": "Dealing with Imposter Syndrome",
        "title_kr": "가면 증후군 극복 및 감정 공유",
        "desc": "내가 자격이 없는 것 같아 불안할 때 속마음 나누기",
        "sections": [
            {"title": "📌 불안감 털어놓기", "pairs": [
                ("Honestly, I've been struggling with imposter syndrome lately.", "솔직히, 저 요즘 가면 증후군(Imposter syndrome) 때문에 힘들어요."),
                ("Everyone here is so smart. I feel like I don't belong.", "여긴 다들 너무 똑똑해요. 전 여기에 어울리지 않는(소속될 자격이 없는) 것 같아요."),
                ("I'm terrified that someone will find out I'm a fraud.", "누군가 제가 사기꾼(실력 없다는 걸)이라는 걸 알아챌까 봐 두려워요."),
                ("I feel like I just got lucky and don't actually deserve this role.", "전 그저 운이 좋았을 뿐이고, 이 자리를 맡을 자격이 없다고 느껴져요."),
            ]},
            {"title": "📌 상대방의 위로와 격려", "pairs": [
                ("Trust me, we all feel that way sometimes.", "날 믿어, 우리 모두 가끔은 다 그렇게 느껴."),
                ("You were hired because you earned it, not because of luck.", "넌 운 때문이 아니라 네가 그 자격을 증명(쟁취)했기 때문에 채용된 거야."),
                ("Stop comparing your behind-the-scenes to everyone else's highlight reel.", "너의 무대 뒤(초라한 현실)를 다른 사람들의 하이라이트 영상과 비교하지 마."),
                ("It means you care about your work and want to grow.", "그건 네가 네 일을 그만큼 신경 쓰고 성장하고 싶어 한다는 증거야."),
            ]},
            {"title": "📌 스스로 마인드셋 바꾸기", "pairs": [
                ("I need to learn to embrace the uncomfortable feeling of not knowing.", "모른다는 그 불편한 감정을 수용하는(끌어안는) 법을 배워야겠어."),
                ("I'm not failing, I'm just learning.", "나는 실패하는 게 아니라, 배우고 있는 중일 뿐이야."),
                ("I need to start giving myself more credit.", "나 스스로를 좀 더 인정해주고(Credit을 주고) 칭찬하기 시작해야겠어."),
            ]},
        ],
        "tip": '"Imposter Syndrome" (가면 증후군)은 자신의 성공이 실력이 아니라 운이며, 언젠가 사람들에게 내가 가짜라는 걸 들킬까 봐 두려워하는 현상입니다. 테크 업계(특히 시니어/구글러들)에서 아주 흔하게 겪는 글로벌 우울증의 일종입니다.\n"Give yourself credit"은 깎아내리지 말고 너 자신의 공로를 인정해 주라는 뜻의 아주 따뜻한 조언입니다.',
    },
    {
        "day": 97, "phase": 7,
        "title_en": "Hosting a Podcast or Webinar",
        "title_kr": "팟캐스트 및 웨비나 진행",
        "desc": "온라인 라이브 방송에서 호스트로서 청중을 이끌기",
        "sections": [
            {"title": "📌 오프닝 및 게스트 소개", "pairs": [
                ("Welcome back to another episode of our tech podcast.", "저희 테크 팟캐스트의 새로운 에피소드에 오신 것을 환영합니다."),
                ("I'm your host, Gun, and today we have a very special guest.", "저는 호스트 건입니다, 그리고 오늘 아주 특별한 게스트를 모셨습니다."),
                ("Joining us today is Sarah, the CTO of TechNova.", "오늘 우리와 함께할 분은 테크노바의 CTO이신 사라입니다."),
                ("Sarah, thank you so much for taking the time to join us.", "사라, 함께 할 시간을 내주셔서 정말 감사합니다."),
            ]},
            {"title": "📌 대화 이끌어내기 및 깊이 파고들기", "pairs": [
                ("Can you tell the audience a little bit about your background?", "청중들에게 당신의 배경(이력)에 대해 조금 이야기해 주실 수 있나요?"),
                ("That's fascinating. I want to unpack that a little bit.", "그거 참 흥미롭네요. 그 부분을 조금 더 풀어헤쳐(깊게 파고들어) 보고 싶어요."),
                ("If you had to pinpoint one main reason for your success, what would it be?", "당신의 성공에 대한 가장 핵심적인 이유 하나를 콕 집는다면(Pinpoint) 무엇일까요?"),
                ("We have a question coming in from the live chat.", "라이브 채팅창에서 질문이 하나 들어왔네요."),
            ]},
            {"title": "📌 클로징 및 다음 예고", "pairs": [
                ("We are almost out of time, so let's wrap things up.", "시간이 거의 다 돼서, 이제 슬슬 마무리해 보겠습니다."),
                ("Where can our listeners go to learn more about your work?", "청취자들이 당신의 작업물에 대해 더 알아보려면 어디로 가면 되나요?"),
                ("Don't forget to hit the subscribe button and leave a review.", "구독 버튼 누르시고 리뷰 남겨주시는 거 잊지 마세요."),
                ("Thanks for tuning in, and we'll catch you in the next episode.", "주파수를 맞춰(시청해/들어) 주셔서 감사합니다, 다음 에피소드에서 뵐게요."),
            ]},
        ],
        "tip": '"Unpack"은 짐이 가득 든 가방을 풀듯이, 상대방이 던진 흥미로운 화두나 복잡한 개념을 "하나하나 분해해서 자세히 들여다보자"고 유도할 때 쓰는 팟캐스트 진행자들의 마법 단어입니다.\n"Tune in"은 원래 라디오 주파수를 맞춘다는 뜻이지만, 요즘은 유튜브, 트위치, 팟캐스트 등 어떤 채널이든 "방송을 본다/듣는다"는 뜻으로 쓰입니다.',
    },
    {
        "day": 98, "phase": 7,
        "title_en": "Discussing the Future of Tech",
        "title_kr": "테크의 미래 비전 토론",
        "desc": "AGI, 양자 컴퓨터 등 미래 기술을 영어로 논하기",
        "sections": [
            {"title": "📌 AGI와 AI의 발전", "pairs": [
                ("How far away do you think we are from true AGI (Artificial General Intelligence)?", "우리가 진정한 범용 인공지능(AGI)으로부터 얼마나 멀리 떨어져 있다고 생각하시나요?"),
                ("I think the pace of AI innovation is both exciting and terrifying.", "AI 혁신의 속도는 흥분되면서도 동시에 공포스럽다고 생각합니다."),
                ("It's going to completely disrupt the knowledge worker industry.", "이것은 지식 노동자 산업을 완전히 붕괴(파괴적 혁신)시킬 것입니다."),
                ("Will AI replace programmers, or just make them 10x faster?", "AI가 프로그래머를 대체할까요, 아니면 단지 10배 더 빠르게 만들어 줄까요?"),
            ]},
            {"title": "📌 Web3, 블록체인, 메타버스", "pairs": [
                ("The hype around the metaverse seems to have died down a bit.", "메타버스를 둘러싼 과대광고(거품)가 좀 가라앉은(죽은) 것 같네요."),
                ("I'm still bullish on the underlying blockchain technology.", "저는 여전히 근간이 되는 블록체인 기술에 대해서는 낙관적(상승장 예상)입니다."),
                ("Decentralization is going to be crucial for data privacy.", "탈중앙화는 데이터 프라이버시를 위해 대단히 중요해질 것입니다."),
            ]},
            {"title": "📌 기술의 윤리적 문제 (Ethics)", "pairs": [
                ("We need to think seriously about AI alignment and safety.", "우리는 AI 정렬(인간의 의도와 일치시키는 것)과 안전에 대해 진지하게 고민해야 합니다."),
                ("Bias in training data is a massive unsolved problem.", "학습 데이터의 편향(Bias) 문제는 여전히 풀리지 않은 거대한 숙제입니다."),
                ("Who owns the copyright when an AI generates the code?", "AI가 코드를 생성했을 때 저작권은 누구에게 있는 걸까요?"),
            ]},
        ],
        "tip": '"Disrupt"는 원래 방해하고 붕괴시킨다는 뜻이지만, 실리콘밸리에서는 기존의 낡은 시장을 기술로 완전히 뒤엎어버리는 "파괴적 혁신"을 뜻하는 매우 긍정적인 단어입니다.\n"Bullish"는 소가 뿔을 위로 들이받는 모습에서 유래한 주식 용어로, 특정 기술이나 시장의 미래를 "낙관적으로(성장할 것으로) 본다"는 뜻입니다.',
    },
    {
        "day": 99, "phase": 7,
        "title_en": "Saying No Like a Pro",
        "title_kr": "프로처럼 우아하게 거절하기",
        "desc": "무리한 요구를 기분 상하지 않게 방어하는 예술",
        "sections": [
            {"title": "📌 부드럽게 시간 벌기", "pairs": [
                ("Let me double-check my schedule and get back to you.", "제 일정을 한 번 더 확인해 보고 다시 연락드리겠습니다."),
                ("I need to run this by my manager first before committing.", "약속(수락)하기 전에 먼저 제 매니저에게 허락(보고)을 구해야 합니다."),
                ("Can I sleep on it and give you an answer tomorrow?", "하룻밤 자면서 고민해 보고(Sleep on it) 내일 대답해 드려도 될까요?"),
            ]},
            {"title": "📌 우선순위 핑계로 거절하기 (우아한 방어)", "pairs": [
                ("I'd love to, but I'm currently at maximum capacity.", "그러고 싶지만, 현재 제 업무 캐파(수용량)가 꽉 찼습니다."),
                ("My plate is completely full with the current sprint.", "이번 스프린트 일정 때문에 제 접시가 완전히 꽉 찼네요(여력이 없네요)."),
                ("If I take this on, the quality of my other work will suffer.", "제가 이것까지 맡으면, 제 다른 업무들의 퀄리티가 떨어질(고통받을) 겁니다."),
                ("I don't want to make a promise I can't keep.", "지키지 못할 약속은 하고 싶지 않습니다."),
            ]},
            {"title": "📌 대안 제시하며 거절하기 (Yes, but...)", "pairs": [
                ("I can't do it by Friday, but I can have it ready by next Tuesday.", "금요일까진 불가능하지만, 다음 주 화요일까진 준비해 드릴 수 있습니다."),
                ("I can't build the whole feature, but I can help you set up the boilerplate.", "전체 기능을 개발해드릴 순 없지만, 기본 뼈대(보일러플레이트) 세팅하는 건 도와드릴 수 있어요."),
                ("I don't have the bandwidth, but Sarah might be able to help.", "전 여력이 안 되지만, 사라가 도와줄 수 있을지도 몰라요."),
            ]},
        ],
        "tip": '직장 생활에서 무조건 Yes맨이 되는 것은 무능함의 지름길입니다. "At maximum capacity" (수용량 초과)나 "My plate is full" (접시가 가득 참)은 나를 무능하게 보이지 않게 하면서 추가 업무를 쳐내는 완벽한 방패막이 표현입니다.\n"If I take this on, my other work will suffer." (이걸 맡으면 내 본업 퀄리티가 떨어진다)는 상사에게 논리적으로 거절할 때 쓰는 최강의 무기입니다.',
    },
    {
        "day": 100, "phase": 7,
        "title_en": "Reflecting on the 100-Day Journey",
        "title_kr": "100일 챌린지 완주와 회고",
        "desc": "100일의 대장정을 마친 나를 칭찬하고 미래를 다짐하기",
        "sections": [
            {"title": "📌 성취와 자부심 표현", "pairs": [
                ("I can't believe I actually made it to Day 100.", "내가 진짜 100일 차에 도달했다니 믿을 수가 없어."),
                ("It was a long journey, but totally worth it.", "긴 여정이었지만, 완전히 그럴만한 가치가 있었어."),
                ("I feel significantly more confident speaking in English now.", "이제 영어로 말하는 데 있어서 눈에 띄게 자신감이 붙었어."),
                ("I pushed myself out of my comfort zone.", "난 스스로를 익숙하고 편안한 곳(안전지대) 밖으로 밀어냈어."),
            ]},
            {"title": "📌 감사와 깨달음", "pairs": [
                ("Consistency is definitely the key to mastery.", "꾸준함이야말로 진정한 마스터가 되기 위한 핵심 열쇠야."),
                ("I realized that perfect grammar isn't as important as clear communication.", "완벽한 문법보다 명확한 소통이 훨씬 더 중요하다는 걸 깨달았어."),
                ("I want to thank myself for not giving up.", "포기하지 않은 나 자신에게 감사하고 싶어."),
            ]},
            {"title": "📌 미래를 향한 새로운 다짐", "pairs": [
                ("This is not the end, it's just the beginning of chapter two.", "이건 끝이 아니라, 챕터 2의 시작일 뿐이야."),
                ("I'm going to start using these phrases in my daily standups.", "내일 데일리 스탠드업부터 이 표현들을 진짜 써먹기 시작할 거야."),
                ("I'm ready to take on the global stage.", "이제 글로벌 무대에 뛰어들(도전할) 준비가 됐어."),
                ("Bring it on, world!", "세상아, 다 덤벼봐!"),
            ]},
        ],
        "tip": '"Comfort zone"은 내가 익숙하고 편안함을 느끼는 영역입니다. 성장하기 위해서는 이 안전지대를 부수고 밖으로 나가야 한다는 것이 서양 자기계발의 핵심 철학입니다.\n"Bring it on!"은 누가 싸움을 걸거나 엄청난 도전이 눈앞에 있을 때 "올 테면 와봐라, 다 부셔주마!"라는 패기 넘치는 선전포고입니다. 100일을 마친 당신에게 가장 잘 어울리는 말입니다. 🎉',
    },
]

if __name__ == "__main__":
    output_dir = os.path.dirname(os.path.abspath(__file__))
    print("Phase 7: 실전 시나리오 & 마스터리 (Day 85-100) - 대폭 확장판 생성 중...")
    write_days(DAYS, output_dir)
    print("Done!")
