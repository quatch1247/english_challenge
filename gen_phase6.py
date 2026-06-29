#!/usr/bin/env python3
"""Phase 6: 원어민 필수 관용어 & 고급 슬랭 (Day 71-84) - 대폭 확장판"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from template import write_days

DAYS = [
    {
        "day": 71, "phase": 6,
        "title_en": "Idioms for Starting & Initiating",
        "title_kr": "시작과 착수 관련 관용어",
        "desc": "무언가를 본격적으로 시작할 때 쓰는 네이티브 표현들",
        "sections": [
            {"title": "📌 Get the ball rolling", "pairs": [
                ("Let's get the ball rolling on this new project.", "이 새 프로젝트의 공을 굴려봅시다 (본격적으로 시작해봅시다)."),
                ("Who is going to get the ball rolling in this meeting?", "이번 회의에서 누가 먼저 총대를 메고 시작할 건가요?"),
                ("Once we get the ball rolling, it'll be much easier.", "일단 시작을 끊고 나면, 훨씬 쉬워질 겁니다."),
            ]},
            {"title": "📌 Hit the ground running", "pairs": [
                ("We need someone who can hit the ground running.", "우리는 오자마자 바로 실전 투입되어 뛸 수 있는 사람이 필요해요."),
                ("I did a lot of research so I can hit the ground running on day one.", "첫날부터 바로 성과를 내기 위해 연구를 많이 해뒀습니다."),
                ("No time for training, you just have to hit the ground running.", "교육받을 시간 없어요. 즉시 실전 모드로 돌입해야 합니다."),
            ]},
            {"title": "📌 Learn the ropes", "pairs": [
                ("I'm still learning the ropes around here.", "저 아직 여기 일(밧줄 묶는 법)을 배우고 있는 중이에요 (수습 기간)."),
                ("Sarah will help you learn the ropes.", "사라가 당신이 업무를 파악하도록 도와줄 겁니다."),
                ("It takes a few weeks to really learn the ropes.", "실제 업무 요령을 터득하는 데 몇 주 걸립니다."),
            ]},
            {"title": "📌 Start from scratch", "pairs": [
                ("The code was a mess, so we had to start from scratch.", "코드가 엉망이라 우리는 바닥부터(아예 처음부터) 다시 시작해야 했어요."),
                ("I built this entire application from scratch.", "제가 이 전체 어플리케이션을 제로 베이스에서 만들었습니다."),
            ]},
        ],
        "tip": '"Get the ball rolling"은 멈춰있는 공을 굴려 관성을 만든다는 뜻으로, 회의나 프로젝트의 "물꼬를 트다"라는 의미로 매일 쓰입니다.\n"Learn the ropes"는 과거 선원들이 배에서 수많은 밧줄 다루는 법을 배우던 것에서 유래한 말로, "신입이 업무 요령을 터득하다"라는 뜻입니다.',
    },
    {
        "day": 72, "phase": 6,
        "title_en": "Idioms for Agreement & Alignment",
        "title_kr": "동의와 조율 관련 관용어",
        "desc": "팀원들과 같은 방향을 바라보고 있음을 표현하기",
        "sections": [
            {"title": "📌 On the same page", "pairs": [
                ("I just want to make sure we're on the same page.", "우리가 같은 생각(같은 페이지)을 하고 있는지 확실히 해두고 싶어요."),
                ("Are we all on the same page regarding the deadline?", "마감일에 대해 우리 모두 이견이 없는 거죠?"),
                ("We were completely not on the same page.", "우리는 완전히 동상이몽이었어 (딴소리하고 있었어)."),
            ]},
            {"title": "📌 See eye to eye", "pairs": [
                ("My boss and I don't always see eye to eye.", "제 상사와 제가 항상 의견이 일치하는(눈이 맞는) 건 아닙니다."),
                ("I'm glad we finally see eye to eye on this issue.", "마침내 이 문제에 대해 우리가 뜻을 같이하게 되어 기쁩니다."),
                ("We rarely see eye to eye on architectural decisions.", "우린 아키텍처 결정에 있어서 거의 의견이 맞지 않아요."),
            ]},
            {"title": "📌 Preach to the choir", "pairs": [
                ("You're preaching to the choir, man. I completely agree.", "이미 찬양대에게 설교하는 격이야 (나도 이미 완전히 동의해)."),
                ("I know I'm preaching to the choir, but security is vital.", "입 아프게 당연한 소리 하는 거 알지만, 보안은 필수적입니다."),
            ]},
            {"title": "📌 Get on board", "pairs": [
                ("We need to get the marketing team on board with this idea.", "이 아이디어에 마케팅 팀이 탑승(동참)하도록 만들어야 해."),
                ("I wasn't sure at first, but now I'm fully on board.", "처음엔 확신이 없었지만 지금은 전적으로 찬성(합류)합니다."),
            ]},
        ],
        "tip": '"Preach to the choir" (성가대에게 설교하다)는 이미 신앙심이 깊어 노래까지 부르는 성가대에게 교회 나오라고 설교하는 상황입니다. 즉, "이미 내 말에 완벽히 동의하는 사람에게 굳이 입 아프게 설득하려 한다"는 뜻의 위트 있는 표현입니다.',
    },
    {
        "day": 73, "phase": 6,
        "title_en": "Idioms for Honesty & Directness",
        "title_kr": "솔직함과 직설 관련 관용어",
        "desc": "돌려 말하지 않고 뼈 때리며 빙빙 돌리지 않기",
        "sections": [
            {"title": "📌 Beat around the bush", "pairs": [
                ("Stop beating around the bush and get to the point.", "주변 변죽 그만 울리고(빙빙 돌려 말하지 말고) 본론으로 들어가요."),
                ("I'm not going to beat around the bush. We're out of money.", "돌려 말하지 않겠습니다. 우리 돈 다 떨어졌어요."),
                ("He kept beating around the bush for 10 minutes.", "그는 10분 동안 계속 말을 빙빙 돌렸어요."),
            ]},
            {"title": "📌 Call a spade a spade", "pairs": [
                ("Let's call a spade a spade: this product is a failure.", "삽을 삽이라 부릅시다(솔직히 인정합시다). 이 제품은 실패작이에요."),
                ("I always call a spade a spade, even if it hurts feelings.", "전 기분이 상할지언정 항상 있는 그대로 직설적으로 말합니다."),
            ]},
            {"title": "📌 Put one's cards on the table", "pairs": [
                ("I'm going to put all my cards on the table.", "제 카드를 테이블에 다 내려놓을게요 (숨김없이 다 말할게요)."),
                ("We need to put our cards on the table if we want to resolve this.", "이걸 해결하려면 우리 서로 패를 다 까고(솔직하게) 얘기해야 해요."),
            ]},
            {"title": "📌 Read between the lines", "pairs": [
                ("If you read between the lines, she's actually saying no.", "행간을 잘 읽어보면(눈치채보면), 그녀는 사실 안 된다고 하는 거예요."),
                ("You have to read between the lines with these corporate emails.", "이런 딱딱한 회사 이메일들은 속뜻을 잘 파악해야 해."),
            ]},
        ],
        "tip": '"Beat around the bush" (덤불 주변을 두드리다)는 사냥꾼이 새를 잡을 때 정면으로 안 가고 주변 덤불만 치면서 겁을 주는 행동에서 유래하여, "핵심을 찌르지 못하고 변죽만 울리며 돌려 말하다"는 뜻이 되었습니다. 서구권에서는 "직설적으로 말해!"라고 할 때 가장 많이 씁니다.',
    },
    {
        "day": 74, "phase": 6,
        "title_en": "Idioms for Working Hard & Overworking",
        "title_kr": "야근과 고강도 노동 관련 관용어",
        "desc": "밤새워 일하고 녹초가 되었을 때의 생생한 표현",
        "sections": [
            {"title": "📌 Burn the midnight oil", "pairs": [
                ("I had to burn the midnight oil to finish this presentation.", "이 발표 자료 끝내느라 한밤중까지 등불을 태웠어요(밤새웠어요)."),
                ("We've been burning the midnight oil all week.", "우린 이번 주 내내 야근하며 밤을 새우고 있어요."),
            ]},
            {"title": "📌 Pull an all-nighter", "pairs": [
                ("I pulled an all-nighter fixing that critical bug.", "그 치명적인 버그 고치느라 꼬박 밤을 샜어(All-nighter)."),
                ("I'm getting too old to pull all-nighters.", "이제 밤샘 작업하기엔 내가 너무 늙었나 봐."),
            ]},
            {"title": "📌 Go the extra mile", "pairs": [
                ("Sarah always goes the extra mile for our clients.", "사라는 우리 고객들을 위해 항상 기대 이상의 노력(1마일 더 가기)을 해."),
                ("We need to go the extra mile to win this contract.", "이 계약을 따내려면 남들보다 한 발 더 뛰어야 해."),
            ]},
            {"title": "📌 Crunch time", "pairs": [
                ("It's crunch time, team. We have 48 hours left.", "팀원들, 이제 크런치 타임(초긴장 집중 마감 기간)입니다. 48시간 남았어요."),
                ("I can handle the stress, but I hate the constant crunch time.", "스트레스는 견디겠는데, 끊임없는 크런치 모드는 질색이야."),
            ]},
            {"title": "📌 Burn the candle at both ends", "pairs": [
                ("You're burning the candle at both ends. You're going to get sick.", "너 양쪽으로 양초를 다 태우고 있잖아(밤낮없이 과로하잖아). 병날 거야."),
            ]},
        ],
        "tip": '"Burn the candle at both ends"는 양초의 위아래를 동시에 불태운다는 뜻으로, 낮에는 본업 하랴 밤에는 사이드 프로젝트 하랴 쉴 틈 없이 혹사하며 에너지를 고갈시키는 짓을 묘사하는 훌륭한 문학적 관용어입니다.\n"Go the extra mile"은 남들이 시킨 것(1마일)보다 한 발 더(extra mile) 간다는 뜻으로 직장에서 쓸 수 있는 최고의 칭찬입니다.',
    },
    {
        "day": 75, "phase": 6,
        "title_en": "Idioms for Confusion & Cluelessness",
        "title_kr": "혼란과 무지 관련 관용어",
        "desc": "도대체 무슨 일이 일어나는지 하나도 모를 때",
        "sections": [
            {"title": "📌 In the dark", "pairs": [
                ("I'm completely in the dark about the new management changes.", "새 경영진 교체에 대해 전 완전히 어둠 속에 있어요(아무것도 몰라요)."),
                ("Don't keep me in the dark. Tell me what's going on.", "날 아무것도 모르게 내버려 두지 마. 무슨 일인지 말해줘."),
            ]},
            {"title": "📌 Over one's head", "pairs": [
                ("This advanced math is completely over my head.", "이 고급 수학은 내 머리 위로 휙 날아가요 (내 수준을 벗어나서 전혀 이해 안 돼요)."),
                ("I tried reading the documentation, but it was way over my head.", "공식 문서를 읽어보려 했지만 내 수준을 한참 벗어나서 무슨 말인지 모르겠어."),
            ]},
            {"title": "📌 Wrap one's head around", "pairs": [
                ("I just can't wrap my head around this new framework.", "이 새 프레임워크는 도무지 내 머리로 감싸(이해) 안을 수가 없어."),
                ("Give me a minute to wrap my head around these numbers.", "이 수치들을 머리로 이해할 수 있게 1분만 시간 좀 줘."),
            ]},
            {"title": "📌 Lost one's train of thought", "pairs": [
                ("Wait, what was I saying? I lost my train of thought.", "잠깐, 나 무슨 말 하고 있었지? 생각의 기차(흐름)를 놓쳐버렸어."),
                ("Your question completely derailed my train of thought.", "네 질문 때문에 내 생각의 흐름이 완전히 탈선해버렸어(까먹었어)."),
            ]},
        ],
        "tip": '"Over my head"는 상대의 농담이나 어려운 개념이 내 머리 위를 지나쳐 버려서 하나도 캐치(이해)하지 못했다는 매우 시각적이고 유용한 슬랭입니다.\n"Train of thought"는 생각이 기차 칸처럼 줄줄이 이어지는 것을 묘사한 표현으로, 대화 중 갑자기 내가 하던 말을 까먹었을 때 원어민이 100% 쓰는 문장입니다.',
    },
    {
        "day": 76, "phase": 6,
        "title_en": "Idioms for Risk & Caution",
        "title_kr": "리스크와 경고 관련 관용어",
        "desc": "위험을 무릅쓰거나, 안전하게 가자고 제안할 때",
        "sections": [
            {"title": "📌 Play it safe", "pairs": [
                ("Let's play it safe and back up the database again.", "안전하게 갑시다(모험하지 맙시다). DB 백업 한 번 더 하죠."),
                ("I'd rather play it safe than sorry.", "나중에 후회하느니 안전하게 가는 게 낫지."),
            ]},
            {"title": "📌 On thin ice", "pairs": [
                ("You are skating on thin ice with the boss right now.", "너 지금 사장님 상대로 살얼음판을 걷고(스케이트 타고) 있는 거야."),
                ("If you miss another deadline, you'll be on very thin ice.", "마감일을 한 번 더 어기면 넌 정말 아슬아슬한 상황에 처할 거야."),
            ]},
            {"title": "📌 Put all eggs in one basket", "pairs": [
                ("We shouldn't put all our eggs in one basket by relying on AWS only.", "오직 AWS에만 의존해서 한 바구니에 모든 계란을 담는(올인하는) 짓은 해선 안 돼."),
                ("Diversify your investments. Don't put all your eggs in one basket.", "투자를 다각화해. 한곳에 몰빵하지 마."),
            ]},
            {"title": "📌 Stick one's neck out", "pairs": [
                ("I stuck my neck out for you, and you let me down.", "내가 널 위해 내 목을 내밀었는데(위험을 감수했는데), 넌 날 실망시켰어."),
                ("Nobody wants to stick their neck out for this crazy idea.", "누구도 이 미친 아이디어를 위해 총대 메고 모험하려 하지 않아."),
            ]},
            {"title": "📌 By the book", "pairs": [
                ("The compliance team does everything strictly by the book.", "컴플라이언스(준법) 팀은 모든 것을 엄격하게 원칙대로(책대로) 처리해."),
                ("We have to do this migration completely by the book.", "이번 마이그레이션은 철저하게 매뉴얼(FM)대로 해야 해."),
            ]},
        ],
        "tip": '"Stick one\'s neck out"은 단두대에 목을 내미는(또는 거북이가 숨어있지 않고 목을 빼는) 것처럼, 타인을 위해 비난이나 실패의 위험을 감수하며 나서는(총대 메는) 용기를 뜻합니다.\n"By the book"은 한국에서 "FM대로 한다" (Field Manual)라고 하는 것과 완벽히 똑같은 뜻의 영어 관용어입니다.',
    },
    {
        "day": 77, "phase": 6,
        "title_en": "Idioms for Success & Victory",
        "title_kr": "대성공과 승리 관련 관용어",
        "desc": "프로젝트 대박, 압도적인 승리를 자축할 때",
        "sections": [
            {"title": "📌 Knock it out of the park", "pairs": [
                ("You absolutely knocked that presentation out of the park!", "오늘 프레젠테이션 완전 장외 홈런(대박)을 쳤어!"),
                ("The marketing team knocked it out of the park with this campaign.", "마케팅 팀이 이번 캠페인으로 완전 대박을 쳤어."),
            ]},
            {"title": "📌 Fly with flying colors", "pairs": [
                ("She passed the coding interview with flying colors.", "그녀는 펄럭이는 깃발들과 함께(압도적이고 화려하게) 코딩 면접을 통과했어."),
                ("The new server handled the traffic spike with flying colors.", "새 서버가 트래픽 급증을 아주 가뿐하고 멋지게 처리해냈어."),
            ]},
            {"title": "📌 Nail it", "pairs": [
                ("I was so nervous, but I absolutely nailed the interview.", "너무 긴장했지만, 면접을 완벽하게 해냈어(못질을 정확히 했어)."),
                ("Nailed it!", "완벽해! / 조졌어!(긍정적 의미) (하이파이브하며 가장 많이 쓰는 말)"),
            ]},
            {"title": "📌 Ahead of the pack / curve", "pairs": [
                ("Our company is miles ahead of the pack in AI tech.", "우리 회사는 AI 기술에 있어서 무리(경쟁자들)보다 한참 앞서 있어."),
                ("You have to constantly read to stay ahead of the curve.", "트렌드에 뒤처지지 않고(곡선 앞서가기) 앞서가려면 끊임없이 책을 읽어야 해."),
            ]},
        ],
        "tip": '"Knock it out of the park"는 야구에서 공을 구장 밖으로 날려버리는 장외 홈런에서 유래한 말로, 비즈니스 성과나 발표를 기가 막히게 잘해냈을 때 쓰는 최고의 찬사입니다.\n"Nail it"은 망치로 못의 대가리를 정확히 한 번에 때려박는 것에서 유래하여, "완벽하게 해내다"라는 뜻의 매우 트렌디하고 대중적인 슬랭입니다.',
    },
    {
        "day": 78, "phase": 6,
        "title_en": "Idioms for Failure & Surrender",
        "title_kr": "실패와 포기 관련 관용어",
        "desc": "계획이 망가지거나 항복을 선언해야 할 때",
        "sections": [
            {"title": "📌 Throw in the towel", "pairs": [
                ("I've been trying to fix this bug for hours. I'm ready to throw in the towel.", "이 버그 고치려고 몇 시간째인데. 이제 수건 던질래(항복할래/포기할래)."),
                ("Don't throw in the towel just yet. Let me help you.", "아직 포기하지 마. 내가 도와줄게."),
            ]},
            {"title": "📌 Back to the drawing board", "pairs": [
                ("The client rejected our proposal, so it's back to the drawing board.", "고객이 제안을 거절했어. 다시 제도판으로 돌아가야 해 (완전 처음부터 다시 기획해야 해)."),
                ("Our A/B test failed completely. Back to the drawing board.", "A/B 테스트가 완전 실패했네. 기획 단계로 돌아가자."),
            ]},
            {"title": "📌 Go down in flames", "pairs": [
                ("The product launch went down in flames.", "제품 출시가 불길에 휩싸여 추락했어 (완전히 폭망했어)."),
                ("If we're going to fail, let's at least not go down in flames.", "우리가 실패하더라도, 적어도 처참하게 타죽진 말자(장렬하게 전사하자)."),
            ]},
            {"title": "📌 Miss the boat", "pairs": [
                ("We didn't invest in crypto early on, and we totally missed the boat.", "초창기에 코인에 투자 안 해서, 우린 완전히 배를 놓쳤어(기회를 날렸어)."),
                ("Apply for the job today before you miss the boat.", "기회 날리기 전에 당장 오늘 그 직장에 지원해."),
            ]},
        ],
        "tip": '"Throw in the towel"은 권투 경기에서 선수가 너무 많이 맞을 때 코치가 링 안으로 흰 수건을 던져 기권하는 것에서 유래한 말입니다.\n"Back to the drawing board" (제도판으로 돌아가자)는 이미 한참 진행했던 프로젝트가 실패해서 스케치북(기획)부터 다시 시작해야 하는 참담하지만 흔한 상황을 묘사합니다.',
    },
    {
        "day": 79, "phase": 6,
        "title_en": "Money & Cost Idioms",
        "title_kr": "돈과 비용 관련 관용어",
        "desc": "비싸다, 싸다, 파산했다를 표현하는 네이티브 슬랭",
        "sections": [
            {"title": "📌 Cost an arm and a leg", "pairs": [
                ("I'd love to buy a Macbook Pro, but it costs an arm and a leg.", "맥북 프로 진짜 사고 싶은데, 팔다리를 하나씩 내줘야 할 정도로 너무 비싸."),
                ("We can't rent that office. It'll cost us an arm and a leg.", "그 사무실 임대 못 해. 우리 기둥뿌리가 뽑힐 정도로 비싸다고."),
            ]},
            {"title": "📌 A rip-off", "pairs": [
                ("Thirty dollars for a cup of coffee? That's a total rip-off!", "커피 한 잔에 30달러라고? 완전 바가지(날강도)네!"),
                ("Don't buy software from them. It's a massive rip-off.", "그 회사 소프트웨어 사지 마. 엄청난 바가지야."),
            ]},
            {"title": "📌 Break the bank", "pairs": [
                ("We need a marketing strategy that won't break the bank.", "은행을 파산시키지 않을(예산을 초과하지 않을 저렴한) 마케팅 전략이 필요해."),
                ("It's a nice dinner, but it won't break the bank.", "꽤 근사한 저녁이지만, 그렇다고 지갑이 거덜 날 정도는 아니야."),
            ]},
            {"title": "📌 Bang for your buck", "pairs": [
                ("This mid-range server gives you the most bang for your buck.", "이 중급 서버가 네 돈(buck) 대비 최고의 폭발력(bang)을 줘 (가성비 최고야)."),
                ("We want to get the biggest bang for our buck with this ad campaign.", "이 광고 캠페인으로 우리 예산 대비 최고의 가성비(효율)를 뽑아내고 싶어."),
            ]},
            {"title": "📌 Pick up the tab / On a shoestring", "pairs": [
                ("Don't worry about dinner. The company is picking up the tab.", "저녁 식사값 걱정 마. 회사가 계산서(tab) 낼 거니까(법카 찬스)."),
                ("We launched the startup on a shoestring budget.", "우리는 끊어지기 직전의 신발 끈 같은 초저예산으로 스타트업을 시작했어."),
            ]},
        ],
        "tip": '"Bang for your buck" (너의 1달러 대비 폭발력)은 한국어로 "가성비(Cost-effectiveness)"를 가장 완벽하고 찰지게 번역할 수 있는 최고의 슬랭입니다.\n"Cost an arm and a leg"는 내 몸의 팔다리를 잘라 바쳐야 살 수 있을 만큼 터무니없이 비싼 물건을 비꼴 때 씁니다.',
    },
    {
        "day": 80, "phase": 6,
        "title_en": "Describing People & Personalities",
        "title_kr": "사람 & 성격 묘사 관용어",
        "desc": "원어민들이 사람을 평가할 때 쓰는 재미있는 표현들",
        "sections": [
            {"title": "📌 긍정적인 성격 (Good eggs)", "pairs": [
                ("He's very down-to-earth despite his massive success.", "그는 엄청난 성공에도 불구하고 아주 땅에 발붙인(허세 없고 겸손한) 사람이야."),
                ("She is a real go-getter. She never gives up.", "그녀는 진짜 쟁취하는 사람(진취적이고 야망 있는 사람)이야. 절대 포기 안 해."),
                ("I love working with John. He's a smart cookie.", "난 존이랑 일하는 게 좋아. 그는 꽤 똑똑한 녀석이거든."),
                ("Sarah is a real people person. Everyone loves her.", "사라는 진짜 사람을 좋아하는 사교적인 사람(인싸)이야. 모두가 그녀를 좋아하지."),
            ]},
            {"title": "📌 부정적인 성격 (Bad apples)", "pairs": [
                ("My roommate is such a couch potato. He never goes outside.", "내 룸메이트는 완전 소파 위의 감자(TV만 보는 게으름뱅이)야. 밖을 안 나가."),
                ("Don't be such a back-seat driver. Let me code my way.", "뒷좌석 운전자(이래라저래라 훈수 두는 사람)처럼 굴지 마. 내 방식대로 코딩하게 둬."),
                ("He's a bit of a know-it-all, which can be annoying.", "그는 약간 다 아는 척하는 꼰대(Know-it-all)라서 짜증 날 때가 있어."),
                ("Our new manager is a total control freak.", "우리 새 매니저는 완전 통제광(사사건건 간섭하는 사람)이야."),
            ]},
            {"title": "📌 기분 및 성향 묘사", "pairs": [
                ("I wouldn't talk to him right now. He has a short fuse.", "지금은 걔한테 말 안 거는 게 좋아. 걔 퓨즈가 짧아 (화약에 금방 불붙듯 욱하는 성질이 있어)."),
                ("She's a bit of a loose cannon. You never know what she'll say.", "그녀는 고삐 풀린 대포(어디로 튈지 모르는 시한폭탄) 같아. 무슨 말을 할지 예측 불가야."),
                ("He's a tough nut to crack.", "그 사람은 참 까기 힘든 호두야 (속마음을 알기 힘들고 설득하기 어려운 사람)."),
            ]},
        ],
        "tip": '"Down-to-earth"는 하늘에 붕 떠서 구름 잡는 허세를 부리지 않고 대지에 굳게 발을 디디고 있는 진실되고 소박한 사람을 뜻하는 최고의 칭찬입니다.\n"Back-seat driver"는 운전대는 내가 잡았는데 뒤에 앉아서 "우회전해라, 브레이크 밟아라" 잔소리하는 사람으로, 훈수충이나 마이크로 매니저를 비꼴 때 씁니다.',
    },
    {
        "day": 81, "phase": 6,
        "title_en": "Time & Urgency Idioms",
        "title_kr": "시간과 긴급함 관련 관용어",
        "desc": "시간이 촉박하거나 때를 놓쳤음을 표현하기",
        "sections": [
            {"title": "📌 At the eleventh hour", "pairs": [
                ("They changed the requirements at the eleventh hour.", "그들은 11번째 시간(마감 직전 막판)에 요구사항을 바꿨어요."),
                ("We managed to submit the proposal at the eleventh hour.", "우린 마감 직전 아슬아슬하게 제안서를 간신히 제출했어요."),
            ]},
            {"title": "📌 In the nick of time", "pairs": [
                ("The server restarted in the nick of time before crashing completely.", "서버가 완전히 뻗기 직전(In the nick of time) 찰나에 재시작되었어요."),
                ("I arrived at the airport just in the nick of time.", "공항에 진짜 숨넘어가기 직전 아슬아슬하게 도착했어요."),
            ]},
            {"title": "📌 Call it a day", "pairs": [
                ("We've been coding for 10 hours. Let's call it a day.", "우리 10시간이나 코딩했어. 오늘은 이걸로 하루를 끝내자(퇴근하자)."),
                ("I'm exhausted. I'm going to call it a night.", "나 너무 지쳤어. 오늘은 이만 자러 갈래(밤을 마무리할래)."),
            ]},
            {"title": "📌 Beat the clock", "pairs": [
                ("We have to beat the clock to finish this feature by Friday.", "금요일까지 이 기능 끝내려면 시계와 싸워 이겨야(시간에 쫓겨 서둘러야) 해."),
                ("They managed to beat the clock and launch on schedule.", "그들은 시간과의 싸움에서 이기고 예정대로 출시해 냈어."),
            ]},
            {"title": "📌 Around the clock", "pairs": [
                ("The customer support team is working around the clock.", "고객 지원팀은 시계를 빙빙 돌며(24시간 내내 쉬지 않고) 일하고 있습니다."),
                ("We've been monitoring the servers around the clock.", "우리는 24시간 철야로 서버를 모니터링하고 있어요."),
            ]},
        ],
        "tip": '"At the eleventh hour"는 성경(마태복음)에서 저녁 6시(12시) 퇴근 직전인 오후 5시(11시)에 고용된 일꾼 이야기에서 유래하여 "마감 직전 마지막 순간"을 뜻합니다.\n"Call it a day"는 직장인들이 퇴근할 때 인사말처럼 "자 이제 하루 접자!"라는 느낌으로 쓰는 가장 완벽한 퇴근 선언문입니다.',
    },
    {
        "day": 82, "phase": 6,
        "title_en": "Idioms for Focus & Distraction",
        "title_kr": "집중과 산만함 관련 관용어",
        "desc": "정신 차리고 몰입하거나, 딴청 피울 때",
        "sections": [
            {"title": "📌 Get one's act together", "pairs": [
                ("If he doesn't get his act together, he's going to be fired.", "그가 정신 똑바로 차리지(행실을 바르게 하지) 않으면 해고될 거야."),
                ("I really need to get my act together and start studying.", "나 진짜 정신 차리고 공부 좀 시작해야 해."),
            ]},
            {"title": "📌 On the ball", "pairs": [
                ("Sarah is really on the ball today. She caught every bug.", "사라는 오늘 진짜 공 위에 올라타 있어(완전 빠릿빠릿해). 버그를 다 잡아냈어."),
                ("You need to be on the ball during this negotiation.", "이번 협상 동안 너 완전 정신 바짝 차리고 예리하게 굴어야 해."),
            ]},
            {"title": "📌 Lose one's touch", "pairs": [
                ("I couldn't fix that simple bug. I think I'm losing my touch.", "그 간단한 버그도 못 고치다니. 내 감(터치)을 잃어가고 있나 봐."),
                ("He used to be a great salesman, but he's lost his touch.", "그는 예전에 훌륭한 세일즈맨이었는데, 이젠 예전 기량을 잃었어."),
            ]},
            {"title": "📌 In the zone", "pairs": [
                ("Don't bother me right now. I'm in the zone.", "지금 나 건드리지 마. 나 완전 몰입 상태(무아지경)야."),
                ("When he's in the zone, he can write a thousand lines of code an hour.", "그가 존(Zone)에 들어가면, 한 시간에 코드 천 줄도 짜."),
            ]},
            {"title": "📌 Space out", "pairs": [
                ("Sorry, I spaced out for a second. What did you say?", "미안, 나 잠깐 우주로 날아갔었어(멍 때렸어). 뭐라고 했어?"),
                ("I was completely spacing out during that boring meeting.", "나 그 지루한 회의 내내 완전 멍 때리고 있었어."),
            ]},
        ],
        "tip": '"On the ball"은 서커스 곰이 굴러가는 공 위에서 떨어지지 않으려 고도의 집중과 균형을 유지하는 모습에서 유래하여 "일 처리가 빠릿빠릿하고 상황 파악이 빠르다"는 최고의 칭찬입니다.\n"In the zone"은 스포츠 선수나 개발자가 고도의 몰입 상태(Flow)에 빠져 외부 소음이 안 들리는 미친 집중의 상태를 뜻합니다.',
    },
    {
        "day": 83, "phase": 6,
        "title_en": "Idioms for Rules & Control",
        "title_kr": "규칙과 통제 관련 관용어",
        "desc": "상황을 장악하거나 선을 넘지 않도록 주의 줄 때",
        "sections": [
            {"title": "📌 Cross the line", "pairs": [
                ("I think you crossed the line with that joke.", "너 방금 그 농담은 선 넘은 것 같아."),
                ("It's okay to be ambitious, but don't cross the ethical line.", "야망을 가지는 건 좋지만, 윤리적인 선은 넘지 마."),
            ]},
            {"title": "📌 Cut corners", "pairs": [
                ("We can't afford to cut corners on security.", "우리는 보안에 있어서 모서리를 자르는(지름길로 가려 대충 하는) 짓을 해선 안 돼."),
                ("They cut corners to save money, and now the server is crashing.", "돈 아끼려고 원칙 안 지키고 대충 하더니, 지금 서버가 뻗고 있잖아."),
            ]},
            {"title": "📌 Pull the strings", "pairs": [
                ("Everyone knows the VP is the one pulling the strings.", "부사장이 뒤에서 줄을 당기는(조종하는) 실세라는 건 모두가 알아."),
                ("I don't have the power, but I know who pulls the strings.", "난 권한이 없지만, 누가 막후 실세인지 알아."),
            ]},
            {"title": "📌 Call the shots", "pairs": [
                ("When the CEO is away, Sarah calls the shots.", "CEO가 부재중일 때는 사라가 사격 통제(최종 결정권자)를 해."),
                ("It's my project, so I'm calling the shots.", "이건 내 프로젝트야, 그러니까 지시는 내가 내려."),
            ]},
            {"title": "📌 Get out of hand", "pairs": [
                ("The argument in the meeting got completely out of hand.", "회의에서의 말다툼이 완전히 손을 벗어났어 (통제 불능이 됐어)."),
                ("We need to fix this memory leak before it gets out of hand.", "이 메모리 누수가 걷잡을 수 없이 커지기 전에 당장 고쳐야 해."),
            ]},
        ],
        "tip": '"Cut corners"는 네모난 길을 정직하게 걷지 않고 모서리를 잔디 밟고 가로질러(지름길로) 가려는 얄팍한 행동에서 유래하여 "돈이나 시간을 아끼려고 원칙을 무시하고 대충대충 퀄리티를 낮추다"라는 아주 중요한 비즈니스 경고성 표현입니다.\n"Call the shots"는 사격장에서 타겟을 지정하고 발사 명령을 내리는 리더의 모습에서 "최종 의사결정권을 갖다"라는 뜻이 되었습니다.',
    },
    {
        "day": 84, "phase": 6,
        "title_en": "Idioms for Secrets & Revelations",
        "title_kr": "비밀과 폭로 관련 관용어",
        "desc": "숨겨진 사실을 폭로하거나 비밀을 유지할 때",
        "sections": [
            {"title": "📌 Spill the beans", "pairs": [
                ("Come on, spill the beans! What's the surprise?", "빨리, 콩을 엎질러(비밀 좀 털어놔 봐)! 깜짝 파티 정체가 뭐야?"),
                ("Don't tell him anything. He always spills the beans.", "그한테 아무 말도 하지 마. 걘 항상 입이 싸서 비밀을 다 불어버려."),
            ]},
            {"title": "📌 Let the cat out of the bag", "pairs": [
                ("I was trying to keep the merger a secret, but John let the cat out of the bag.", "합병 사실을 비밀로 하려 했는데, 존이 가방에서 고양이를 꺼내버렸어(무심코 비밀을 발설했어)."),
                ("Well, the cat is out of the bag now. Everyone knows.", "뭐, 이미 엎질러진 물(비밀이 다 들통난 상태)이네. 다들 알고 있어."),
            ]},
            {"title": "📌 Under the table", "pairs": [
                ("They were making deals under the table.", "그들은 테이블 밑에서(불법적으로/몰래) 거래를 하고 있었어."),
                ("He got paid under the table to avoid taxes.", "그는 세금을 피하려고 탈세(뒷돈)로 돈을 받았어."),
            ]},
            {"title": "📌 Elephant in the room", "pairs": [
                ("We need to address the elephant in the room: our lack of budget.", "방 안의 코끼리(모두가 알지만 꺼리는 명백한 문제), 즉 예산 부족 문제를 논의해야 합니다."),
                ("Everyone knew he was getting fired, but it was the elephant in the room.", "모두 그가 해고될 걸 알았지만, 아무도 감히 그 얘기를 입 밖으로 꺼내지 못했어."),
            ]},
            {"title": "📌 Keep something under wraps", "pairs": [
                ("We are keeping the new product design strictly under wraps.", "새 제품 디자인은 철저하게 포장지 아래에(비밀로) 숨겨두고 있습니다."),
                ("Let's keep this under wraps until the official announcement.", "공식 발표가 있을 때까지 이건 극비에 부칩시다."),
            ]},
        ],
        "tip": '"The elephant in the room"은 방 안에 코끼리라는 엄청나게 거대하고 명백한 문제가 있는데도 사람들이 껄끄러워 모른 척하는 상황을 묘사하는 아주 훌륭한 심리/비즈니스 관용어입니다. 회의 중 불편한 진실을 꺼낼 때 "Let\'s address the elephant in the room"이라고 해보세요.\n"Let the cat out of the bag"은 시장에서 비싼 돼지 대신 몰래 자루에 넣어둔 고양이가 튀어나와 사기 친 게 들통난 것에서 유래한 유서 깊은 관용어입니다.',
    },
]

if __name__ == "__main__":
    output_dir = os.path.dirname(os.path.abspath(__file__))
    print("Phase 6: 관용어 & 고급 슬랭 (Day 71-84) - 대폭 확장판 생성 중...")
    write_days(DAYS, output_dir)
    print("Done!")
