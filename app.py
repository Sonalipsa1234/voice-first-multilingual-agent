from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

# ================= MEMORY =================
def reset_memory():
    return {
        "language": None,
        "lang_code": None,
        "name": None,
        "age": None,
        "income": None,
        "category": None,
        "state": "ASK_LANGUAGE"
    }

memory = reset_memory()

# ================= LANGUAGE PROMPTS =================
LANG_PROMPTS = {
    "hindi": {
        "code": "hi",
        "ask_name": "कृपया अपना नाम बताइए।",
        "ask_age": "कृपया अपनी उम्र बताइए।",
        "ask_income": "कृपया अपनी वार्षिक आय बताइए।",
        "ask_category": "आपकी श्रेणी क्या है? सामान्य, एससी या एसटी?",
        "invalid_name": "कृपया सही नाम दर्ज करें।",
        "eligible": "आप इन योजनाओं के लिए पात्र हैं:",
        "not_eligible": "आप फिलहाल किसी भी योजना के लिए पात्र नहीं हैं।"
    },
    "marathi": {
        "code": "mr",
        "ask_name": "कृपया तुमचे नाव सांगा.",
        "ask_age": "कृपया तुमचे वय सांगा.",
        "ask_income": "कृपया तुमचे वार्षिक उत्पन्न सांगा.",
        "ask_category": "तुमची श्रेणी काय आहे? सामान्य, एससी किंवा एसटी?",
        "invalid_name": "कृपया योग्य नाव टाका.",
        "eligible": "तुम्ही या योजनांसाठी पात्र आहात:",
        "not_eligible": "तुम्ही सध्या कोणत्याही योजनेसाठी पात्र नाही."
    },
    "telugu": {
        "code": "te",
        "ask_name": "దయచేసి మీ పేరు చెప్పండి.",
        "ask_age": "దయచేసి మీ వయసు చెప్పండి.",
        "ask_income": "దయచేసి మీ వార్షిక ఆదాయం చెప్పండి.",
        "ask_category": "మీ వర్గం ఏమిటి? జనరల్, ఎస్సీ లేదా ఎస్టీ?",
        "invalid_name": "దయచేసి సరైన పేరు చెప్పండి.",
        "eligible": "మీరు ఈ పథకాల‌కు అర్హులు:",
        "not_eligible": "మీరు ప్రస్తుతం ఏ పథకానికీ అర్హులు కారు."
    },
    "tamil": {
        "code": "ta",
        "ask_name": "தயவுசெய்து உங்கள் பெயரை சொல்லுங்கள்.",
        "ask_age": "தயவுசெய்து உங்கள் வயதை சொல்லுங்கள்.",
        "ask_income": "தயவுசெய்து உங்கள் ஆண்டு வருமானத்தை சொல்லுங்கள்.",
        "ask_category": "உங்கள் பிரிவு என்ன? பொது, எஸ்சி அல்லது எஸ்டி?",
        "invalid_name": "தயவுசெய்து சரியான பெயரை உள்ளிடுங்கள்.",
        "eligible": "நீங்கள் இந்த திட்டங்களுக்கு தகுதியுடையவர்:",
        "not_eligible": "நீங்கள் தற்போது எந்த திட்டத்திற்கும் தகுதியற்றவர்."
    },
    "bengali": {
        "code": "bn",
        "ask_name": "দয়া করে আপনার নাম বলুন।",
        "ask_age": "দয়া করে আপনার বয়স বলুন।",
        "ask_income": "দয়া করে আপনার বার্ষিক আয় বলুন।",
        "ask_category": "আপনার শ্রেণী কী? সাধারণ, এসসি বা এসটি?",
        "invalid_name": "দয়া করে সঠিক নাম লিখুন।",
        "eligible": "আপনি এই প্রকল্পগুলির জন্য যোগ্য:",
        "not_eligible": "আপনি বর্তমানে কোনও প্রকল্পের জন্য যোগ্য নন।"
    },
    "odia": {
        "code": "or",
        "ask_name": "ଦୟାକରି ଆପଣଙ୍କ ନାମ କହନ୍ତୁ।",
        "ask_age": "ଦୟାକରି ଆପଣଙ୍କ ବୟସ କହନ୍ତୁ।",
        "ask_income": "ଦୟାକରି ଆପଣଙ୍କ ବାର୍ଷିକ ଆୟ କହନ୍ତୁ।",
        "ask_category": "ଆପଣଙ୍କ ଶ୍ରେଣୀ କଣ? ସାଧାରଣ, ଏସସି କିମ୍ବା ଏସଟି?",
        "invalid_name": "ଦୟାକରି ଠିକ୍ ନାମ ଦିଅନ୍ତୁ।",
        "eligible": "ଆପଣ ଏହି ଯୋଜନାଗୁଡ଼ିକ ପାଇଁ ଯୋଗ୍ୟ:",
        "not_eligible": "ଆପଣ ବର୍ତ୍ତମାନ କୌଣସି ଯୋଜନା ପାଇଁ ଯୋଗ୍ୟ ନୁହଁନ୍ତି।"
    },
    "english": {
        "code": "en",
        "ask_name": "Please enter your name.",
        "ask_age": "Please enter your age.",
        "ask_income": "Please enter your annual income.",
        "ask_category": "What is your category? General, SC or ST?",
        "invalid_name": "Please enter a valid name.",
        "eligible": "You are eligible for the following schemes:",
        "not_eligible": "You are not eligible for any scheme at the moment."
    }
}

