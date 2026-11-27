from django.shortcuts import render, redirect


LANGUAGE_TEXT = {
    "hi": {
        "top_message": "काम ढूँढना और कामगार ढूँढना अब आसान",
        "nav_find": "काम ढूँढें",
        "nav_how": "कैसे काम करता है",
        "nav_employers": "काम देने वालों के लिए",
        "explore": "काम देखें",
        "eyebrow": "आपका अपना काम खोजने का प्लेटफॉर्म",
        "hero_line1": "रोज़ का काम।",
        "hero_line2": "आपके आस-पास।",
        "hero_description": "अपने पास काम खोजें या काम के लिए अच्छे कामगार ढूँढें।",
        "find_button": "🔍 काम खोजें",
        "hire_button": "👷 कामगार रखें",
        "trust_local": "📍 पास के काम",
        "trust_wage": "💰 तय मज़दूरी",
        "trust_easy": "😊 आसान इस्तेमाल",
        "preview_label": "काम के उदाहरण",
        "preview_title": "आपके पास के काम",
        "demo": "डेमो",
        "location": "नागपुर, महाराष्ट्र",
        "nearby": "आस-पास",
        "section_eyebrow": "काम के अवसर",
        "section_title": "आज के काम के उदाहरण",
        "section_description": "ये केवल डेमो लिस्टिंग हैं, असली नौकरी के विज्ञापन नहीं।",
        "urgent": "तुरंत ज़रूरत",
        "open": "काम उपलब्ध",
        "per_day": "दिन",
        "job1_title": "निर्माण सहायक",
        "job1_category": "निर्माण",
        "job1_workers": "4 कामगार चाहिए",
        "job1_shift": "कल · सुबह 8 बजे",
        "job2_title": "फैक्टरी में सामान उठाना",
        "job2_category": "फैक्टरी",
        "job2_workers": "6 कामगार चाहिए",
        "job2_shift": "कल · सुबह 9 बजे",
        "job3_title": "पेंटर सहायक",
        "job3_category": "कारीगरी",
        "job3_workers": "2 कामगार चाहिए",
        "job3_shift": "शुक्रवार · सुबह 8:30 बजे",
        "how_eyebrow": "बहुत आसान",
        "how_title": "काम पाना अब आसान",
        "step1_title": "👤 अपनी जानकारी दें",
        "step1_text": "अपना नाम, जगह और काम का हुनर बताएँ।",
        "step2_title": "🔍 काम देखें",
        "step2_text": "अपने आस-पास उपलब्ध काम चुनें।",
        "step3_title": "🤝 काम शुरू करें",
        "step3_text": "काम देने वाले से बात करके काम पक्का करें।",
        "employer_eyebrow": "ठेकेदार और कंपनियों के लिए",
        "employer_title": "क्या आपको कामगार चाहिए?",
        "employer_text": "अपने काम के लिए आस-पास के कामगार ढूँढें।",
        "employer_button": "कामगार ढूँढें",
        "footer_text": "कामगारों को काम से जोड़ने का आसान तरीका।",
        "footer_status": "KaamSetu · शुरुआती संस्करण",
    },

    "mr": {
        "top_message": "काम शोधणे आणि कामगार मिळवणे आता सोपे",
        "nav_find": "काम शोधा",
        "nav_how": "कसे काम करते",
        "nav_employers": "काम देणाऱ्यांसाठी",
        "explore": "काम पहा",
        "eyebrow": "तुमच्या कामाचा शोध घेण्याचे व्यासपीठ",
        "hero_line1": "रोजचे काम.",
        "hero_line2": "तुमच्या जवळ.",
        "hero_description": "तुमच्या जवळ काम शोधा किंवा कामासाठी चांगले कामगार मिळवा.",
        "find_button": "🔍 काम शोधा",
        "hire_button": "👷 कामगार ठेवा",
        "trust_local": "📍 जवळचे काम",
        "trust_wage": "💰 ठरलेली मजुरी",
        "trust_easy": "😊 वापरण्यास सोपे",
        "preview_label": "कामाची उदाहरणे",
        "preview_title": "तुमच्या जवळची कामे",
        "demo": "डेमो",
        "location": "नागपूर, महाराष्ट्र",
        "nearby": "जवळपास",
        "section_eyebrow": "कामाच्या संधी",
        "section_title": "आजच्या कामांची उदाहरणे",
        "section_description": "या फक्त डेमो याद्या आहेत, खऱ्या नोकरीच्या जाहिराती नाहीत.",
        "urgent": "तातडीने गरज",
        "open": "काम उपलब्ध",
        "per_day": "दिवस",
        "job1_title": "बांधकाम मदतनीस",
        "job1_category": "बांधकाम",
        "job1_workers": "4 कामगार पाहिजेत",
        "job1_shift": "उद्या · सकाळी 8 वाजता",
        "job2_title": "कारखान्यात माल उचलणे",
        "job2_category": "कारखाना",
        "job2_workers": "6 कामगार पाहिजेत",
        "job2_shift": "उद्या · सकाळी 9 वाजता",
        "job3_title": "रंगकाम मदतनीस",
        "job3_category": "कुशल काम",
        "job3_workers": "2 कामगार पाहिजेत",
        "job3_shift": "शुक्रवार · सकाळी 8:30",
        "how_eyebrow": "अगदी सोपे",
        "how_title": "काम मिळवणे आता सोपे",
        "step1_title": "👤 तुमची माहिती द्या",
        "step1_text": "तुमचे नाव, ठिकाण आणि कामाचे कौशल्य सांगा.",
        "step2_title": "🔍 काम पहा",
        "step2_text": "तुमच्या जवळचे उपलब्ध काम निवडा.",
        "step3_title": "🤝 काम सुरू करा",
        "step3_text": "काम देणाऱ्याशी बोलून काम निश्चित करा.",
        "employer_eyebrow": "कंत्राटदार आणि कंपन्यांसाठी",
        "employer_title": "तुम्हाला कामगार पाहिजेत का?",
        "employer_text": "तुमच्या कामासाठी जवळचे कामगार शोधा.",
        "employer_button": "कामगार शोधा",
        "footer_text": "कामगारांना कामाशी जोडण्याचा सोपा मार्ग.",
        "footer_status": "KaamSetu · सुरुवातीची आवृत्ती",
    },

    "en": {
        "top_message": "Finding work and hiring local workers made easier",
        "nav_find": "Find Work",
        "nav_how": "How It Works",
        "nav_employers": "For Employers",
        "explore": "Explore Jobs",
        "eyebrow": "YOUR LOCAL WORKFORCE MARKETPLACE",
        "hero_line1": "Daily work.",
        "hero_line2": "Right near you.",
        "hero_description": "Find nearby work or discover local workers for your business.",
        "find_button": "🔍 Find Jobs",
        "hire_button": "👷 Hire Workers",
        "trust_local": "📍 Local jobs",
        "trust_wage": "💰 Clear wages",
        "trust_easy": "😊 Easy to use",
        "preview_label": "SAMPLE JOB BOARD",
        "preview_title": "Jobs near you",
        "demo": "DEMO",
        "location": "Nagpur, Maharashtra",
        "nearby": "Nearby",
        "section_eyebrow": "EXPLORE OPPORTUNITIES",
        "section_title": "Featured local jobs",
        "section_description": "These are demonstration listings, not actual vacancies.",
        "urgent": "Urgent hiring",
        "open": "Open position",
        "per_day": "day",
        "job1_title": "Construction Helper",
        "job1_category": "Construction",
        "job1_workers": "4 workers needed",
        "job1_shift": "Tomorrow · 8:00 AM",
        "job2_title": "Factory Loader",
        "job2_category": "Factory",
        "job2_workers": "6 workers needed",
        "job2_shift": "Tomorrow · 9:00 AM",
        "job3_title": "Painter Assistant",
        "job3_category": "Skilled work",
        "job3_workers": "2 workers needed",
        "job3_shift": "Friday · 8:30 AM",
        "how_eyebrow": "SIMPLE BY DESIGN",
        "how_title": "Finding work made easier",
        "step1_title": "👤 Create a profile",
        "step1_text": "Add your name, location and skills.",
        "step2_title": "🔍 Discover work",
        "step2_text": "Find available jobs near your area.",
        "step3_title": "🤝 Start working",
        "step3_text": "Connect with the employer and confirm the job.",
        "employer_eyebrow": "FOR CONTRACTORS AND BUSINESSES",
        "employer_title": "Need workers for your project?",
        "employer_text": "Discover local workers for your business needs.",
        "employer_button": "Find Workers",
        "footer_text": "A simpler way to connect workers with opportunities.",
        "footer_status": "KaamSetu · Early version",
    },
}


