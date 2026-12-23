import streamlit as st
import re

st.set_page_config(
    page_title="Copper Contract Advisor",
    page_icon="🤖",
    layout="centered"
)

contracts = [
    {
        "name": "Quantity Discount",
        "persian": "قرارداد تخفیف مقداری",
        "rules": [
            ["تخفیف", "کاهش قیمت", "قیمت کمتر", "ارزان‌تر"],
            ["حجم سفارش", "مقدار سفارش", "سفارش بزرگ",
             "خرید بیشتر", "حجم خرید"]
        ],
        "reason": "طرفین به دنبال کاهش قیمت واحد در ازای افزایش مقدار سفارش هستند.",
        "application": "تعیین قیمت واحد متفاوت برای سطوح مختلف مقدار سفارش."
    },
    {
        "name": "Revenue Sharing",
        "persian": "قرارداد تسهیم درآمد",
        "rules": [
            ["درآمد", "درآمد فروش", "مبلغ فروش"],
            ["سهم", "درصد", "مشارکت", "تسهیم"]
        ],
        "reason": "طرفین به دنبال مشارکت در درآمد حاصل از فروش محصول هستند.",
        "application": "تعیین قیمت اولیه و سهم هر طرف از درآمد فروش."
    },
    {
        "name": "Total Minimum Commitment",
        "persian": "قرارداد حداقل تعهد کل خرید",
        "rules": [
            ["حداقل", "تضمین خرید", "تعهد خرید"],
            ["سالانه", "سال", "دوره", "مجموع خرید", "کل خرید"]
        ],
        "reason": "تأمین‌کننده خواهان تضمین حداقل خرید در یک دوره مشخص است.",
        "application": "تعیین حداقل خرید تجمعی با امکان تغییر مقدار سفارش در هر دوره."
    },
    {
        "name": "Option Contract",
        "persian": "قرارداد اختیار خرید",
        "rules": [
            ["رزرو", "حق خرید", "اختیار خرید"],
            ["بدون الزام", "بدون تعهد", "عدم الزام",
             "در صورت نیاز", "اجباری نباشد"]
        ],
        "reason": "خریدار به دنبال حفظ انعطاف‌پذیری بدون الزام به خرید است.",
        "application": "رزرو ظرفیت در ازای حق اختیار و تعیین قیمت اعمال اختیار."
    }
]


def normalize(text):
    text = text.replace("ي", "ی").replace("ك", "ک")
    text = text.replace("\u200c", " ")
    return re.sub(r"\s+", " ", text).strip().lower()


def analyze(text):
    text = normalize(text)
    results = []

    for contract in contracts:
        matched = all(
            any(normalize(word) in text for word in group)
            for group in contract["rules"]
        )

        if matched:
            results.append(contract)

    return results


st.title("Copper Contract Advisor")

st.subheader("مشاور هوشمند قراردادهای زنجیره تأمین مس")

st.write(
    "متن مکالمه یا مکاتبه تجاری خود را وارد کنید "
    "تا قرارداد مناسب برای همکاری پیشنهاد شود."
)

conversation = st.text_area(
    "متن مکالمه یا مکاتبه",
    height=250,
    placeholder="متن موردنظر را اینجا وارد کنید..."
)

if st.button("تحلیل مکالمه", type="primary"):

    if not conversation.strip():
        st.warning("لطفاً متن مکالمه را وارد کنید.")

    else:
        results = analyze(conversation)

        if results:
            st.success("قراردادهای پیشنهادی شناسایی شدند.")

            for result in results:
                st.divider()

                st.subheader(result["persian"])
                st.write(result["name"])

                st.markdown("**دلیل پیشنهاد قرارداد:**")
                st.write(result["reason"])

                st.markdown("**نحوه کاربرد قرارداد:**")
                st.write(result["application"])

        else:
            st.warning(
                "اطلاعات برای تشخیص قرارداد مناسب کافی نیست."
            )

            st.write(
                "لطفاً درباره شرایط قیمت، مقدار خرید، "
                "تعهدات طرفین و نحوه تقسیم درآمد "
                "اطلاعات بیشتری ارائه کنید."
            )

st.divider()

st.caption(
    "Copper Contract Advisor | Rule-Based Expert System"
)