# ================= TOOL =================
def eligibility_engine(age, income, category):
    schemes = []
    if age >= 60:
        schemes.append("Old Age Pension")
    if income < 200000:
        schemes.append("Housing Scheme")
    if category in ["sc", "st"]:
        schemes.append("Scholarship Scheme")
    return schemes

# ================= ROUTES =================
@app.route("/")
def home():
    global memory
    memory = reset_memory()
    return render_template_string(
        open("index.html", encoding="utf-8").read()
    )

@app.route("/chat", methods=["POST"])
def chat():
    global memory
    text = request.json["text"].strip().lower()

    # ASK LANGUAGE
    if memory["state"] == "ASK_LANGUAGE":
        if text not in LANG_PROMPTS:
            return jsonify({
                "native": "Please type: Hindi, Marathi, Telugu, Tamil, Bengali, Odia or English",
                "lang": "en"
            })
        memory["language"] = text
        memory["lang_code"] = LANG_PROMPTS[text]["code"]
        memory["state"] = "ASK_NAME"
        return jsonify({
            "native": LANG_PROMPTS[text]["ask_name"],
            "lang": memory["lang_code"]
        })

    prompts = LANG_PROMPTS[memory["language"]]

    # ASK NAME (VALIDATION)
    if memory["state"] == "ASK_NAME":
        raw_name = request.json["text"].strip()
        if raw_name.isdigit():
            return jsonify({
                "native": prompts["invalid_name"],
                "lang": memory["lang_code"]
            })
        memory["name"] = raw_name.title()
        memory["state"] = "ASK_AGE"
        return jsonify({"native": prompts["ask_age"], "lang": memory["lang_code"]})

    # ASK AGE
    if memory["state"] == "ASK_AGE":
        memory["age"] = int(text)
        memory["state"] = "ASK_INCOME"
        return jsonify({"native": prompts["ask_income"], "lang": memory["lang_code"]})

    # ASK INCOME
    if memory["state"] == "ASK_INCOME":
        memory["income"] = int(text)
        memory["state"] = "ASK_CATEGORY"
        return jsonify({"native": prompts["ask_category"], "lang": memory["lang_code"]})

    # ASK CATEGORY + RESULT
    if memory["state"] == "ASK_CATEGORY":
        memory["category"] = text
        schemes = eligibility_engine(
            memory["age"], memory["income"], memory["category"]
        )

        if schemes:
            response = f"{prompts['eligible']} {', '.join(schemes)}"
        else:
            response = prompts["not_eligible"]

        return jsonify({"native": response, "lang": memory["lang_code"]})

if __name__ == "__main__":
    app.run(debug=True)