def entry(request):
    if request.session.get("language") in LANGUAGE_TEXT:
        return redirect("choose_role")

    return redirect("language_select")


def language_select(request):
    return render(request, "language.html")


def set_language(request):
    if request.method != "POST":
        return redirect("language_select")

    language = request.POST.get("language")

    if language not in LANGUAGE_TEXT:
        return redirect("language_select")

    request.session["language"] = language
    request.session.set_expiry(60 * 60 * 24 * 365)

    return redirect("choose_role")


def home(request):
    language = request.session.get("language")

    if language not in LANGUAGE_TEXT:
        return redirect("language_select")

    ui = LANGUAGE_TEXT[language]

    jobs = [
        {
            "title": ui["job1_title"],
            "category": ui["job1_category"],
            "location": "Manewada, Nagpur",
            "distance": "2.4 km",
            "wage": "₹650",
            "period": ui["per_day"],
            "workers": ui["job1_workers"],
            "badge": ui["urgent"],
            "badge_class": "urgent",
            "shift": ui["job1_shift"],
        },
        {
            "title": ui["job2_title"],
            "category": ui["job2_category"],
            "location": "Hingna MIDC, Nagpur",
            "distance": "4 km",
            "wage": "₹700",
            "period": ui["per_day"],
            "workers": ui["job2_workers"],
            "badge": ui["open"],
            "badge_class": "normal",
            "shift": ui["job2_shift"],
        },
        {
            "title": ui["job3_title"],
            "category": ui["job3_category"],
            "location": "Wardha Road, Nagpur",
            "distance": "5.5 km",
            "wage": "₹600",
            "period": ui["per_day"],
            "workers": ui["job3_workers"],
            "badge": ui["open"],
            "badge_class": "normal",
            "shift": ui["job3_shift"],
        },
    ]

    language_names = {
        "hi": "हिन्दी",
        "mr": "मराठी",
        "en": "English",
    }

    return render(
        request,
        "home.html",
        {
            "ui": ui,
            "jobs": jobs,
            "language_name": language_names[language],
        },
    )
