#!/usr/bin/env python3
"""Phase 5: 소셜 & 관계 구축 (Day 57-70) - 대폭 확장판"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from template import write_days

DAYS = [
    {
        "day": 57, "phase": 5,
        "title_en": "Getting to Know Coworkers",
        "title_kr": "동료와 친해지기",
        "desc": "일 얘기 말고 사적인 대화로 벽 허물기",
        "sections": [
            {"title": "📌 취미 및 여가 시간 묻기", "pairs": [
                ("What do you like to do outside of work?", "퇴근 후(일 밖에서)에는 주로 뭐 하는 거 좋아하세요?"),
                ("Are you much of a reader?", "책 읽는 거 좋아하시는 편인가요?"),
                ("I'm trying to pick up a new hobby lately. Any suggestions?", "요즘 새로운 취미를 가져보려 하는데, 추천할 만한 거 있나요?"),
                ("I spend most of my weekends hiking or cycling.", "전 주말 대부분을 등산이나 자전거 타는 데 써요."),
                ("I'm a bit of a homebody. I just binge-watch Netflix.", "전 약간 집순이/집돌이(Homebody)예요. 그냥 넷플릭스 몰아보기 하죠."),
            ]},
            {"title": "📌 관심사 및 공감대 형성", "pairs": [
                ("No way, you're into photography too?", "말도 안 돼, 당신도 사진 찍는 거 좋아하세요?"),
                ("We have so much in common!", "우리 공통점이 진짜 많네요!"),
                ("I didn't take you for a gamer.", "게임 좋아하시는 분(게이머)일 줄은 몰랐어요."),
                ("That's so cool. How did you get into that?", "너무 멋지네요. 어쩌다 그걸 시작하게 되셨어요?"),
                ("I've always wanted to try that, but never got the chance.", "항상 해보고 싶었는데, 기회가 없었네요."),
            ]},
            {"title": "📌 가벼운 사적인 질문 (선을 넘지 않는 수준)", "pairs": [
                ("Are you from around here originally?", "원래 이 근처(동네) 출신이세요?"),
                ("Do you have any pets?", "혹시 반려동물 키우시나요?"),
                ("How are your kids doing?", "아이들은 잘 지내나요? (상대가 자녀 얘기를 먼저 꺼냈을 때)"),
                ("I love your coffee mug. Where did you get it?", "커피 머그잔 너무 예뻐요. 어디서 사셨어요?"),
            ]},
            {"title": "📌 함께 시간 보내기 제안", "pairs": [
                ("A few of us are grabbing drinks after work. Care to join?", "퇴근하고 몇 명 같이 한잔할 건데, 같이 가실래요?"),
                ("Let's go grab a coffee. My treat this time.", "커피 한잔하러 가시죠. 이번엔 제가 살게요."),
                ("We should do this more often.", "우리 이거(같이 밥먹기/차마시기) 좀 더 자주 해요."),
            ]},
        ],
        "tip": '"Homebody"는 집순이/집돌이를 뜻하는 아주 귀여운 원어민 단어입니다.\n"Care to join?"은 "Do you want to join?"보다 조금 더 격식 있고 부드럽게 권유하는 느낌의 캐주얼한 표현입니다.\n서구권에서는 가족이나 결혼 여부 등 너무 사적인 질문은 상대가 먼저 꺼내기 전엔 묻지 않는 것이 매너입니다.',
    },
    {
        "day": 58, "phase": 5,
        "title_en": "Inviting & Accepting",
        "title_kr": "초대하기 & 수락/거절하기",
        "desc": "홈파티나 저녁 식사에 초대하고 부드럽게 대답하기",
        "sections": [
            {"title": "📌 식사 및 모임 초대 (Inviting)", "pairs": [
                ("I'm having some people over for a BBQ this Saturday.", "이번 토요일에 사람들을 좀 불러서 바비큐 파티를 할 거예요."),
                ("We'd love to have you over for dinner sometime.", "언제 한 번 저녁 식사에 당신을 초대하고 싶네요."),
                ("Are you free to swing by our housewarming party?", "저희 집들이(Housewarming) 파티에 잠깐 들를(Swing by) 시간 되시나요?"),
                ("It's going to be very casual, nothing fancy.", "엄청 캐주얼할 거예요, 거창한 거 아니에요."),
                ("Feel free to bring a plus one if you want.", "원하시면 동반인 1명(Plus one) 데려오셔도 편하게 오세요."),
            ]},
            {"title": "📌 기분 좋게 수락하기 (Accepting)", "pairs": [
                ("That sounds lovely! I'd love to come.", "너무 좋네요! 기꺼이 갈게요."),
                ("Count me in!", "저도 끼워주세요 (갈게요) !"),
                ("Thanks for the invite. What should I bring?", "초대해줘서 고마워요. 제가 뭐 좀 사 갈까요?"),
                ("Should I bring some wine or dessert?", "와인이나 디저트 좀 가져갈까요?"),
                ("What time do you want me there?", "몇 시까지 제가 가면 될까요?"),
            ]},
            {"title": "📌 정중하게 거절하기 (Declining Gracefully)", "pairs": [
                ("I'd really love to, but I already have plans that day.", "정말 가고 싶은데, 그날 이미 약속이 있어요."),
                ("I wish I could, but I'm completely booked this weekend.", "정말 그러고 싶은데, 이번 주말은 일정이 꽉 찼네요."),
                ("Can I take a rain check? Maybe next time.", "다음으로 미뤄도 될까요? 다음 기회에 꼭 할게요."),
                ("Have a great time! I'm bummed I'm going to miss it.", "좋은 시간 보내세요! 저 못 가게 돼서 너무 아쉽네요(bummed)."),
            ]},
            {"title": "📌 도착 직전 / 직후", "pairs": [
                ("I'm on my way. I should be there in 10 minutes.", "가는 중이에요. 10분 안에 도착할 거예요."),
                ("Thanks again for having us.", "초대해 주셔서 다시 한번 감사합니다."),
                ("Your place is absolutely gorgeous.", "집이 정말 너무 아름답네요 (집들이 최고 칭찬)."),
            ]},
        ],
        "tip": '"Swing by"는 지나가는 길에 잠깐 편하게 들르라는 느낌으로 파티 초대의 부담을 덜어주는 마법의 동사입니다.\n미국 등에서는 파티에 갈 때 파트너나 친구를 데려가는 문화가 흔한데, 이때 데려가는 사람을 "Plus one"이라고 부릅니다.\n"I\'m bummed"는 "너무 아쉽다/우울하다"라는 캐주얼한 표현입니다.',
    },
    {
        "day": 59, "phase": 5,
        "title_en": "Dating & Romantic Interest",
        "title_kr": "데이트 & 관심 표현 (이성)",
        "desc": "부담스럽지 않게 호감을 표현하고 데이트 신청하기",
        "sections": [
            {"title": "📌 가벼운 호감 표현 및 플러팅 (Flirting)", "pairs": [
                ("You look really nice today.", "오늘 정말 멋지네요(예쁘네요)."),
                ("I really enjoy talking with you.", "당신과 대화하는 게 정말 즐거워요."),
                ("I love your sense of humor.", "당신의 유머 감각이 너무 좋아요."),
                ("We always seem to bump into each other.", "우리 왠지 항상 우연히 마주치는 것 같네요."),
                ("Has anyone ever told you that you have a great smile?", "미소가 정말 아름답다고(멋지다고) 말해준 사람 있었나요?"),
            ]},
            {"title": "📌 데이트 신청하기 (Asking someone out)", "pairs": [
                ("Would you like to grab a cup of coffee sometime?", "언제 커피 한잔하실래요?"),
                ("Are you seeing anyone at the moment?", "현재 만나고 계신(사귀는) 분 있나요?"),
                ("If you're free this weekend, I'd love to take you out for dinner.", "이번 주말에 시간 되시면, 저녁 식사 대접하고 싶어요 (데이트 신청)."),
                ("Can I get your number? We should hang out sometime.", "번호 좀 주실래요? 언제 한 번 같이 놀아요(시간 보내요)."),
                ("I know a great Italian place downtown. Let's go together.", "시내에 분위기 좋은 이탈리안 식당 알아요. 같이 가요."),
            ]},
            {"title": "📌 수락 또는 간접 거절 (Accepting / Rejecting)", "pairs": [
                ("I'd love that. Sounds like fun.", "너무 좋죠. 재밌겠네요. (수락)"),
                ("Sure, here is my number.", "그럼요, 여기 제 번호예요. (수락)"),
                ("I'm actually seeing someone right now.", "저 사실 지금 만나는 사람이 있어요. (거절)"),
                ("I'm really flattered, but I'm not looking to date right now.", "칭찬은(관심은) 정말 감사하지만, 지금은 누군가를 만날 생각이 없어요. (거절)"),
                ("I think of you more as a friend.", "당신을 친구로 더 생각하는 것 같아요. (친구존 입장)"),
            ]},
            {"title": "📌 데이트 후 애프터", "pairs": [
                ("I had a really great time tonight.", "오늘 밤 정말 즐거웠어요."),
                ("Did you get home safe?", "집에 안전하게 잘 들어갔어요?"),
                ("Let's definitely do this again soon.", "조만간 꼭 다시 만나요."),
            ]},
        ],
        "tip": '"Take someone out"은 내가 돈을 지불하고 상대방을 기분 좋게 식사/데이트에 데려가겠다는 매우 확실한 호감 표현입니다.\n누군가의 고백을 정중히 거절할 때 "I\'m flattered, but..." (나를 그렇게 생각해줘서 우쭐해질 만큼 고맙지만...)이라는 쿠션을 무조건 깔아주는 것이 예의입니다.',
    },
    {
        "day": 60, "phase": 5,
        "title_en": "Family & Close Friends",
        "title_kr": "가족 & 찐친과의 대화",
        "desc": "가장 편안하고 다정한, 혹은 짓궂은 표현들",
        "sections": [
            {"title": "📌 가족 간의 따뜻한 대화", "pairs": [
                ("Did you sleep well? You look tired.", "잘 잤어? 좀 피곤해 보이네."),
                ("Make sure you eat properly, don't skip meals.", "밥 잘 챙겨 먹어, 거르지 말고."),
                ("Call me when you get home so I know you're safe.", "집에 도착하면 안심하게 전화해 줘."),
                ("I'm always here for you, no matter what.", "무슨 일이 있어도 난 항상 네 편이야(여기 있을게)."),
                ("I'm so proud of you, you have no idea.", "내가 너를 얼마나 자랑스러워하는지 넌 모를 거야."),
            ]},
            {"title": "📌 찐친과의 짓궂은 농담 (Banter)", "pairs": [
                ("You idiot, what were you thinking?", "이 바보야, 대체 무슨 생각이었어? (장난)"),
                ("Shut up, you're full of it.", "시끄러워, 허풍 떨지 마 (뻥치시네)."),
                ("Are you out of your mind?", "너 정신 나갔냐? (제정신이야?)"),
                ("I can't believe I'm friends with you.", "너랑 친구라는 게 안 믿긴다 (절레절레)."),
                ("You look like a mess. Rough night?", "너 꼴이 완전 엉망이네. 어제 빡세게 놀았냐?"),
            ]},
            {"title": "📌 고민 상담 & 위로 (Deep Talk)", "pairs": [
                ("You know you can tell me anything, right?", "나한테는 다 말해도 되는 거 알지?"),
                ("I just needed someone to vent to.", "그냥 속마음을 털어놓을(하소연할) 사람이 필요했어."),
                ("I'm so stressed out, I feel like I'm losing my mind.", "스트레스 받아서 미쳐버릴 것 같아."),
                ("Whatever happens, I've got your back.", "무슨 일이 일어나든 내가 네 뒤를 지켜줄게(네 편이야)."),
                ("Just cry it out. It'll make you feel better.", "그냥 시원하게 울어버려. 그럼 기분이 나아질 거야."),
            ]},
            {"title": "📌 싸움 후 화해", "pairs": [
                ("I'm sorry I snapped at you earlier.", "아까 너한테 짜증 내서(톡 쏴서) 미안해."),
                ("Let's just hug it out and forget about it.", "우리 그냥 포옹으로 풀고(Hug it out) 다 잊어버리자."),
            ]},
        ],
        "tip": '"Vent"는 환풍구로 공기를 빼낸다는 뜻으로, 친구에게 답답한 마음이나 분노를 "하소연하며 스트레스를 풀다"라는 의미로 아주 자주 쓰이는 동사입니다.\n"I\'ve got your back" (내가 네 뒤에 있어/널 지지해)는 가족이나 찐친 사이에서 신뢰를 표현하는 최고의 한 마디입니다.',
    },
    {
        "day": 61, "phase": 5,
        "title_en": "Giving Compliments",
        "title_kr": "기분 좋게 칭찬하기",
        "desc": "상대의 외모, 성격, 취향을 진심으로 칭찬하는 법",
        "sections": [
            {"title": "📌 외모/스타일 칭찬 (선을 넘지 않게)", "pairs": [
                ("I love your outfit today! You look stunning.", "오늘 옷차림 너무 예쁘다! 진짜 근사해."),
                ("That color looks incredibly good on you.", "그 색깔 너한테 진짜 잘 어울린다."),
                ("Did you get a haircut? It really suits you.", "머리 잘랐어? 너랑 정말 잘 어울려."),
                ("Where did you buy those shoes? They are so stylish.", "그 신발 어디서 샀어? 엄청 스타일리시하다."),
                ("You have such a great sense of style.", "너 정말 패션 센스가 좋구나."),
            ]},
            {"title": "📌 성격/태도 칭찬", "pairs": [
                ("You are such a good listener.", "너는 정말 남의 말을 잘 들어주는(공감하는) 사람이야."),
                ("I admire how calm you stay under pressure.", "압박감 속에서도 침착함을 유지하는 네 모습이 정말 존경스러워."),
                ("You always know exactly what to say to cheer me up.", "넌 항상 날 기운 나게 하는 정확한 말을 알고 있어."),
                ("Your positivity is so contagious.", "네 긍정적인 에너지는 정말 전염성이 강해(주변을 밝게 해)."),
                ("You have a heart of gold.", "넌 정말 마음씨가 따뜻하고 착해(황금 같은 마음)."),
            ]},
            {"title": "📌 능력/성과 칭찬 (직장/학교)", "pairs": [
                ("You're a natural at this.", "넌 이거에 타고난 재능이 있구나."),
                ("I'm continually amazed by your problem-solving skills.", "너의 문제 해결 능력에 매번 감탄해."),
                ("You handled that difficult client like a total pro.", "그 까다로운 고객을 완전 프로처럼 다루더라."),
                ("Is there anything you can't do?", "도대체 네가 못 하는 게 뭐야? (만능 칭찬)"),
            ]},
            {"title": "📌 칭찬에 센스 있게 답하기", "pairs": [
                ("Oh, stop it. You're making me blush.", "아유, 그만해. 나 얼굴 빨개지잖아 (부끄럽게)."),
                ("Right back at you!", "너도 마찬가지야! (반사/너도 멋져)"),
                ("That's so sweet of you to say.", "그렇게 말해주니 정말 다정하네(고마워)."),
            ]},
        ],
        "tip": '"It suits you" 또는 "It looks good on you"는 헤어스타일, 안경, 옷 등이 "어울린다"고 말할 때 꼭 쓰는 표현입니다.\n"Contagious"는 원래 전염병이 감염된다는 뜻이지만, 긍정적인 에너지나 웃음이 다른 사람에게 "기분 좋게 번진다"고 칭찬할 때 쓰는 최고급 단어입니다.',
    },
    {
        "day": 62, "phase": 5,
        "title_en": "Expressing Sympathy & Condolences",
        "title_kr": "위로와 조의 표하기",
        "desc": "슬픈 일을 겪은 사람에게 영어로 따뜻하게 위로하기",
        "sections": [
            {"title": "📌 일상적인 슬픔/실패 위로하기", "pairs": [
                ("I'm so sorry to hear that you didn't get the job.", "그 회사에 합격하지 못했다니 정말 안타깝다."),
                ("Don't beat yourself up over it. You did your best.", "그 일로 자책하지 마. 넌 최선을 다했어."),
                ("It's their loss, not yours.", "그건 그 회사(혹은 차인 연인)의 손실이지, 네 손실이 아니야."),
                ("I know how much this meant to you.", "이게 너한테 얼마나 큰 의미였는지 나도 알아."),
                ("Everything will work out in the end. Just give it time.", "결국엔 다 잘 될 거야. 그냥 시간을 좀 가져."),
            ]},
            {"title": "📌 투병이나 사고 소식에 위로하기", "pairs": [
                ("I was heartbroken to hear about your accident.", "네 사고 소식을 듣고 내 마음이 너무 아팠어(찢어졌어)."),
                ("I'm keeping you in my thoughts and prayers.", "널 위해 항상 기도하고 생각하고 있을게."),
                ("Please let me know if there's anything I can do to help.", "내가 도울 일이 있다면 제발 무엇이든 말해 줘."),
                ("Take all the time you need to recover.", "회복하는 데 필요한 시간은 얼마든지 충분히 써."),
            ]},
            {"title": "📌 장례식 및 조의 표하기 (Deepest Condolences)", "pairs": [
                ("Please accept my deepest condolences on the passing of your father.", "아버님의 별세에 깊은 애도(Condolences)를 표합니다."),
                ("I am so incredibly sorry for your loss.", "당신의 상실(사별)에 대해 진심으로 깊은 위로를 전합니다."),
                ("Words cannot express how sorry I am.", "제가 얼마나 안타까운지 말로 다 표현할 수가 없네요."),
                ("He was a wonderful person and will be deeply missed.", "그분은 참 훌륭한 분이셨고, 모두가 그를 깊이 그리워할 것입니다."),
                ("I'm here for you if you need a shoulder to cry on.", "기대어 울 어깨가 필요하다면 내가 곁에 있을게."),
            ]},
        ],
        "tip": '"Don\'t beat yourself up"은 직역하면 스스로를 때리지 말라는 뜻으로, "자책하지 마"라는 의미의 아주 흔한 위로의 말입니다.\n장례식이나 사별의 슬픔을 겪는 사람에게는 "I\'m sorry for your loss"가 가장 정중하고 보편적인 조의 표현입니다. (여기서 loss는 죽음, 사별을 돌려 말하는 완곡어법입니다.)',
    },
    {
        "day": 63, "phase": 5,
        "title_en": "Resolving Conflicts & Arguments",
        "title_kr": "갈등 해결 & 말다툼 풀기",
        "desc": "오해를 풀고 건강하게 관계를 회복하는 대화법",
        "sections": [
            {"title": "📌 차분하게 불만 표현하기 (I-statements)", "pairs": [
                ("I feel a bit left out when you make decisions without me.", "나 없이 결정을 내릴 때 난 약간 소외감을 느껴."),
                ("It frustrates me when my messages are ignored.", "내 메시지가 무시당할 때 난 좌절감(화)을 느껴."),
                ("I don't appreciate being spoken to in that tone.", "그런 어조로 내게 말하는 건 불쾌해(달갑지 않아)."),
                ("Can we talk about what happened earlier?", "아까 있었던 일에 대해 대화 좀 할 수 있을까?"),
                ("I want to clear the air between us.", "우리 사이의 불편한 분위기(어색함)를 좀 풀고 싶어."),
            ]},
            {"title": "📌 오해 풀고 상황 쿨다운시키기", "pairs": [
                ("Let's take a step back and calm down first.", "일단 한 발 물러서서 먼저 진정 좀 하자."),
                ("I think we are blowing this out of proportion.", "우리 지금 이 문제를 원래보다 너무 부풀려서 과장하고 있는 것 같아."),
                ("Please try to see this from my perspective.", "제발 내 관점(입장)에서도 이것 좀 봐줄래?"),
                ("I didn't mean it that way. You're twisting my words.", "그런 의도가 아니었어. 네가 내 말을 곡해하고(비틀고) 있잖아."),
                ("Let's not point fingers. Let's fix the problem.", "서로 손가락질(비난)하지 말고, 문제를 고치는 데 집중하자."),
            ]},
            {"title": "📌 사과와 관계 회복", "pairs": [
                ("You're right. I overreacted, and I'm sorry.", "네 말이 맞아. 내가 과잉 반응했어, 미안해."),
                ("I was out of line. I shouldn't have said that.", "내가 선을 넘었어. 그 말은 하지 말았어야 했어."),
                ("Can we just start over?", "우리 그냥 다시 시작(리셋)할 수 있을까?"),
                ("I value our friendship too much to fight over this.", "이런 걸로 싸우기엔 우리 우정이 너무 소중해."),
            ]},
            {"title": "📌 평행선 달릴 때", "pairs": [
                ("Let's agree to disagree on this.", "이 건은 서로 의견이 다르다는 걸 쿨하게 인정하고 넘어가자."),
                ("I need some space right now. We'll talk later.", "나 지금 혼자만의 시간(공간)이 필요해. 나중에 얘기하자."),
            ]},
        ],
        "tip": '"Clear the air"는 갈등 후 탁해진 공기를 환기하듯, 어색하거나 앙금이 남은 감정을 털어내고 오해를 풀자고 할 때 쓰는 완벽한 관용어입니다.\n"Blow things out of proportion"은 작은 문제를 눈덩이처럼 너무 크게 부풀려서 화를 낼 때 "오버하지 말라"는 의미로 씁니다.',
    },
    {
        "day": 64, "phase": 5,
        "title_en": "Asking for Advice & Giving Advice",
        "title_kr": "조언 구하기 & 조언해주기",
        "desc": "오지랖 부리지 않고 진심으로 돕는 조언 화법",
        "sections": [
            {"title": "📌 조언 구하기", "pairs": [
                ("Can I get your advice on something?", "뭐 하나 조언 좀 구할 수 있을까?"),
                ("I'm really torn between these two options. What would you do?", "이 두 가지 옵션 사이에서 너무 갈등돼(찢어질 것 같아). 너라면 어떻게 할래?"),
                ("What do you think is the best way to handle this?", "이 상황을 다루는 가장 좋은 방법이 뭐라고 생각해?"),
                ("I'm in a bit of a dilemma. I need a second opinion.", "약간 딜레마에 빠졌어. 다른 사람의 의견이 필요해."),
                ("Have you ever been in a situation like this before?", "너 예전에 이런 상황 겪어본 적 있어?"),
            ]},
            {"title": "📌 조심스럽게 조언 건네기 (Soft Advice)", "pairs": [
                ("If I were in your shoes, I would confront him directly.", "내가 네 입장(신발)이었다면, 그와 직접 대면했을 거야."),
                ("Have you considered talking to HR about it?", "이 문제에 대해 인사팀(HR)과 얘기해보는 건 고려해 봤어?"),
                ("It might be a good idea to step away from the project for a few days.", "며칠 동안 프로젝트에서 물러나 쉬는 게 좋은 아이디어일지도 몰라."),
                ("Maybe you should sleep on it before making a final decision.", "최종 결정을 내리기 전에 하룻밤 자면서(Sleep on it) 신중하게 생각해 보는 게 어때."),
                ("I don't want to sound preachy, but...", "설교하는(오지랖 부리는) 것처럼 들리고 싶진 않은데..."),
            ]},
            {"title": "📌 현실적이고 뼈 때리는 조언 (Tough Love)", "pairs": [
                ("You need to look at the big picture.", "넌 큰 그림을 봐야 해 (너무 지엽적인 것에 매몰되지 마)."),
                ("Sometimes you just have to cut your losses and move on.", "때로는 손절(Cut your losses)하고 앞으로 나아가야 할 때도 있는 거야."),
                ("To be brutally honest, I think you're making a mistake.", "뼈 때리게(잔인할 정도로) 솔직히 말해서, 너 지금 실수하는 것 같아."),
                ("You're putting too much pressure on yourself.", "너 스스로에게 너무 많은 압박을 가하고 있어."),
            ]},
            {"title": "📌 조언에 답하기", "pairs": [
                ("That's actually a really good point. I hadn't thought of that.", "그거 진짜 좋은 포인트다. 거긴 미처 생각 못 했어."),
                ("Thanks, I really needed to hear that.", "고마워, 나한테 정말 필요했던 말이야."),
                ("I'll definitely take that into consideration.", "그 의견 무조건 심사숙고해(고려해) 볼게."),
            ]},
        ],
        "tip": '"If I were in your shoes" (내가 네 신발을 신었다면=네 입장이었다면)는 원어민이 조언을 시작할 때 입에 달고 사는 가정법 패턴입니다.\n"Sleep on it"은 중대한 결정을 내리기 전 충동적으로 하지 말고 하루 자면서 시간을 두고 고민해보라는 의미의 지혜로운 조언입니다.',
    },
    {
        "day": 65, "phase": 5,
        "title_en": "Encouragement & Cheering Up",
        "title_kr": "격려와 응원",
        "desc": "좌절한 동료나 친구에게 힘을 불어넣어 주기",
        "sections": [
            {"title": "📌 용기 불어넣기", "pairs": [
                ("You've got this! Don't doubt yourself.", "넌 할 수 있어! 너 자신을 의심하지 마."),
                ("I believe in you 100 percent.", "난 널 100% 믿어."),
                ("You're doing great. Just keep it up.", "너 아주 잘하고 있어. 지금처럼만 계속해."),
                ("Look how far you've come already.", "네가 벌써 얼마나 멀리 왔는지(이루었는지) 한번 봐."),
                ("You are so much stronger than you think.", "넌 네가 생각하는 것보다 훨씬 강한 사람이야."),
            ]},
            {"title": "📌 실패 후 툭툭 털어주기", "pairs": [
                ("Hang in there. Things will get better soon.", "조금만 버텨(견뎌). 곧 다 좋아질 거야."),
                ("Don't let one setback ruin your whole journey.", "한 번의 실패(Setback)가 네 전체 여정을 망치게 두지 마."),
                ("Keep your chin up. Tomorrow is a new day.", "고개 들어(기운 내). 내일은 또 새로운 날이잖아."),
                ("Everyone makes mistakes. It's a learning curve.", "누구나 실수를 해. 그건 배움의 과정(학습 곡선)일 뿐이야."),
                ("It's tough right now, but you'll bounce back.", "지금은 힘들겠지만, 넌 금방 훌훌 털고 일어날(회복할) 거야."),
            ]},
            {"title": "📌 힘을 보태겠다는 약속", "pairs": [
                ("I'm rooting for you all the way.", "내가 처음부터 끝까지 널 열렬히 응원할게(Root for)."),
                ("We're in this together.", "우린 이 상황에 함께 있는 거야 (혼자가 아니야)."),
                ("If you fall, I'll be right here to catch you.", "네가 넘어지면, 내가 널 잡아주기 위해 바로 여기 있을게."),
            ]},
        ],
        "tip": '"Hang in there" (매달려 있어라)는 절벽에 매달려 버티는 고양이 사진에서 유래한 밈으로, 힘든 상황에서 "포기하지 말고 조금만 더 버텨"라고 응원할 때 씁니다.\n"Keep your chin up"은 슬퍼서 푹 숙인 턱(chin)을 들라는 뜻으로 "기운 내, 당당해져"라는 따뜻한 표현입니다.\n"Root for"는 스포츠 팀을 응원할 때 쓰듯 누군가의 성공을 간절히 바라고 응원한다는 뜻입니다.',
    },
    {
        "day": 66, "phase": 5,
        "title_en": "Apologies that Rebuild Trust",
        "title_kr": "신뢰를 회복하는 깊은 사과",
        "desc": "가벼운 'Sorry'가 아닌, 진심으로 용서를 구하는 법",
        "sections": [
            {"title": "📌 내 책임 완벽히 인정하기 (No Excuses)", "pairs": [
                ("I want to sincerely apologize for my behavior yesterday.", "어제 제 행동에 대해 진심으로 사과드리고 싶습니다."),
                ("There are no excuses for what I did. I was completely wrong.", "제가 한 일에 변명의 여지가 없습니다. 제가 완전히 틀렸습니다."),
                ("I let you down, and I feel terrible about it.", "제가 당신을 실망시켰고, 그 점에 대해 너무 끔찍한 기분(죄책감)을 느낍니다."),
                ("I deeply regret saying those hurtful things.", "그렇게 상처 주는 말을 한 것을 깊이 후회합니다."),
                ("I should have known better than to trust that source.", "그 출처를 믿지 말았어야 했는데, 제가 생각이 짧았습니다 (더 잘 알았어야 했는데)."),
            ]},
            {"title": "📌 행동 변화 및 보상 약속", "pairs": [
                ("How can I make this right?", "제가 이 상황을 어떻게 바로잡을 수 있을까요?"),
                ("I promise you, I will never let this happen again.", "약속드립니다, 다시는 이런 일이 발생하지 않도록 하겠습니다."),
                ("I'm going to take proactive steps to change my habits.", "제 습관을 고치기 위해 선제적인 조치를 취하겠습니다."),
                ("I understand if you're angry, and I'll give you time.", "당신이 화난 것을 이해하며, 시간을 드리겠습니다."),
            ]},
            {"title": "📌 용서 구하기", "pairs": [
                ("I hope you can find it in your heart to forgive me.", "당신의 너그러운 마음으로 저를 용서해 주시길 바랍니다."),
                ("I want to rebuild the trust I broke.", "제가 깨뜨린 신뢰를 다시 쌓아가고 싶습니다."),
                ("Can you give me one more chance to prove myself?", "저 스스로를 증명할 기회를 한 번만 더 주시겠습니까?"),
            ]},
        ],
        "tip": '"I should have known better" (내가 더 현명했어야 했다/생각이 짧았다)는 자신의 미숙함이나 어리석은 판단을 뼈저리게 후회할 때 쓰는 매우 성숙한 사과의 표현입니다.\n"Make things right"은 단순히 미안하다고 말하는 것을 넘어 적극적으로 잘못을 수습하고 원상 복구하겠다는 강력한 의지를 담은 비즈니스/인간관계 핵심 표현입니다.',
    },
    {
        "day": 67, "phase": 5,
        "title_en": "Gossiping & Venting",
        "title_kr": "가벼운 뒷담화 & 하소연",
        "desc": "친한 동료들과 비밀 얘기나 험담을 나눌 때",
        "sections": [
            {"title": "📌 비밀 보장 약속하기 (Keep it a secret)", "pairs": [
                ("Keep this between you and me, okay?", "이건 너랑 나 사이만의 비밀이야, 알겠지?"),
                ("I shouldn't be telling you this, but...", "너한테 말하면 안 되긴 하는데..."),
                ("Word on the street is that there's a mass layoff coming.", "소문에 의하면(Word on the street) 대규모 해고가 있을 거라더라."),
                ("My lips are sealed. You can trust me.", "내 입은 무거워(봉인됐어). 날 믿어도 돼."),
                ("Don't breathe a word of this to anyone.", "이 얘기 다른 사람한텐 입도 뻥긋하지 마."),
            ]},
            {"title": "📌 불만 토로 및 험담 (가볍게)", "pairs": [
                ("Is it just me, or is the new boss incredibly demanding?", "나만 그런 거야, 아니면 새로 온 상사가 미친 듯이 까다로운 거야?"),
                ("I can't stand the way he micromanages every little detail.", "그가 사사건건 아주 작은 디테일까지 통제하려 드는 걸 도저히 못 견디겠어."),
                ("She completely threw me under the bus in that meeting.", "그녀가 그 회의에서 날 완전히 배신하고(버스 밑으로 던지고) 자기만 빠져나갔어."),
                ("He talks the talk, but he doesn't walk the walk.", "그는 말만 번지르르하게 하고 실제 행동은 안 해."),
                ("It drives me crazy when people CC the whole world on an email.", "사람들이 이메일 참조(CC)에 세상 모든 사람을 다 걸 때 미쳐버릴 것 같아."),
            ]},
            {"title": "📌 루머 확인 및 리액션", "pairs": [
                ("Spill the tea! What happened at the holiday party?", "썰 좀 풀어봐(차 좀 엎질러봐)! 연말 파티에서 무슨 일 있었어?"),
                ("Did you hear the drama about the marketing team?", "마케팅 팀 쪽에 그 난리 난 사건(드라마) 들었어?"),
                ("Are you serious? That's insane.", "너 진심이야? 그거 완전 미쳤네."),
                ("I knew there was something fishy going on.", "뭔가 냄새나는(수상한) 일이 돌아가고 있는 줄 알았어."),
            ]},
        ],
        "tip": '"Throw someone under the bus"는 조직 내에서 자기가 살기 위해 동료를 희생양으로 삼거나 배신할 때 쓰는 엄청나게 자주 쓰이는 오피스 슬랭입니다.\n"Spill the tea" (차를 엎지르다)는 최근 젊은 층과 직장인 사이에서 "가십이나 비밀을 털어놓아 보라"는 뜻으로 가장 유행하는 표현입니다.\n"Fishy"는 생선 냄새가 난다, 즉 무언가 의심스럽고 찜찜한 상황을 묘사할 때 씁니다.',
    },
    {
        "day": 68, "phase": 5,
        "title_en": "Saying Goodbye & Farewell",
        "title_kr": "퇴사자 및 친구와의 작별 인사",
        "desc": "정든 동료가 떠날 때 아쉬움을 전하는 굿바이",
        "sections": [
            {"title": "📌 동료의 퇴사/이직 소식에", "pairs": [
                ("I heard you're leaving the company. Is it true?", "회사 떠나신다고 들었어요. 진짜인가요?"),
                ("I'm so bummed you're leaving, but I'm really happy for you.", "떠나신다니 너무 아쉽지만(bummed), 당신을 위해선 정말 기뻐요."),
                ("You are going to be sorely missed around here.", "여기서 당신 빈자리가 엄청나게(뼈저리게) 느껴질 거예요."),
                ("The office won't be the same without you.", "당신 없이는 사무실이 예전 같지 않을 거예요."),
                ("Where are you headed next, if you don't mind me asking?", "실례가 안 된다면, 다음은 어디로 가시나요 (이직하시나요)?"),
            ]},
            {"title": "📌 작별 파티 및 카드 멘트 (Farewell Wishes)", "pairs": [
                ("Wishing you the absolute best in your next adventure.", "당신의 다음 모험에 절대적인 행운이 깃들길 빕니다."),
                ("Thank you for being such an amazing mentor to me.", "제게 그토록 멋진 멘토가 되어주셔서 감사합니다."),
                ("Your new team is incredibly lucky to have you.", "당신의 새 팀은 당신을 얻다니 엄청난 행운이네요."),
                ("I'll always cherish the late-night coding sessions we had.", "우리가 함께했던 심야 코딩 세션들을 항상 소중히 간직할게요."),
                ("Don't be a stranger! Keep in touch.", "남처럼 멀어지지 마요! 계속 연락하고 지내요."),
            ]},
            {"title": "📌 떠나는 사람의 인사", "pairs": [
                ("It's been an absolute privilege working with all of you.", "여러분 모두와 함께 일할 수 있어서 정말 특권이자 영광이었습니다."),
                ("I've learned so much from everyone in this room.", "여기 계신 모든 분께 정말 많은 것을 배웠습니다."),
                ("This was one of the hardest decisions I've had to make.", "이건 제가 내려야 했던 결정 중 가장 힘든 것 중 하나였습니다."),
                ("Let's connect on LinkedIn. My door is always open.", "링크드인으로 계속 연결해요. 제 문은 언제든 열려 있습니다."),
            ]},
        ],
        "tip": '"Don\'t be a stranger"는 직역하면 낯선 사람이 되지 말라는 뜻으로, 회사를 떠나더라도 연락 뚝 끊지 말고 친하게 지내자는 서양식 최고의 다정한 작별 인사입니다.\n"Sorely missed" (몹시 그리울 것이다)는 송별회 롤링 페이퍼나 이메일에 가장 많이 등장하는 품격 있는 아쉬움의 표현입니다.',
    },
    {
        "day": 69, "phase": 5,
        "title_en": "Talking About Future & Dreams",
        "title_kr": "미래 계획과 꿈 나누기",
        "desc": "가벼운 스몰토크를 넘어 인생의 비전 대화하기",
        "sections": [
            {"title": "📌 미래의 계획 묻고 답하기", "pairs": [
                ("Where do you see yourself in five years?", "5년 뒤에 본인이 어떤 모습일 것 같나요? (면접 단골 질문이기도 함)"),
                ("What's your ultimate career goal?", "당신의 궁극적인 커리어 목표는 무엇인가요?"),
                ("I'm planning to start my own tech company eventually.", "결국에는 저만의 테크 회사를 창업할 계획입니다."),
                ("I really want to transition into a product manager role.", "저는 프로덕트 매니저 역할로 직무 전환을 너무 하고 싶어요."),
                ("Honestly, my dream is to achieve financial independence and retire early (FIRE).", "솔직히 제 꿈은 경제적 독립을 이루고 조기 은퇴(파이어족)하는 겁니다."),
            ]},
            {"title": "📌 버킷 리스트와 열정", "pairs": [
                ("What's number one on your bucket list right now?", "지금 당신의 버킷 리스트 1순위는 뭐예요?"),
                ("I've always dreamed of backpacking through South America.", "저는 남미를 배낭여행으로 도는 걸 항상 꿈꿔왔어요."),
                ("If money were no object, what would you do with your life?", "돈이 아무런 문제가 되지 않는다면, 인생에서 뭘 하고 싶으세요?"),
                ("I'm super passionate about building AI tools for education.", "저는 교육용 AI 도구를 만드는 데 엄청난 열정을 가지고 있습니다."),
            ]},
            {"title": "📌 상대의 꿈 응원하기", "pairs": [
                ("That sounds incredibly inspiring.", "정말 큰 영감을 주는(멋진) 이야기네요."),
                ("With your skills, I have no doubt you'll achieve it.", "당신의 실력이라면, 해낼 거라 의심치 않아요."),
                ("I really admire your ambition.", "당신의 그 야망이 정말 멋지네요(존경스러워요)."),
                ("If you ever need a co-founder, let me know!", "나중에 공동 창업자가 필요하면 꼭 알려주세요!"),
            ]},
        ],
        "tip": '"If money were no object" (돈이 전혀 문제가 되지 않는다면)는 상대방의 진짜 순수한 열정과 꿈을 이끌어낼 때 쓰는 아주 철학적이고 멋진 대화 시작구입니다.\n동료의 비전을 들었을 때 "Inspiring" (영감을 주는, 자극이 되는)이라고 리액션해주면 상대의 기분을 최고로 만들어 줄 수 있습니다.',
    },
    {
        "day": 70, "phase": 5,
        "title_en": "Sharing Success & Milestones",
        "title_kr": "성공 축하 & 인생의 마일스톤",
        "desc": "결혼, 승진, 출산 등 동료의 큰 경사 축하해주기",
        "sections": [
            {"title": "📌 승진 및 커리어 도약 축하", "pairs": [
                ("Congratulations on your well-deserved promotion!", "당연히 받을 만한 승진을 하신 걸 축하드려요!"),
                ("Hard work really does pay off. So happy for you.", "노력은 정말 결실을 맺네요. 당신 일처럼 기뻐요."),
                ("They couldn't have picked a better person for the role.", "그 역할에 당신보다 더 나은 사람을 고를 순 없었을 거예요."),
                ("Drinks are on you tonight!", "오늘 밤 술은 네가 쏘는 거다! (농담)"),
                ("I knew you had it in you.", "네가 해낼 줄(그런 능력이 있는 줄) 알았어."),
            ]},
            {"title": "📌 결혼 및 약혼 축하", "pairs": [
                ("I saw the ring! Congratulations on your engagement!", "반지 봤어요! 약혼 정말 축하드려요!"),
                ("I'm so incredibly happy for both of you.", "두 분 모두를 위해 너무너무 기쁘네요."),
                ("Wishing you a lifetime of love and happiness.", "평생토록 사랑과 행복이 가득하길 빕니다. (축하 카드 단골 멘트)"),
                ("You guys are made for each other.", "너희 둘은 진짜 천생연분이야."),
            ]},
            {"title": "📌 출산 및 가족 경사", "pairs": [
                ("Welcome to the world of parenthood!", "부모의 세계에 입성하신 걸 환영합니다!"),
                ("Your baby is absolutely adorable.", "아기가 진짜 너무 천사 같고 귀엽네요(Adorable)."),
                ("Make sure you get some sleep whenever you can.", "잘 수 있을 때 무조건 눈 좀 붙이고 자둬요. (육아 선배의 조언)"),
                ("Sending lots of love to your growing family.", "성장하는 귀하의 가족에게 큰 사랑을 보냅니다."),
            ]},
        ],
        "tip": '"Well-deserved"는 "그럴 만한 자격이 충분한"이라는 뜻으로, 승진이나 보너스를 받았을 때 "당연히 받을 만한 성과다, 그만큼 열심히 했다"라고 상대를 최고로 띄워주는 형용사입니다.\n아기를 칭찬할 때 cute보다 "Adorable"(사랑스러워 미치겠는)을 쓰면 훨씬 더 감정이 풍부해 보입니다.',
    },
]

if __name__ == "__main__":
    output_dir = os.path.dirname(os.path.abspath(__file__))
    print("Phase 5: 소셜 & 관계 구축 (Day 57-70) - 대폭 확장판 생성 중...")
    write_days(DAYS, output_dir)
    print("Done!")
