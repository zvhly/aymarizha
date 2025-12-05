from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # для хакатона оставляем *
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str
    current_university: str | None = None


class ChatResponse(BaseModel):
    reply: str


UNIVERSITIES = {
    "KBTU": {
        "name": "КБТУ",
        "city": "Алматы",
        "focus": "IT, инженерия, нефтегазовая отрасль, машиностроение",
    },
    "UIB": {
        "name": "UIB",
        "city": "Алматы",
        "focus": "бизнес, менеджмент, информационные системы в бизнесе",
    },
    "MUIT": {
        "name": "МУИТ",
        "city": "Алматы",
        "focus": "IT, кибербезопасность, медиа, управление IT-бизнесом",
    },
    "AITU": {
        "name": "AITU",
        "city": "Астана",
        "focus": "современные цифровые технологии и IT-практика",
    },
}


def build_unis_overview() -> str:
    parts = []
    for key, info in UNIVERSITIES.items():
        parts.append(
            f"{info['name']} ({key}) — город {info['city']}, профиль: {info['focus']}."
        )
    return "\n".join(parts)


def answer_about_muit_subjects(text: str) -> str | None:
    t = text.lower()
    if "физ" in t and "мат" in t:
        directions = [
            "Коммуникации и коммуникационные технологии (B059)",
            "Мобильные технологии телекоммуникаций (B060203)",
            "Информационные технологии (B057)",
            "Информационная безопасность (B058)",
            "Математическое и компьютерное моделирование (B157)",
        ]
    elif "информ" in t and "мат" in t:
        directions = [
            "Информационные технологии (B057)",
            "Информационная безопасность (B058)",
            "Математическое и компьютерное моделирование (B157)",
        ]
    elif "географ" in t and "мат" in t:
        directions = [
            "Менеджмент и управление (B044)",
            "Финансы, экономика, банковское и страховое дело (B046)",
        ]
    elif "творчес" in t:
        directions = [
            "Бизнес-журналистика, SMM & PR (B03021)",
            "Телекоммуникационные системы и сети (B060201)",
        ]
    else:
        return None

    list_text = "\n- ".join(directions)
    return (
        "Для вашей комбинации предметов в МУИТ можно рассмотреть направления:\n"
        f"- {list_text}\n\n"
        "Дальше смотрите на интересы: программирование, коммуникации, финансы или медиа."
    )


def answer_recommend_university(text: str) -> str | None:
    t = text.lower()

    if "it" in t or "айти" in t or "программ" in t or "программи" in t:
        return (
            "Если хотите развиваться в IT, можно рассмотреть:\n"
            "- КБТУ — сильные инженерные и IT-программы;\n"
            "- МУИТ — акцент на IT и кибербезопасность;\n"
            "- AITU — современные digital-направления и стартап-подход;\n"
            "- UIB — IT в бизнесе и бизнес-аналитика.\n"
        )

    if "бизнес" in t or "менедж" in t or "эконом" in t or "финанс" in t:
        return (
            "По направлениям бизнеса и менеджмента:\n"
            "- UIB — сильный бизнес-профиль и информационные системы в бизнесе;\n"
            "- КБТУ — сочетание IT и менеджмента;\n"
            "- AITU — менеджмент в цифровой среде.\n"
        )

    if "информационн" in t and "систем" in t:
        return (
            "Программа «Информационные системы» есть у всех четырёх вузов.\n"
            "Во вкладке «Моя программа» можно сравнить их по 10 критериям."
        )

    if "казахстан" in t and "университет" in t:
        return "Кратко по вузам:\n" + build_unis_overview()

    return None


@app.post("/api/chat", response_model=ChatResponse)
def chat_endpoint(req: ChatRequest):
    text = req.message.strip()
    t = text.lower()

    # Приветствия + примеры вопросов
    if any(w in t for w in ["привет", "здравств", "салам", "hi", "hello"]):
        return ChatResponse(
            reply=(
                "Привет! Я ИИ-ассистент Q.inst. Помогаю с выбором университета и программы.\n\n"
                "Примеры вопросов:\n"
                "• Я сдаю физику и математику, что подойдёт в МУИТ?\n"
                "• Хочу на IT в Алматы, какие университеты выбрать?\n"
                "• Чем отличается программа Информационные системы в КБТУ и AITU?\n"
                "• Какие программы по бизнес-аналитике есть в UIB?"
            )
        )

    # МУИТ
    if "мут" in t or "muit" in t or (req.current_university or "").lower() == "muit":
        subj_answer = answer_about_muit_subjects(t)
        if subj_answer:
            return ChatResponse(reply=subj_answer)

        return ChatResponse(
            reply=(
                "МУИТ — IT-университет с направлениями по разработке, кибербезопасности, "
                "медиа и управлению IT-бизнесом. В разделе «Академическая программа» "
                "на сайте есть таблица с направлениями по комбинациям предметов.\n"
                "Напишите, какие предметы сдаёте — подберу варианты."
            )
        )

    # Общая рекомендация
    rec = answer_recommend_university(t)
    if rec:
        return ChatResponse(reply=rec)

    # Инф. системы
    if "информационн" in t and "систем" in t:
        return ChatResponse(
            reply=(
                "Для программы «Информационные системы» мы подготовили сравнение "
                "КБТУ, UIB, МУИТ и AITU по 10 критериям.\n"
                "Зайдите во вкладку «Моя программа», введите название программы "
                "и выберите университеты."
            )
        )

    # Общее «помоги»
    if "помоги" in t or "выбрать" in t or "не знаю" in t:
        return ChatResponse(
            reply=(
                "Давайте сузим выбор.\n"
                "Напишите:\n"
                "1) Какие предметы сдаёте (например, физика + математика);\n"
                "2) В каком городе хотите учиться (Алматы, Астана и т.д.);\n"
                "3) Что вам ближе: чистый IT, бизнес, digital/стартапы?"
            )
        )

    # Ответ по умолчанию
    return ChatResponse(
        reply=(
            "Я сейчас работаю по простым правилам, а не как большая нейросеть, "
            "но могу ориентировать по вузам и программам.\n"
            "Попробуйте задать более конкретный вопрос, например:\n"
            "• Хочу IT и бизнес, что посмотреть в UIB?\n"
            "• Какие преимущества у AITU для digital-направлений?"
        )
    )
