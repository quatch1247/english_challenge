#!/usr/bin/env python3
"""Phase 3: 개발자 & 테크 회화 (Day 29-42) - 대폭 확장판"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from template import write_days

DAYS = [
    {
        "day": 29, "phase": 3,
        "title_en": "Daily Standup Meetings",
        "title_kr": "데일리 스탠드업",
        "desc": "스탠드업에서 짧고 명확하게 보고하기 (글로벌 표준)",
        "sections": [
            {"title": "📌 어제 한 일 (Yesterday)", "pairs": [
                ("Yesterday I worked on the API integration.", "어제 API 연동 작업을 했어요."),
                ("I spent most of the day debugging the authentication issue.", "인증 문제 디버깅하는 데 하루 대부분을 썼어요."),
                ("I pair-programmed with Sarah on the migration.", "마이그레이션 관련해서 사라와 페어 프로그래밍했어요."),
                ("I finally wrapped up the database schema changes.", "마침내 데이터베이스 스키마 변경을 마무리했어요."),
                ("I was mostly reviewing PRs yesterday.", "어제는 주로 PR 리뷰를 했어요."),
            ]},
            {"title": "📌 오늘 할 일 (Today)", "pairs": [
                ("Today I'll be working on...", "오늘은 ...을 작업할 예정이에요."),
                ("I'm going to focus on writing unit tests for the payment module.", "결제 모듈 유닛 테스트 작성에 집중할 거예요."),
                ("I plan to deploy the hotfix to staging.", "스테이징 환경에 핫픽스를 배포할 계획이에요."),
                ("I'll continue where I left off yesterday.", "어제 하던 것을 이어서 할 예정이에요."),
                ("I have a few meetings today, so my coding time will be limited.", "오늘 미팅이 몇 개 있어서 코딩할 시간이 제한적일 것 같아요."),
            ]},
            {"title": "📌 블로커 & 도움 필요 (Blockers)", "pairs": [
                ("I'm blocked on the API — waiting for credentials.", "API가 막혀 있어요 — 인증 정보를 기다리고 있어요."),
                ("No blockers on my end.", "제 쪽에는 블로커 없습니다 (원활합니다)."),
                ("I could use a second pair of eyes on this bug.", "이 버그에 대해 다른 사람의 시각(도움)이 좀 필요해요."),
                ("I need access to the production logs. Can someone grant me permissions?", "운영 로그 접근 권한이 필요해요. 누가 권한 좀 주실 수 있나요?"),
                ("I might need to sync with the frontend team later.", "나중에 프론트엔드 팀과 싱크(회의)를 맞춰야 할 수도 있어요."),
            ]},
            {"title": "📌 스탠드업 진행 및 기타", "pairs": [
                ("Who wants to go next?", "다음 누구 할래요?"),
                ("I'll pass the baton to John.", "존에게 바통을 넘길게요."),
                ("That's it for me.", "저는 여기까지(이상)입니다."),
                ("Let's take this offline after the standup.", "이 건은 스탠드업 끝나고 따로 얘기하시죠."),
            ]},
        ],
        "tip": '스탠드업의 3원칙: 어제 한 일, 오늘 할 일, 블로커. 길게 말하지 않고 각 항목 1-2문장이면 충분합니다.\n"No blockers on my end"는 매일 쓰는 마법의 문장입니다. 도움을 요청할 땐 "I could use a second pair of eyes"라는 멋진 표현을 써보세요.',
    },
    {
        "day": 30, "phase": 3,
        "title_en": "Code Reviews & PR Discussions",
        "title_kr": "코드 리뷰 & PR 논의",
        "desc": "코드 리뷰에서 건설적으로 의견 주고받기",
        "sections": [
            {"title": "📌 리뷰 요청하기", "pairs": [
                ("Can you review my PR when you get a chance?", "시간 되실 때 내 PR 좀 리뷰해줄 수 있어요?"),
                ("I just opened a PR for the login feature.", "로그인 기능에 대한 PR을 방금 올렸어요."),
                ("It's a pretty small change, shouldn't take long.", "꽤 작은 변경이라 오래 안 걸릴 거예요."),
                ("There's a lot of context in the PR description.", "PR 설명에 맥락을 자세히 적어뒀어요."),
                ("I tagged you on a PR. Could you take a look?", "PR에 태그해뒀어요. 한 번 봐주실 수 있나요?"),
            ]},
            {"title": "📌 코드에 코멘트 남기기 (피드백)", "pairs": [
                ("Nit: Maybe rename this variable for clarity?", "사소하지만(Nit): 이 변수명을 더 명확하게 바꾸면 어떨까요?"),
                ("Could we extract this logic into a helper function?", "이 로직을 헬퍼 함수로 분리할 수 있을까요?"),
                ("I think there's an edge case we're missing here.", "여기서 놓치고 있는 엣지 케이스가 있는 것 같아요."),
                ("This might cause a memory leak if not handled properly.", "제대로 처리 안 하면 메모리 누수를 일으킬 수 있어요."),
                ("Nice approach! I hadn't thought of doing it this way.", "좋은 접근법이네요! 이렇게 하는 건 생각 못했어요."),
                ("Looks clean. LGTM (Looks Good To Me)!", "깔끔해 보여요. 승인(LGTM)!"),
            ]},
            {"title": "📌 리뷰 피드백 대응", "pairs": [
                ("Good catch! I'll fix that right away.", "잘 잡으셨네요(날카로운 지적이네요)! 바로 고칠게요."),
                ("I went with this approach because...", "제가 이 접근법을 선택한 이유는..."),
                ("Let me refactor that part.", "그 부분을 리팩토링할게요."),
                ("I added a comment to explain the complex logic.", "복잡한 로직을 설명하는 주석을 달아놓았어요."),
                ("Addressed all comments. Ready for re-review.", "모든 코멘트를 반영(해결)했어요. 재리뷰 부탁드려요."),
            ]},
            {"title": "📌 머지(Merge) 관련", "pairs": [
                ("Are we good to merge this?", "이거 머지해도 될까요?"),
                ("Let's squash and merge to keep the history clean.", "히스토리를 깔끔하게 유지하게 스쿼시 머지합시다."),
                ("Can you rebase on main first? There are conflicts.", "먼저 main에 리베이스해 주실 수 있나요? 충돌이 있네요."),
                ("I'll merge once the CI pipeline passes.", "CI 파이프라인 통과하면 머지할게요."),
            ]},
        ],
        "tip": '"Nit"은 "nitpick"의 줄임말로, 로직상 문제는 아니지만 띄어쓰기나 네이밍 같은 아주 사소한 지적을 할 때 앞에 붙이는 관례어입니다.\n"Good catch!"는 리뷰어가 버그나 오타를 찾아냈을 때 고마움을 표현하는 개발자들의 단골 멘트입니다.',
    },
    {
        "day": 31, "phase": 3,
        "title_en": "Bug Reports & Debugging",
        "title_kr": "버그 리포트 & 디버깅",
        "desc": "버그를 보고하고 디버깅 과정을 동료와 논의하기",
        "sections": [
            {"title": "📌 버그 보고하기", "pairs": [
                ("I found a critical bug in the checkout flow.", "결제 플로우에서 치명적인 버그를 발견했어요."),
                ("It's consistently reproducible on the staging environment.", "스테이징 환경에서 지속적으로 재현 가능해요."),
                ("Here are the steps to reproduce the issue.", "이슈 재현 방법(스텝)은 이렇습니다."),
                ("It only happens on Safari mobile.", "사파리 모바일에서만 발생하네요."),
                ("The expected behavior is X, but we're getting Y.", "기대 동작은 X인데, 실제로는 Y가 나오고 있어요."),
            ]},
            {"title": "📌 디버깅 과정 공유", "pairs": [
                ("Let me dig into the logs.", "제가 로그를 좀 파볼게요(조사해 볼게요)."),
                ("I think I found the root cause.", "근본 원인(Root cause)을 찾은 것 같아요."),
                ("It looks like a race condition.", "레이스 컨디션(동시성 문제)인 것 같습니다."),
                ("I can't reproduce it locally. It works on my machine.", "로컬에서는 재현이 안 되네요. 제 컴에서는 잘 돌아가는데요."),
                ("Let me add some debug statements to narrow it down.", "범위를 좁히기 위해 디버그 구문을 좀 추가해 볼게요."),
            ]},
            {"title": "📌 버그 해결 및 핫픽스", "pairs": [
                ("I fixed the bug. It was a typo in the config file.", "버그 고쳤어요. 설정 파일에 오타가 있었네요."),
                ("I'll create a hotfix branch for this.", "이걸 위해 핫픽스 브랜치를 딸게요."),
                ("I added a regression test so this doesn't happen again.", "이런 일이 다시 발생하지 않도록 리그레션 테스트를 추가했어요."),
                ("The fix has been deployed to production.", "수정 사항이 운영 서버에 배포되었습니다."),
            ]},
            {"title": "📌 버그 관련 기타", "pairs": [
                ("Is this a P0 or P1 issue?", "이게 우선순위 P0인가요 P1인가요? (P0이 최고 긴급)"),
                ("Can we work around it for now?", "지금은 임시로 우회(Workaround)할 수 있을까요?"),
                ("Let's open a Jira ticket to track this.", "이걸 추적하기 위해 지라(Jira) 티켓을 엽시다."),
            ]},
        ],
        "tip": '"Reproducible"은 "재현 가능한"이라는 뜻으로 버그 리포트에서 가장 중요한 단어입니다.\n"Root cause"는 디버깅에서 찾는 가장 깊은 "근본 원인"입니다.\n"It works on my machine"(제 컴에선 되는데요)는 전 세계 개발자들의 공통 밈(meme)이자 변명입니다.',
    },
    {
        "day": 32, "phase": 3,
        "title_en": "Tech Stack & Architecture Discussions",
        "title_kr": "기술 스택 & 아키텍처 논의",
        "desc": "기술적 의사결정을 논의하는 세련된 표현",
        "sections": [
            {"title": "📌 기술 스택 문의", "pairs": [
                ("What's our current tech stack for this microservice?", "이 마이크로서비스에 대한 현재 기술 스택이 뭔가요?"),
                ("We're running a Node.js backend with a React frontend.", "Node.js 백엔드에 React 프론트엔드로 돌리고 있어요."),
                ("Should we migrate to a serverless architecture?", "서버리스 아키텍처로 마이그레이션해야 할까요?"),
                ("I think we should stick with what we have for now.", "당분간은 현재 가지고 있는 것을 유지하는 게 좋을 것 같아요."),
            ]},
            {"title": "📌 기술 도입 제안하기", "pairs": [
                ("Have you looked into using Redis for caching?", "캐싱을 위해 Redis 쓰는 거 검토해 보셨나요?"),
                ("I'd recommend we use Docker for containerization.", "컨테이너화를 위해 Docker를 쓰는 걸 추천합니다."),
                ("This framework has a massive community and great documentation.", "이 프레임워크는 커뮤니티도 거대하고 문서화가 아주 잘 되어 있어요."),
                ("Let's do a quick PoC (Proof of Concept) before committing.", "완전히 도입하기 전에 짧게 개념 증명(PoC)을 해봅시다."),
            ]},
            {"title": "📌 장단점(트레이드오프) 논의", "pairs": [
                ("What are the trade-offs of this approach?", "이 접근 방식의 트레이드오프(장단점 교환)가 뭔가요?"),
                ("The upside is it's highly scalable. The downside is added complexity.", "장점은 확장성이 높다는 거고, 단점은 복잡성이 추가된다는 겁니다."),
                ("I feel like using Kubernetes here is an overkill.", "여기서 쿠버네티스를 쓰는 건 너무 과한(오버킬) 것 같아요."),
                ("It'll save us a lot of technical debt in the long run.", "장기적으로 보면 엄청난 기술 부채를 절약해 줄 거예요."),
                ("The learning curve for this language is pretty steep.", "이 언어는 학습 곡선(배우는 난이도)이 꽤 가파릅니다."),
            ]},
            {"title": "📌 의사결정 마무리", "pairs": [
                ("Let's go with option A for the initial release.", "초기 출시에는 옵션 A로 갑시다."),
                ("I'm leaning towards the microservices approach.", "저는 마이크로서비스 접근 방식 쪽으로 마음이 기우네요."),
                ("Let's write an ADR (Architecture Decision Record) for this.", "이 결정에 대한 ADR(아키텍처 결정 기록)을 작성해둡시다."),
            ]},
        ],
        "tip": '"Trade-off"는 기술 토론의 핵심입니다. 무언가를 얻으면 무언가를 잃는다는 점을 논의할 때 씁니다.\n"Overkill"은 우리가 해결할 문제에 비해 도입하려는 기술이 닭 잡는 데 소 잡는 칼을 쓰는 것처럼 너무 거창하고 무거울 때 씁니다.',
    },
    {
        "day": 33, "phase": 3,
        "title_en": "API Design & Integration",
        "title_kr": "API 설계 & 연동",
        "desc": "API 스펙을 정의하고 타 팀과 연동할 때 쓰는 표현",
        "sections": [
            {"title": "📌 API 설계 및 명세 논의", "pairs": [
                ("What endpoints do we need for the user profile?", "유저 프로필을 위해 어떤 엔드포인트들이 필요하죠?"),
                ("Should this be a PUT or a PATCH request?", "이건 PUT이 맞을까요, PATCH 요청이 맞을까요?"),
                ("Let's make sure the API is RESTful.", "API가 RESTful한 원칙을 따르도록 합시다."),
                ("What should the request payload look like?", "요청 페이로드(데이터 형태)가 어떻게 생겨야 할까요?"),
                ("We need to handle the 404 errors more gracefully.", "404 에러를 좀 더 우아하게(사용자 친화적으로) 처리해야 해요."),
            ]},
            {"title": "📌 연동(Integration) 이슈", "pairs": [
                ("I'm having trouble authenticating with the external API.", "외부 API 인증하는 데 문제가 좀 있어요."),
                ("The third-party API is returning a 502 Bad Gateway.", "서드파티 API가 502 Bad Gateway 에러를 뱉어내네요."),
                ("Are we hitting the rate limit?", "우리 지금 속도 제한(Rate limit)에 걸린 건가요?"),
                ("I need the production API keys to test this properly.", "제대로 테스트하려면 운영 환경 API 키가 필요해요."),
                ("The response JSON format changed without notice.", "응답 JSON 형식이 예고도 없이 바뀌었네요."),
            ]},
            {"title": "📌 문서화 및 호환성", "pairs": [
                ("Is the Swagger documentation up to date?", "스웨거(Swagger) 문서는 최신 상태인가요?"),
                ("We should version our API to prevent breaking changes.", "브레이킹 체인지를 막기 위해 API 버저닝을 해야 합니다."),
                ("This modification is not backward-compatible.", "이 수정 사항은 하위 호환성(이전 버전 호환)이 없습니다."),
                ("Let's mock the API response for the frontend team.", "프론트엔드 팀을 위해 API 응답을 모킹(가짜 데이터 생성)해 줍시다."),
            ]},
        ],
        "tip": '"Breaking change"는 기존 API 규격이 바뀌어 프론트엔드나 클라이언트 앱이 터지게(고장나게) 만드는 치명적인 변경을 뜻합니다.\n"Backward-compatible" (하위 호환성)은 이전 버전 사용자가 문제없이 쓸 수 있음을 의미합니다.',
    },
    {
        "day": 34, "phase": 3,
        "title_en": "Deployment & Release",
        "title_kr": "배포 & 릴리즈",
        "desc": "긴장되는 배포 과정에서 사용하는 실전 소통",
        "sections": [
            {"title": "📌 배포 준비 (Pre-deployment)", "pairs": [
                ("Are we good to deploy to production?", "운영 서버에 배포해도 괜찮을까요?"),
                ("Let me run the automated test suite one more time.", "자동화 테스트 스위트를 한 번 더 돌려볼게요."),
                ("All CI checks passed. We're green.", "모든 CI 체크 통과했어요. 그린(정상) 상태입니다."),
                ("Let's deploy to the staging environment first.", "스테이징 환경에 먼저 배포합시다."),
                ("I'll do a dry run of the database migration script.", "DB 마이그레이션 스크립트를 드라이런(예행연습) 해볼게요."),
            ]},
            {"title": "📌 배포 중 및 모니터링", "pairs": [
                ("Deploying now. Fingers crossed.", "지금 배포 누릅니다. 잘 되길(행운을 빌어요)."),
                ("The deployment went smoothly.", "배포가 순조롭게 잘 진행됐어요."),
                ("Let's monitor the Grafana dashboards for a bit.", "잠깐 그라파나 대시보드 모니터링 좀 합시다."),
                ("Wait, error rates are spiking. Something went wrong.", "잠깐, 에러율이 치솟고 있어요. 뭔가 잘못됐네요."),
                ("We need to trigger a rollback immediately.", "즉시 롤백을 트리거(발동)해야 합니다."),
            ]},
            {"title": "📌 릴리즈 프로세스", "pairs": [
                ("Let's enforce a code freeze starting tomorrow.", "내일부터 코드 프리즈(새 코드 추가 금지)를 적용합시다."),
                ("We need to cut a release branch for version 2.1.", "버전 2.1을 위해 릴리즈 브랜치를 따야 해요."),
                ("Are the release notes ready for the users?", "사용자들을 위한 릴리즈 노트가 준비되었나요?"),
            ]},
            {"title": "📌 긴급 배포 (Hotfix)", "pairs": [
                ("We need to push a hotfix ASAP.", "핫픽스를 최대한 빨리 밀어 넣어야 해요."),
                ("I'll cherry-pick that specific commit into main.", "그 특정 커밋만 main으로 체리픽 할게요."),
                ("The hotfix is live. Crisis averted.", "핫픽스가 라이브(운영)에 올라갔어요. 위기 넘겼습니다."),
            ]},
        ],
        "tip": '"Fingers crossed" (손가락을 꼬며)는 무언가 잘 되기를 바란다는 매우 귀여운 원어민 표현입니다.\n"Dry run"은 실제 배포 전 아무런 부작용 없이 테스트만 해보는 예행연습을 뜻합니다.',
    },
    {
        "day": 35, "phase": 3,
        "title_en": "Incident Response & On-Call",
        "title_kr": "장애 대응 & 온콜",
        "desc": "프로덕션 서비스 장애 시 침착하게 소통하기",
        "sections": [
            {"title": "📌 장애 인지 및 긴급 호출", "pairs": [
                ("We're seeing major issues in production.", "운영 환경에서 메이저급 이슈가 보이고 있어요."),
                ("The payment service just went down.", "결제 서비스가 방금 다운됐어요."),
                ("PagerDuty just went off. Who's on-call?", "페이저듀티(알람)가 울렸어요. 지금 누가 온콜(당직)이죠?"),
                ("This is a Sev-1 incident. Let's get everyone on a call.", "이건 심각도 1(Sev-1) 장애입니다. 모두 통화(화상)에 모이게 하세요."),
                ("I'm jumping on this right now.", "제가 지금 바로 투입될게요(처리할게요)."),
            ]},
            {"title": "📌 상황 파악 & 임시 조치", "pairs": [
                ("What's the blast radius?", "영향 범위(폭발 반경)가 얼마나 되나요?"),
                ("Only users in Europe are affected so far.", "지금까지는 유럽 사용자들만 영향을 받고 있어요."),
                ("Let's add a circuit breaker to stop the cascading failure.", "연쇄적인 실패를 막기 위해 서킷 브레이커를 도입합시다."),
                ("I'll put up a maintenance page.", "제가 점검 중 페이지(Maintenance page)를 띄울게요."),
                ("We've identified the bottleneck.", "병목 현상의 원인을 파악했습니다."),
            ]},
            {"title": "📌 복구 및 포스트모템(Post-mortem)", "pairs": [
                ("The mitigation is in place. Systems are recovering.", "완화 조치가 적용되었습니다. 시스템이 복구 중입니다."),
                ("We're back to 100% healthy.", "100% 정상(Healthy) 상태로 돌아왔습니다."),
                ("Total downtime was approximately 45 minutes.", "총 다운타임은 약 45분이었습니다."),
                ("Let's schedule a blameless post-mortem for Thursday.", "목요일에 누구도 비난하지 않는(Blameless) 사후 분석 회의를 잡읍시다."),
                ("We need to write up an incident report.", "장애 보고서를 작성해야 해요."),
            ]},
            {"title": "📌 재발 방지", "pairs": [
                ("What action items do we have to prevent this in the future?", "앞으로 이 일을 막기 위한 액션 아이템이 뭐가 있을까요?"),
                ("We definitely need better observability here.", "여기엔 확실히 더 나은 관측성(Observability/모니터링)이 필요해요."),
            ]},
        ],
        "tip": '"Blast radius"는 폭탄의 폭발 반경이란 뜻인데, IT 장애 시 얼마나 많은 유저나 시스템이 피해를 보는지 묻는 핵심 테크 용어입니다.\n구글 등 실리콘밸리에서는 장애 후 반드시 "Blameless Post-mortem" (사람을 비난하지 않고 시스템의 약점만 찾는 회고)을 진행합니다.',
    },
    {
        "day": 36, "phase": 3,
        "title_en": "Sprint Planning & Retrospectives",
        "title_kr": "스프린트 계획 & 애자일 회고",
        "desc": "애자일/스크럼 환경에서의 일정 계획과 회고",
        "sections": [
            {"title": "📌 스프린트 플래닝 (Planning)", "pairs": [
                ("What's our capacity for this upcoming sprint?", "이번 다가오는 스프린트의 우리 가용 역량(시간)이 어떻게 되나요?"),
                ("Let's estimate the story points for this ticket.", "이 티켓에 대한 스토리 포인트를 추정해 봅시다."),
                ("I think this is a 5-pointer. It's quite complex.", "이건 5포인트짜리인 것 같아요. 꽤 복잡하거든요."),
                ("I feel like we might be over-committing.", "우리가 너무 무리해서 약속(오버 커밋)하는 것 같아요."),
                ("Let's carry over the unfinished tickets to the next sprint.", "다 못 끝낸 티켓들은 다음 스프린트로 이월합시다."),
            ]},
            {"title": "📌 백로그 다듬기 (Grooming / Refinement)", "pairs": [
                ("Let's groom the backlog.", "백로그를 정리(다듬기)해 봅시다."),
                ("This epic is too big. Can we break it down into smaller tasks?", "이 에픽(큰 기능)은 너무 큽니다. 더 작은 작업으로 쪼갤 수 있을까요?"),
                ("The acceptance criteria on this story is a bit vague.", "이 유저 스토리의 인수 기준(Acceptance criteria)이 좀 모호하네요."),
                ("Let's deprioritize this tech debt for now.", "이 기술 부채는 당분간 우선순위를 낮춥시다."),
            ]},
            {"title": "📌 회고: 잘한 점 (What went well)", "pairs": [
                ("What went well this sprint?", "이번 스프린트에서 뭐가 잘 풀렸나요?"),
                ("Our team velocity improved significantly.", "우리 팀의 개발 속도(Velocity)가 눈에 띄게 개선됐어요."),
                ("Great teamwork on hitting the deadline.", "마감일 맞추는 데 팀워크가 아주 좋았어요."),
                ("Communication with the design team was seamless.", "디자인 팀과의 소통이 아주 매끄러웠습니다."),
            ]},
            {"title": "📌 회고: 개선점 (What could be improved)", "pairs": [
                ("What could we do better next time?", "다음번에 우리가 뭘 더 잘할 수 있을까요?"),
                ("We severely underestimated the effort required for the DB migration.", "DB 마이그레이션에 필요한 노력을 심각하게 과소평가했어요."),
                ("Too many context switches slowed us down.", "컨텍스트 스위칭(작업 전환)이 너무 잦아서 속도가 느려졌어요."),
                ("Let's aim for better test coverage in the next sprint.", "다음 스프린트에는 더 높은 테스트 커버리지를 목표로 합시다."),
            ]},
        ],
        "tip": '"Over-committing"은 본인이나 팀의 능력을 넘어 너무 많은 일을 해내겠다고 약속하는 치명적인 실수를 뜻합니다.\n"Context switching"은 코딩하다가 미팅 가고, 다시 코딩하다가 슬랙 답변하는 등 집중이 끊기는 상황을 의미하는 개발자들의 주적입니다.',
    },
    {
        "day": 37, "phase": 3,
        "title_en": "Explaining Pull Requests & Code Changes",
        "title_kr": "PR 설명 & 코드 변경점 브리핑",
        "desc": "자신의 코드 변경사항을 동료들에게 명확히 설명하기",
        "sections": [
            {"title": "📌 PR의 목적 설명", "pairs": [
                ("This PR introduces pagination to the user list API.", "이 PR은 유저 목록 API에 페이지네이션을 도입(추가)합니다."),
                ("I completely refactored the service layer for better testability.", "테스트를 더 쉽게 하기 위해 서비스 레이어를 완전히 리팩토링했습니다."),
                ("This is a hotfix for the memory leak we discussed yesterday.", "이건 우리가 어제 논의했던 메모리 누수에 대한 핫픽스입니다."),
                ("It's mostly a cleanup PR. No functional changes.", "대부분 코드 정리하는 PR입니다. 기능적인 변경은 없습니다."),
            ]},
            {"title": "📌 기술적 의사결정 방어/설명", "pairs": [
                ("I chose this specific approach because...", "제가 이 특정 접근 방식을 선택한 이유는..."),
                ("I considered using a HashMap, but an Array was much faster for this case.", "해시맵을 쓸까 고민했지만, 이 경우에는 배열이 훨씬 빨랐어요."),
                ("This is a temporary workaround. I'll clean it up properly in the next phase.", "이건 임시 우회책입니다. 다음 단계에서 제대로 깔끔하게 만들게요."),
                ("I left a TODO comment for handling the edge case later.", "엣지 케이스 처리를 위해 나중에 보려고 TODO 주석을 남겨뒀어요."),
                ("I assure you, the performance impact is negligible.", "장담하건대, 성능에 미치는 영향은 무시해도 될(미미한) 수준입니다."),
            ]},
            {"title": "📌 리뷰어에게 집중할 부분 안내", "pairs": [
                ("Please pay special attention to the error handling logic in line 45.", "45번째 줄의 에러 처리 로직을 특히 주의 깊게 봐주세요."),
                ("I'm not entirely sure about the variable naming here. Any ideas?", "여기 변수 네이밍이 좀 확신이 안 서네요. 좋은 아이디어 있나요?"),
                ("Let me know if the unit test coverage makes sense.", "유닛 테스트 커버리지가 합당한 수준인지 알려주세요."),
                ("I'm open to suggestions on how to optimize this loop.", "이 루프를 어떻게 최적화할지 의견 제안 환영합니다."),
            ]},
        ],
        "tip": 'PR 설명은 항상 "What"(무엇을 변경했나)과 "Why"(왜 변경했나)를 포함해야 합니다.\n"Negligible"은 "무시해도 될 정도의, 아주 미미한"이라는 뜻으로, 변경 사항이 기존 성능이나 시스템에 해를 끼치지 않음을 어필할 때 자주 쓰는 고급 어휘입니다.',
    },
    {
        "day": 38, "phase": 3,
        "title_en": "Pair Programming & Collaboration",
        "title_kr": "페어 프로그래밍 & 협업",
        "desc": "동료와 실시간으로 코드를 짜며 핑퐁하기",
        "sections": [
            {"title": "📌 페어 프로그래밍 제안 및 시작", "pairs": [
                ("Hey, do you want to pair on this tricky issue?", "이 까다로운 이슈 같이 페어 프로그래밍할래요?"),
                ("I'll drive, and you can navigate. Sounds good?", "제가 타이핑(드라이브)할 테니, 방향 좀 잡아주세요(내비게이트). 괜찮죠?"),
                ("Let's swap roles. It's your turn to drive.", "역할 바꿉시다. 이제 타이핑하실 차례예요."),
                ("Can you share your screen on Zoom?", "줌에서 화면 공유 좀 해주시겠어요?"),
            ]},
            {"title": "📌 코딩 중 대화 및 아이디어 공유", "pairs": [
                ("Wait, scroll up a bit. I missed that part.", "잠깐, 위로 좀 스크롤해 봐요. 그 부분 놓쳤어요."),
                ("What if we try extracting this block into its own method?", "이 블록을 독립된 메서드로 빼보는 건 어떨까요?"),
                ("Can you walk me through your thought process here?", "여기서 당신의 사고 과정을 좀 설명해주실 수 있나요?"),
                ("Ah, I see what you're doing. That's clever!", "아, 뭘 하려는지 알겠네요. 똑똑한 방법이네요!"),
                ("Hmm, I feel like there's a simpler way to write this.", "음, 이걸 작성하는 더 간단한 방법이 있을 것 같아요."),
            ]},
            {"title": "📌 문제 발생 시 (Rubber Ducking)", "pairs": [
                ("Let's take a step back and think about the big picture.", "한 발 물러서서 큰 그림을 다시 생각해 봅시다."),
                ("Let's rubber-duck this for a second.", "이거 잠깐 러버덕 해봅시다(말로 설명하며 문제 찾기)."),
                ("Try running the script and let's see what breaks.", "스크립트 돌려보고 어디가 터지는지 봅시다."),
                ("Oh wait, I think I spot the bug. Line 42.", "아 잠깐, 버그 찾은 것 같아요. 42번째 줄이요."),
            ]},
            {"title": "📌 세션 마무리", "pairs": [
                ("That was a super productive session. We made a lot of progress.", "진짜 생산적인 세션이었어요. 진도가 많이 나갔네요."),
                ("Let's pick this back up tomorrow morning.", "이건 내일 아침에 이어서 다시 합시다."),
                ("Thanks for pairing with me. I learned a lot.", "저랑 페어링 해주셔서 감사합니다. 많이 배웠어요."),
            ]},
        ],
        "tip": '"Rubber ducking"은 고무 오리(Rubber duck) 인형에게 코드를 한 줄씩 설명하다 보면 스스로 문제를 찾게 된다는 개발자들만의 아주 유명한 디버깅 철학입니다.\n페어 프로그래밍에서 직접 키보드를 치는 사람을 "Driver", 옆에서 논리와 흐름을 잡아주는 사람을 "Navigator"라고 부릅니다.',
    },
    {
        "day": 39, "phase": 3,
        "title_en": "Tech Interviews — Both Sides",
        "title_kr": "기술 면접 (면접관 & 지원자)",
        "desc": "영어로 기술 면접을 볼 때의 모범 답안과 질문",
        "sections": [
            {"title": "📌 지원자: 자기소개 및 경험 어필", "pairs": [
                ("Thanks for having me today. I'm excited to be here.", "오늘 면접 기회를 주셔서 감사합니다. 기대가 됩니다."),
                ("In my current role, I'm responsible for designing backend architectures.", "현재 직장에서 저는 백엔드 아키텍처 설계를 책임지고 있습니다."),
                ("One of my biggest achievements was reducing query time by 50%.", "제 가장 큰 성과 중 하나는 쿼리 시간을 50% 단축한 것입니다."),
                ("I literally built that system from scratch.", "제가 그 시스템을 말 그대로 밑바닥(처음)부터 만들었습니다."),
                ("Our platform handles roughly 10K concurrent users.", "저희 플랫폼은 대략 1만 명의 동시 접속자를 처리합니다."),
            ]},
            {"title": "📌 지원자: 문제 해결 (STAR 기법)", "pairs": [
                ("The main challenge we faced was scaling the database.", "우리가 직면한 주요 과제는 데이터베이스 확장이었습니다. (Situation)"),
                ("My approach was to implement a robust caching layer.", "제 접근 방식은 견고한 캐싱 레이어를 도입하는 것이었습니다. (Action)"),
                ("As a result, we significantly lowered the server costs.", "그 결과, 우리는 서버 비용을 크게 낮췄습니다. (Result)"),
                ("If I had more time, I would have explored a microservices route.", "시간이 더 주어졌다면, 마이크로서비스 경로를 탐색해 보았을 겁니다."),
            ]},
            {"title": "📌 지원자: 역질문 하기 (면접관에게)", "pairs": [
                ("What does a typical day look like for a developer in this team?", "이 팀 개발자의 일반적인 하루는 어떤 모습인가요?"),
                ("What is the biggest technical challenge your team is facing right now?", "현재 팀이 직면한 가장 큰 기술적 도전 과제는 무엇인가요?"),
                ("How does the team handle technical debt?", "팀에서 기술 부채는 어떻게 관리하시나요?"),
            ]},
            {"title": "📌 면접관: 질문 및 진행", "pairs": [
                ("Can you walk me through your resume?", "이력서에 대해 설명 좀 해주시겠어요?"),
                ("Could you elaborate on your role in this specific project?", "이 특정 프로젝트에서 본인의 역할에 대해 좀 더 자세히 설명해주시겠어요?"),
                ("How would you optimize this algorithm?", "이 알고리즘을 어떻게 최적화하시겠습니까?"),
                ("Thanks for your time. We'll be in touch soon.", "시간 내주셔서 감사합니다. 조만간 연락드리겠습니다."),
            ]},
        ],
        "tip": '면접 경험은 STAR(Situation 상황, Task 과제, Action 행동, Result 결과) 순서로 답변하는 것이 글로벌 스탠다드입니다.\n"Built from scratch" (처음부터 아무것도 없는 상태에서 구축했다)는 실력을 증명하는 아주 강력한 키워드입니다.\n면접 마지막에 면접관에게 역질문(Reverse question)을 하지 않으면 열정이 없다고 평가받을 수 있습니다.',
    },
    {
        "day": 40, "phase": 3,
        "title_en": "Explaining System Architecture",
        "title_kr": "시스템 아키텍처 설명",
        "desc": "복잡한 시스템 구조를 영어로 논리정연하게 설명하기",
        "sections": [
            {"title": "📌 전체 구조 (Big Picture) 설명", "pairs": [
                ("Let me walk you through our overall architecture.", "저희 전체 아키텍처를 하나씩 설명해 드릴게요."),
                ("At a high level, the system is divided into three main layers.", "큰 그림(High level)에서 보면, 시스템은 세 가지 주요 레이어로 나뉩니다."),
                ("The client application communicates with the backend via RESTful APIs.", "클라이언트 앱은 RESTful API를 통해 백엔드와 통신합니다."),
                ("Data flows from the frontend, through the load balancer, to our API gateway.", "데이터는 프론트엔드에서 시작해 로드 밸런서를 거쳐 API 게이트웨이로 흐릅니다."),
            ]},
            {"title": "📌 핵심 컴포넌트 세부 설명", "pairs": [
                ("This microservice is solely responsible for user authentication.", "이 마이크로서비스는 오직 유저 인증만 전담합니다."),
                ("We use a message broker like Kafka for asynchronous processing.", "비동기 처리를 위해 카프카 같은 메시지 브로커를 사용합니다."),
                ("The database layer handles persistence and replication.", "데이터베이스 레이어가 영속성(데이터 저장)과 복제를 처리합니다."),
                ("We placed a Redis caching layer right in front of the database.", "데이터베이스 바로 앞에 레디스 캐싱 레이어를 배치했습니다."),
            ]},
            {"title": "📌 확장성(Scalability) 및 성능", "pairs": [
                ("The architecture is heavily designed to scale horizontally.", "이 아키텍처는 수평적 확장(스케일 아웃)이 가능하도록 빡빡하게 설계되었습니다."),
                ("We configured auto-scaling groups based on CPU thresholds.", "CPU 임계값에 기반하여 오토 스케일링 그룹을 설정해 두었습니다."),
                ("All our static assets are served through a global CDN.", "모든 정적 자산(이미지, 영상 등)은 글로벌 CDN을 통해 서비스됩니다."),
                ("This setup ensures that we have no single point of failure.", "이 구성은 우리 시스템에 단일 장애점(SPOF)이 없도록 보장합니다."),
            ]},
        ],
        "tip": '"At a high level"은 "너무 기술적으로 깊게 들어가지 않고 큼직큼직하게 보자면"이라는 뜻으로, 보고나 설명의 서두에 쓰기 가장 좋은 마법의 단어입니다.\n"Single point of failure (SPOF)"는 그것 하나가 죽으면 전체 시스템이 마비되는 취약점을 뜻하는 인프라 필수 용어입니다.',
    },
    {
        "day": 41, "phase": 3,
        "title_en": "AI & Machine Learning Conversations",
        "title_kr": "AI & 머신러닝 실무 대화",
        "desc": "LLM, 데이터, 모델 등 최신 AI 실무 트렌드 용어",
        "sections": [
            {"title": "📌 모델 및 프롬프트 엔지니어링", "pairs": [
                ("We are building an AI-powered recommendation engine.", "저희는 AI 기반 추천 엔진을 구축하고 있습니다."),
                ("We're utilizing GPT-4 for natural language generation.", "자연어 생성을 위해 GPT-4를 활용 중입니다."),
                ("Prompt engineering is surprisingly the trickiest part of this project.", "프롬프트 엔지니어링이 놀랍게도 이 프로젝트에서 가장 까다로운 부분입니다."),
                ("The model is hallucinating too much on edge cases.", "엣지 케이스에서 모델이 너무 심하게 환각(할루시네이션) 증세를 보이네요."),
                ("We need to add strict guardrails to the LLM outputs.", "LLM 결과물에 엄격한 가드레일(안전장치)을 추가해야 합니다."),
            ]},
            {"title": "📌 파인튜닝 & RAG 적용", "pairs": [
                ("Instead of fine-tuning, let's implement a RAG architecture.", "파인튜닝 대신 RAG(검색 증강 생성) 아키텍처를 도입합시다."),
                ("RAG will give us much better accuracy using our own proprietary data.", "RAG를 쓰면 우리만의 독자 데이터를 사용해 훨씬 높은 정확도를 얻을 수 있습니다."),
                ("The model seems to be overfitting on the training set.", "모델이 훈련 데이터 세트에 과적합(Overfitting) 된 것 같습니다."),
                ("We need a massive amount of high-quality training data.", "엄청난 양의 고품질 학습 데이터가 필요해요."),
            ]},
            {"title": "📌 평가 및 비용 이슈", "pairs": [
                ("How are we objectively evaluating the model's performance?", "모델의 성능을 어떻게 객관적으로 평가하고 있나요?"),
                ("The latency is currently too high for real-time applications.", "현재 실시간 어플리케이션에 적용하기엔 지연 시간(Latency)이 너무 깁니다."),
                ("Token costs are skyrocketing. We need to optimize our prompts.", "토큰 비용이 천정부지로 솟고 있습니다. 프롬프트를 최적화해야 해요."),
                ("Let's run an A/B test comparing the open-source model vs OpenAI.", "오픈소스 모델과 OpenAI를 비교하는 A/B 테스트를 돌려봅시다."),
            ]},
        ],
        "tip": '"Hallucination"은 AI가 모르는 것을 그럴듯하게 거짓말하는 현상을 뜻하는 최고 중요 키워드입니다.\n"RAG (Retrieval-Augmented Generation)"는 외부 데이터베이스에서 먼저 지식을 검색한 뒤 AI가 답변하게 만드는, 현재 AI 업계 최고의 화두인 기술입니다.\n"Guardrails"는 AI가 욕설이나 위험한 답변을 하지 못하게 막는 제어 장치입니다.',
    },
    {
        "day": 42, "phase": 3,
        "title_en": "Database & Data Discussions",
        "title_kr": "데이터베이스 & 쿼리 성능 논의",
        "desc": "DB 설계부터 쿼리 튜닝, 마이그레이션까지",
        "sections": [
            {"title": "📌 스키마 설계 및 인덱스", "pairs": [
                ("Should we go with a relational SQL or a NoSQL database for this?", "이건 관계형 SQL로 갈까요, 아니면 NoSQL 데이터베이스로 갈까요?"),
                ("Let's normalize the schema to avoid data redundancy.", "데이터 중복을 피하기 위해 스키마를 정규화(Normalize) 합시다."),
                ("We desperately need to add an index on the user_id column.", "user_id 컬럼에 인덱스를 추가하는 게 시급합니다."),
                ("The transactions table is getting insanely large.", "트랜잭션 테이블이 미친 듯이 커지고 있어요."),
                ("We should probably partition the data by month.", "데이터를 월별로 파티셔닝해야 할 것 같아요."),
            ]},
            {"title": "📌 쿼리 성능 및 병목", "pairs": [
                ("This join query is taking way too long to execute.", "이 조인 쿼리 실행 시간이 너무 오래 걸리네요."),
                ("We've run into the classic N+1 query problem.", "우리가 그 고전적인 N+1 쿼리 문제에 직면했네요."),
                ("Can someone check the query execution plan (EXPLAIN)?", "누가 쿼리 실행 계획(EXPLAIN) 좀 확인해 주실래요?"),
                ("We're experiencing a lot of deadlocks during peak hours.", "피크 시간에 데드락(교착 상태)이 엄청나게 발생하고 있어요."),
                ("Let's introduce Redis caching for the most frequently accessed data.", "가장 빈번하게 접근하는 데이터는 레디스 캐싱을 도입합시다."),
            ]},
            {"title": "📌 마이그레이션 및 백업 (안전제일)", "pairs": [
                ("We need to run a major database migration tonight.", "오늘 밤 메이저급 데이터베이스 마이그레이션을 돌려야 해요."),
                ("Is this migration script backward-compatible with the old app?", "이 마이그레이션 스크립트는 구버전 앱과 하위 호환이 되나요?"),
                ("Please make sure you take a full snapshot backup before migrating.", "마이그레이션 전에 반드시 풀 스냅샷 백업을 떠두세요."),
                ("What's our rollback plan if the migration fails?", "마이그레이션 실패 시 우리의 롤백 계획은 뭡니까?"),
            ]},
        ],
        "tip": '"N+1 query problem"은 ORM(Hibernate, TypeORM 등)을 쓸 때 1개의 부모 데이터를 가져온 뒤 연관된 N개의 자식 데이터를 가져오느라 쓸데없이 쿼리가 N번 더 날아가는 치명적 성능 저하 문제를 말합니다.\n데이터 작업 전 서구권 동료들이 가장 많이 묻는 말: "Did you take a backup?" (백업 떴어?)',
    },
]

if __name__ == "__main__":
    output_dir = os.path.dirname(os.path.abspath(__file__))
    print("Phase 3: 개발자 & 테크 회화 (Day 29-42) - 대폭 확장판 생성 중...")
    write_days(DAYS, output_dir)
    print("Done!")
