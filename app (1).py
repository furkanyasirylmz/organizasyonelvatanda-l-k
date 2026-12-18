import streamlit as st

# ------------------------------------------------------------
# Organizasyonel Vatandaslik Davranisi Olcegi
# Basim ve Sesen (2006) - 19 madde, 6'li Likert
# Bu uygulama yanitlari kalici olarak kaydetmez.
# ------------------------------------------------------------

st.set_page_config(
    page_title="Organizasyonel Vatandaşlık Davranışı Ölçeği",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# Modern kurumsal tema
st.markdown(
    """
    <style>
    :root {
        --navy: #172B4D;
        --navy2: #233F63;
        --sage: #7E9C8B;
        --sage-light: #EAF1EC;
        --cream: #F7F8F5;
        --ink: #253247;
        --muted: #68778B;
        --line: #E3E9E5;
    }

    html, body, [class*="css"] {
        font-family: Arial, Helvetica, sans-serif;
        color: var(--ink);
    }

    .stApp {
        background:
          radial-gradient(circle at 92% 3%, rgba(126,156,139,.13), transparent 25rem),
          linear-gradient(180deg, #F8FAF8 0%, #F4F7F5 100%);
    }

    .block-container {
        max-width: 1080px;
        padding-top: 2.2rem;
        padding-bottom: 4rem;
    }

    h1, h2, h3 {
        font-family: Arial, Helvetica, sans-serif !important;
        color: var(--navy) !important;
    }

    .hero {
        background: linear-gradient(120deg, #172B4D 0%, #294B67 72%, #456B68 100%);
        border-radius: 22px;
        padding: 2.2rem 2.4rem;
        color: white;
        margin-bottom: 1.4rem;
        box-shadow: 0 14px 35px rgba(23,43,77,.13);
        position: relative;
        overflow: hidden;
    }

    .hero:after {
        content: "◈";
        position: absolute;
        right: 2rem;
        top: -2.5rem;
        font-size: 11rem;
        color: rgba(255,255,255,.055);
    }

    .hero h1 {
        color: white !important;
        font-size: clamp(1.7rem, 3vw, 2.5rem);
        margin: 0 0 .35rem 0;
    }

    .hero p {
        color: rgba(255,255,255,.78);
        margin: 0;
        font-size: .98rem;
    }

    .eyebrow {
        color: #C8D9D0;
        text-transform: uppercase;
        letter-spacing: .16em;
        font-size: .72rem;
        font-weight: 700;
        margin-bottom: .7rem;
    }

    .panel {
        background: rgba(255,255,255,.88);
        border: 1px solid var(--line);
        border-radius: 17px;
        padding: 1.25rem 1.45rem;
        margin: .85rem 0;
        box-shadow: 0 5px 18px rgba(25,45,65,.035);
    }

    .notice {
        background: #EEF4F0;
        border-left: 4px solid #7E9C8B;
        padding: 1rem 1.2rem;
        border-radius: 10px;
        color: #344B42;
        margin: 1rem 0 1.3rem 0;
    }

    .question-number {
        color: #7E9C8B;
        font-size: .75rem;
        font-weight: 800;
        letter-spacing: .12em;
        text-transform: uppercase;
    }

    .question-text {
        font-size: 1.02rem;
        font-weight: 600;
        color: #253247;
        margin: .25rem 0 .6rem 0;
    }

    .dimension-card {
        background: white;
        border: 1px solid var(--line);
        border-radius: 16px;
        padding: 1.15rem 1.25rem;
        height: 100%;
        box-shadow: 0 5px 18px rgba(25,45,65,.035);
    }

    .score {
        font-family: Arial, Helvetica, sans-serif;
        font-size: 2rem;
        font-weight: 800;
        color: #203B59;
    }

    .score-label {
        color: #708093;
        font-size: .82rem;
    }

    .tag {
        display: inline-block;
        background: #EAF1EC;
        color: #426252;
        border-radius: 20px;
        padding: .25rem .65rem;
        font-size: .75rem;
        font-weight: 700;
    }

    .small-muted {
        color: #718094;
        font-size: .88rem;
    }

    div.stButton > button {
        background: #203B59;
        color: white;
        border: 0;
        border-radius: 10px;
        padding: .65rem 1.25rem;
        font-weight: 700;
        min-height: 2.8rem;
    }

    div.stButton > button:hover {
        background: #365C70;
        color: white;
        border: 0;
    }

    /* Likert alanı */
    div[data-testid="stRadio"] {
        color: #172B4D !important;
    }

    div[data-testid="stRadio"] [role="radiogroup"] {
        gap: .5rem;
        flex-wrap: wrap;
    }

    div[data-testid="stRadio"] [role="radiogroup"] label {
        background: #F5F8F6 !important;
        border: 1px solid #D5E0D9 !important;
        border-radius: 9px !important;
        padding: .45rem .75rem !important;
        margin: 0 !important;
        opacity: 1 !important;
    }

    div[data-testid="stRadio"] [role="radiogroup"] label p,
    div[data-testid="stRadio"] [role="radiogroup"] label span,
    div[data-testid="stRadio"] [role="radiogroup"] label div {
        color: #172B4D !important;
        -webkit-text-fill-color: #172B4D !important;
        opacity: 1 !important;
        font-weight: 600 !important;
    }

    div[data-testid="stRadio"] [role="radiogroup"] label:has(input:checked) {
        background: #DCEAE1 !important;
        border: 2px solid #668B79 !important;
    }

    div[data-testid="stRadio"] [role="radiogroup"] label:has(input:checked) p,
    div[data-testid="stRadio"] [role="radiogroup"] label:has(input:checked) span {
        color: #172B4D !important;
        -webkit-text-fill-color: #172B4D !important;
    }

    [data-testid="stProgressBar"] > div > div {
        background: #7E9C8B;
    }

    footer {
        visibility: hidden;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

DIMENSIONS = {
    "Özgecilik / Diğergamlık": {
        "items": [1, 2, 3, 4, 5],
        "description": "İş arkadaşlarına doğrudan karşılık veya zorunluluk beklemeden destek olma, bilgi ve kaynak paylaşma davranışlarıdır.",
        "examples": [
            "Yoğun iş yükü yaşayan bir çalışma arkadaşına destek olmak.",
            "Yeni başlayan bir çalışanın süreçleri öğrenmesine yardımcı olmak.",
            "İşle ilgili bir sorun yaşayan kişiye zaman ayırmak.",
        ],
        "advice": {
            "Gelişime açık": "İş arkadaşlarının desteğe ihtiyaç duyduğu anları fark etmeyi deneyebilirsin. Bilgi paylaşımı veya küçük bir yardım teklifiyle başlayabilirsin.",
            "Gelişmekte": "Yardım davranışını yalnızca yakın çalıştığın kişilerle sınırlı tutmamaya ve uygun olduğunda daha düzenli destek sunmaya odaklanabilirsin.",
            "Güçlü": "Yardımlaşma davranışını sürdürürken kendi iş önceliklerini de gözetebilir, bilgi ve deneyimini ekip içinde paylaşabilirsin.",
            "Belirgin güçlü": "Bu güçlü yönünü ekip içinde karşılıklı öğrenmeyi destekleyecek biçimde sürdürebilir; yardımın tek taraflı bir beklentiye dönüşmemesine dikkat edebilirsin.",
        },
    },
    "Vicdanlılık": {
        "items": [6, 7, 8],
        "description": "Çalışanın kendisinden beklenen asgari rol ve sorumlulukların ötesinde özen, disiplin ve sorumluluk göstermesidir.",
        "examples": [
            "Toplantı ve çalışma saatlerine özen göstermek.",
            "İşi tamamlamadan önce hata riskini azaltacak kontroller yapmak.",
            "Kişisel işlerin çalışma sorumluluklarını aksatmamasına dikkat etmek.",
        ],
        "advice": {
            "Gelişime açık": "Günlük işlerini planlamak, önceliklerini netleştirmek ve tamamladığın işleri gözden geçirmek faydalı olabilir.",
            "Gelişmekte": "İş takibini daha tutarlı hale getirebilir, özellikle yoğun dönemlerde de çalışma düzenini korumaya odaklanabilirsin.",
            "Güçlü": "Özenli çalışma yaklaşımını sürdürürken verimlilik ile mükemmeliyetçilik arasındaki dengeyi koruyabilirsin.",
            "Belirgin güçlü": "Bu davranışını sürdürürken iş standartlarının ekip için anlaşılır ve uygulanabilir olmasına katkıda bulunabilirsin.",
        },
    },
    "Nezaket": {
        "items": [9, 10, 11],
        "description": "Başkalarının işlerini ve sorumluluklarını etkileyebilecek durumlarda önceden bilgilendirme yaparak sorunların ortaya çıkmasını önlemeye yönelik davranışlardır.",
        "examples": [
            "Bir süreç değişikliğinin etkileyeceği kişileri önceden bilgilendirmek.",
            "Ortak işi etkileyen bir karar öncesinde ilgili kişilerle iletişim kurmak.",
            "Ekip arkadaşlarının iş akışını zorlaştırabilecek durumları önceden düşünmek.",
        ],
        "advice": {
            "Gelişime açık": "Bir kararın veya değişikliğin kimleri etkileyebileceğini önceden düşünmek ve ilgili kişileri zamanında bilgilendirmekle başlayabilirsin.",
            "Gelişmekte": "Önleyici iletişimi daha düzenli kullanabilir, özellikle ortak işlerde beklentileri ve olası etkileri netleştirebilirsin.",
            "Güçlü": "Bu yaklaşımını sürdürerek ekipler arası koordinasyonu ve bilgi akışını destekleyebilirsin.",
            "Belirgin güçlü": "Önleyici iletişim konusundaki güçlü yönünü korurken gereksiz bilgilendirme yükü oluşturmadan doğru kişiye, doğru zamanda ulaşmaya dikkat edebilirsin.",
        },
    },
    "Sportmenlik / Centilmenlik": {
        "items": [12, 13, 14, 15],
        "description": "İş yaşamındaki küçük aksaklıkları ve kaçınılmaz zorlukları yapıcı biçimde karşılamak, sorunlara dengeli yaklaşmaktır.",
        "examples": [
            "Küçük bir planlama değişikliğini gereksiz çatışmaya dönüştürmemek.",
            "Geçici aksaklıklarda çözüm seçeneklerine odaklanmak.",
            "İş ortamındaki sorunları dile getirirken yapıcı bir dil kullanmak.",
        ],
        "advice": {
            "Gelişime açık": "Aksaklıklarla karşılaştığında önce kontrol edebileceğin noktaları belirleyip çözüm seçeneklerine odaklanmayı deneyebilirsin.",
            "Gelişmekte": "Şikâyet ile yapıcı geri bildirim arasındaki farkı gözeterek sorunları çözüm önerileriyle birlikte dile getirebilirsin.",
            "Güçlü": "Yapıcı yaklaşımını sürdürürken önemli sorunları görmezden gelmemeye ve gerektiğinde açıkça dile getirmeye dikkat edebilirsin.",
            "Belirgin güçlü": "Zorlayıcı durumlarda dengeleyici rolünü sürdürebilir; yapıcı itirazın ve sorun bildirimlerinin de sağlıklı işleyişin parçası olduğunu hatırlayabilirsin.",
        },
    },
    "Sivil Erdem": {
        "items": [16, 17, 18, 19],
        "description": "Çalışanın kurumun genel yaşamına, gelişimine ve karar süreçlerine ilgi göstermesi ve uygun fırsatlarda gönüllü katkı sunmasıdır.",
        "examples": [
            "Kurum içi duyuru ve prosedürleri takip etmek.",
            "Kurumun sosyal veya gelişim odaklı faaliyetlerine gönüllü katılmak.",
            "Araştırma, proje ve iyileştirme çalışmalarına katkı sunmak.",
        ],
        "advice": {
            "Gelişime açık": "Kurum içindeki gelişmeleri takip etmek ve ilgi duyduğun bir iyileştirme alanında görüş paylaşmakla başlayabilirsin.",
            "Gelişmekte": "Kurumun gelişimine katkı sunabileceğin toplantı, proje veya çalışma gruplarını takip ederek katılımını artırabilirsin.",
            "Güçlü": "Kurumsal gelişime yönelik katkını sürdürürken farklı ekiplerin bakış açılarını da sürece dahil etmeye çalışabilirsin.",
            "Belirgin güçlü": "Kurumsal konulara yönelik ilgini ve katılımını koruyabilir; fikirlerinin uygulanabilir önerilere dönüşmesine destek olabilirsin.",
        },
    },
}

QUESTIONS = [
    "Günlük izin alan bir çalışanın o günkü işlerini ben yaparım.",
    "Aşırı iş yükü ile uğraşan bir şirket çalışanına yardım ederim.",
    "Yeni işe başlayan birisinin işi öğrenmesine yardımcı olurum.",
    "İşle ilgili problemlerde elimde bulunan malzemeleri diğerleri ile paylaşmaktan kaçınmam.",
    "İş esnasında sorunla karşılaşan kişilere yardım etmek için gerekli zamanı ayırırım.",
    "Zamanımın çoğunu işimle ilgili faaliyetlerle geçiririm.",
    "Şirketim için olumlu imaj yaratacak tüm faaliyetlere katılmak isterim.",
    "Mesai içerisinde kişisel işlerim için zaman harcamam.",
    "Diğer çalışanların hak ve hukukuna saygı gösteririm.",
    "Beklenmeyen problemler oluştuğunda diğer çalışanları zarar görmemeleri için uyarırım.",
    "Birlikte görev yaptığım diğer kişiler için problem yaratmamaya gayret ederim.",
    "Önemsiz sorunlar için şikayet ederek vaktimi boşa harcamam.",
    "Mesai ortamı ile ilgili olarak problemlere odaklanmak yerine olayların pozitif yönünü görmeye çalışırım.",
    "Mesaide yaşadığım yeni durumlara karşı gücenme ya da kızgınlık duymam.",
    "Şirket içinde çıkan çatışmaların çözümlenmesinde aktif rol alırım.",
    "Üst yönetimce yayımlanan duyuru, mesaj, prosedür ya da kısa notları okurum ve ulaşabileceğim bir yerde bulundururum.",
    "Şirketin sosyal faaliyetlerine kendi isteğimle katılırım.",
    "Şirket yapısında yapılan değişimlere ayak uydururum.",
    "Her türlü geliştirici faaliyet icra eden araştırma ve proje gruplarının içerisinde yer alırım.",
]

OPTIONS = {
    "1 — Hiçbir zaman": 1,
    "2 — Çok nadir": 2,
    "3 — Nadiren": 3,
    "4 — Ara sıra": 4,
    "5 — Sıklıkla": 5,
    "6 — Her zaman": 6,
}

LEVELS = [
    (0.0, 4.0, "Gelişime açık"),
    (4.0, 6.0, "Gelişmekte"),
    (6.0, 8.0, "Güçlü"),
    (8.0, 10.01, "Belirgin güçlü"),
]

def to_ten(raw_mean):
    return (raw_mean - 1) * 2

def level_for(score):
    for low, high, label in LEVELS:
        if low <= score < high:
            return label
    return "Belirgin güçlü"

def score_color(score):
    if score < 4:
        return "#B66B58"
    if score < 6:
        return "#B18B4D"
    if score < 8:
        return "#668B79"
    return "#426B5A"

def hero():
    st.markdown(
        """
        <div class="hero">
          <div class="eyebrow">Kişisel farkındalık değerlendirmesi</div>
          <h1>Organizasyonel Vatandaşlık Davranışı Ölçeği</h1>
          <p>Basım ve Şeşen, 2006 &nbsp;·&nbsp; 19 madde &nbsp;·&nbsp; 5 alt boyut</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

def show_level(score):
    return level_for(score)

def reset_app():
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.rerun()

if "page" not in st.session_state:
    st.session_state.page = "intro"
if "answers" not in st.session_state:
    st.session_state.answers = {}

hero()

if st.session_state.page == "intro":
    st.markdown("### Başlamadan önce")
    st.markdown(
        """
        <div class="notice">
        Bu uygulama, organizasyonel vatandaşlık davranışları hakkında kişisel farkındalık
        kazanmanıza yardımcı olmak amacıyla hazırlanmıştır. Yanıtlarınız herhangi bir
        veri tabanına kaydedilmez veya dışarı aktarılmaz. Değerlendirme yalnızca bu
        oturum sırasında hesaplanır; oturum sona erdiğinde yanıtlar sıfırlanır.
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div class="panel">
        <b>Nasıl yanıtlamalısınız?</b><br>
        Aşağıdaki ifadeleri, iş yaşamınızdaki genel davranışlarınızı düşünerek yanıtlayın.
        Her ifade için sizi en iyi tanımlayan sıklık seçeneğini işaretleyin.
        Doğru veya yanlış yanıt yoktur; önemli olan kendi davranışlarınızı olabildiğince
        gerçekçi değerlendirmenizdir.
        <br><br>
        <span class="small-muted">Yanıt ölçeği: 1 = Hiçbir zaman · 6 = Her zaman</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("Değerlendirmeye başla", use_container_width=True):
        st.session_state.page = "questions"
        st.rerun()

elif st.session_state.page == "questions":
    st.markdown("### Değerlendirme")
    st.caption("19 ifadeyi yanıtlayın. Seçimleriniz bu oturum boyunca geçici olarak tutulur.")
    answered = len(st.session_state.answers)
    st.progress(answered / len(QUESTIONS), text=f"{answered} / 19 ifade yanıtlandı")

    with st.form("scale_form"):
        for i, question in enumerate(QUESTIONS, start=1):
            st.markdown('<div class="panel">', unsafe_allow_html=True)
            st.markdown(f'<div class="question-number">İFADE {i:02d}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="question-text">{question}</div>', unsafe_allow_html=True)
            choice_labels = list(OPTIONS.keys())
            prior = st.session_state.answers.get(i)
            default_index = (prior - 1) if prior else None
            selected = st.radio(
                "Yanıtınız",
                options=choice_labels,
                index=default_index,
                horizontal=True,
                key=f"q_{i}",
                label_visibility="collapsed",
            )
            st.session_state.answers[i] = OPTIONS[selected] if selected else None
            st.markdown("</div>", unsafe_allow_html=True)

        submitted = st.form_submit_button("Ölçeği tamamla", use_container_width=True)
        if submitted:
            missing = [i for i in range(1, 20) if st.session_state.answers.get(i) is None]
            if missing:
                st.error(f"Lütfen tüm ifadeleri yanıtlayın. Yanıtlanmayan ifade sayısı: {len(missing)}")
            else:
                st.session_state.page = "results"
                st.rerun()

elif st.session_state.page == "results":
    answers = st.session_state.answers
    if len(answers) != 19 or any(answers.get(i) is None for i in range(1, 20)):
        st.session_state.page = "questions"
        st.rerun()

    raw_overall = sum(answers.values()) / 19
    overall = to_ten(raw_overall)
    overall_level = show_level(overall)

    scores = {}
    for name, data in DIMENSIONS.items():
        raw = sum(answers[i] for i in data["items"]) / len(data["items"])
        scores[name] = to_ten(raw)

    st.markdown("### Değerlendirme sonuçların")
    st.markdown(
        """
        <div class="notice">
        Puanlar 10 üzerinden gösterilir. Bu sonuçlar tanı, performans notu veya çalışan
        karşılaştırması değildir; kişinin kendi yanıtlarına dayalı bir farkındalık
        değerlendirmesidir.
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown(
            f"""
            <div class="dimension-card">
              <div class="score-label">GENEL PUAN</div>
              <div class="score">{overall:.1f}<span style="font-size:1rem;color:#8290A0"> / 10</span></div>
              <span class="tag">{overall_level}</span>
              <p class="small-muted" style="margin-top:.8rem">19 maddenin aritmetik ortalaması üzerinden hesaplanmıştır.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown("#### Genel değerlendirme")
        if overall < 4:
            general_text = "Yanıtların, organizasyonel vatandaşlık davranışlarının bazı alanlarda daha sınırlı sıklıkta sergilendiğine işaret ediyor. Bu durum tek başına isteksizlik anlamına gelmez; iş yükü, rol açıklığı, ekip ilişkileri ve kurumun sunduğu fırsatlar da davranışları etkileyebilir."
        elif overall < 6:
            general_text = "Yanıtların, organizasyonel vatandaşlık davranışlarının belirli durumlarda sergilendiğini gösteriyor. Bu davranışları daha tutarlı hale getirmek için hangi koşullarda gönüllü katkı sunduğunu ve hangi koşullarda zorlandığını gözlemleyebilirsin."
        elif overall < 8:
            general_text = "Yanıtların, organizasyonel vatandaşlık davranışlarını genel olarak belirgin biçimde sergilediğini gösteriyor. Güçlü davranışlarını sürdürürken bunları farklı ekip ve iş koşullarına da taşıyabilirsin."
        else:
            general_text = "Yanıtların, organizasyonel vatandaşlık davranışlarını yüksek sıklıkta sergilediğini gösteriyor. Bu yaklaşımını sürdürürken gönüllü katkının sürdürülebilir olmasına ve kendi iş-yaşam sınırlarını korumaya da dikkat edebilirsin."
        st.write(general_text)

    st.markdown("### Alt boyut skorları")
    st.caption("Her alt boyut, kendisine ait maddelerin ortalaması alınarak 10 puanlık ölçeğe dönüştürülmüştür.")

    names = list(DIMENSIONS.keys())
    for start in range(0, len(names), 2):
        cols = st.columns(2)
        for col, name in zip(cols, names[start:start+2]):
            score = scores[name]
            level = show_level(score)
            with col:
                st.markdown(
                    f"""
                    <div class="dimension-card">
                      <div class="score-label">{name.upper()}</div>
                      <div class="score">{score:.1f}<span style="font-size:1rem;color:#8290A0"> / 10</span></div>
                      <span class="tag">{level}</span>
                      <div style="height:8px;background:#EDF1EE;border-radius:20px;margin-top:1rem">
                        <div style="height:8px;width:{score*10}%;background:{score_color(score)};border-radius:20px"></div>
                      </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    st.markdown("### Boyutlara ilişkin değerlendirmeler")
    for name, data in DIMENSIONS.items():
        score = scores[name]
        level = show_level(score)
        st.markdown(f"#### {name} · {score:.1f}/10")
        st.write(data["description"])
        st.markdown("**İş hayatından örnekler**")
        for example in data["examples"]:
            st.markdown(f"- {example}")
        st.markdown(f"**Senin puanına göre değerlendirme: _{level}_**")
        st.write(data["advice"][level])
        st.divider()

    # En yüksek ve en düşük boyutlar
    highest = max(scores, key=scores.get)
    lowest = min(scores, key=scores.get)
    st.markdown("### Genel profilin")
    if highest == lowest:
        st.write("Beş alt boyut puanın birbirine eşit. Bu nedenle belirgin bir güçlü veya gelişime açık boyut ayrışmıyor.")
    else:
        st.write(
            f"En yüksek puanın **{highest}** boyutunda ({scores[highest]:.1f}/10). "
            f"Bu alan, kendi yanıtlarına göre daha sık sergilediğin davranışları temsil ediyor."
        )
        st.write(
            f"En düşük puanın **{lowest}** boyutunda ({scores[lowest]:.1f}/10). "
            "Bu alanı bir eksiklik etiketi olarak değil, üzerinde düşünebileceğin olası bir gelişim alanı olarak ele alabilirsin."
        )

    st.markdown(
        """
        <div class="notice">
        <b>Sonuçları yorumlarken:</b> Organizasyonel vatandaşlık davranışları yalnızca
        bireysel tercihlerle açıklanamaz. İş tatmini, örgütsel adalet, yönetici desteği,
        psikolojik güvenlik, iş yükü ve kurum kültürü gibi çalışma koşulları da bu
        davranışların ortaya çıkmasını etkileyebilir. Ayrıca yüksek puan, çalışanın
        sürekli olarak görev tanımının ötesinde çalışması gerektiği anlamına gelmez.
        Gönüllülük ve sürdürülebilir iş yükü önemlidir.
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("#### Puanlama ve yöntem notu")
    st.caption(
        "Kaynak: Basım ve Şeşen (2006), Örgütsel Vatandaşlık Davranışı Ölçeği Uyarlama ve "
        "Karşılaştırma Çalışması. Özgün ölçek 19 madde ve 6'lı sıklık yanıtından oluşur. "
        "10'luk dönüşüm (madde ortalaması − 1) × 2 formülüyle yapılmıştır. "
        "Dört yorum aralığı uygulamanın farkındalık amaçlı betimsel kategorileridir; "
        "makalede tanımlanmış normatif eşikler değildir. Makalede boyutların ayrışma "
        "geçerliliğinin tam olarak desteklenmediği de raporlanmıştır."
    )

    c1, c2 = st.columns(2)
    with c1:
        if st.button("Yanıtları sıfırla ve yeniden başla", use_container_width=True):
            reset_app()
    with c2:
        if st.button("Değerlendirmeye geri dön", use_container_width=True):
            st.session_state.page = "questions"
            st.rerun()
