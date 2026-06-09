class ToastMessageKeysHI:
    # Auth / Signup / Login
    EMAIL_EXIST = "📧 ईमेल पहले से मौजूद है"
    EMAIL_NOT_REGISTERED = "📭 ईमेल पंजीकृत नहीं है"
    EMAIL_NOT_VERIFIED = "🚫 लॉगिन रोका गया: ईमेल सत्यापित नहीं है"
    EMAIL_VERIFIED = "ℹ️ ईमेल पहले से सत्यापित है"
    EMAIL_VERIFIED_SUCCESS = "✅ ईमेल सफलतापूर्वक सत्यापित हो गया"

    PASSWORD_NOT_MATCH = "❌ पासवर्ड मेल नहीं खा रहे हैं"
    WRONG_PASSWORD = "🔐 गलत पासवर्ड"
    WEAK_PASSWORD = "⚠️ पासवर्ड बहुत कमजोर है"

    SIGNUP_SUCCESS_EMAIL_VERIFY = (
        "🎉 साइनअप सफल रहा! कृपया आगे बढ़ने के लिए अपना ईमेल सत्यापित करें"
    )

    LOGIN_SUCCESS = "✅ उपयोगकर्ता सफलतापूर्वक लॉगिन हो गया"
    LOGOUT_USER = "👋 उपयोगकर्ता सफलतापूर्वक लॉगआउट हो गया"

    INTERNAL_SERVER_ERROR = (
        "🔥 आंतरिक सर्वर त्रुटि। कृपया बाद में पुनः प्रयास करें"
    )

    USER_NOT_FOUND = "❌ उपयोगकर्ता नहीं मिला"
    DELETE_USER = "🗑️ उपयोगकर्ता सफलतापूर्वक हटा दिया गया"

    OLD_PASSWORD_INCORRECT = "❌ पुराना पासवर्ड गलत है"

    # OTP / Password Reset
    INVALID_OTP = "❌ अमान्य OTP"
    OTP_EXPIRED = "⌛ OTP की समय-सीमा समाप्त हो चुकी है"
    OTP_SENT = "📨 OTP आपके ईमेल पर भेज दिया गया है"
    OTP_NOT_VERIFIED = "⚠️ OTP सत्यापित नहीं है"

    PASSWORD_RESET = "🔁 पासवर्ड सफलतापूर्वक रीसेट कर दिया गया"

    # Permission
    PERMISSION_CREATE = "✅ अनुमति सफलतापूर्वक बनाई गई"
    PERMISSION_UPDATE = "✏️ अनुमति सफलतापूर्वक अपडेट की गई"
    PERMISSION_DELETE = "🗑️ अनुमति सफलतापूर्वक हटाई गई"

    PERMISSION_EXIST = "⚠️ अनुमति पहले से मौजूद है"
    PERMISSION_NOT_FOUND = "❌ अनुमति नहीं मिली"
    UPDATE_PERMISSION_EXIST = (
        "⚠️ इस मॉड्यूल और एक्शन के साथ अनुमति पहले से मौजूद है"
    )

    # Role
    ROLE_CREATE = "✅ भूमिका सफलतापूर्वक बनाई गई"
    ROLE_UPDATE = "✏️ भूमिका सफलतापूर्वक अपडेट की गई"
    ROLE_DELETE = "🗑️ भूमिका सफलतापूर्वक हटाई गई"

    ROLE_NOT_FOUND = "❌ भूमिका नहीं मिली"
    ROLE_EXIST = "⚠️ भूमिका पहले से मौजूद है"
    ROLE_ASSIGN = "🔗 भूमिका सफलतापूर्वक असाइन की गई"

    DELETE_USER_ROLE = "🧹 उपयोगकर्ता की भूमिका सफलतापूर्वक हटाई गई"

    # User Role
    USER_ROLE_CREATE = "✅ उपयोगकर्ता की भूमिका सफलतापूर्वक बनाई गई"
    USER_ROLE_UPDATE = "✏️ उपयोगकर्ता की भूमिका सफलतापूर्वक अपडेट की गई"
    USER_ROLE_DELETE = "🗑️ उपयोगकर्ता की भूमिका सफलतापूर्वक हटाई गई"

    USER_ROLE_NOT_FOUND = "❌ उपयोगकर्ता की भूमिका नहीं मिली"
    USER_ROLE_EXIST = "⚠️ उपयोगकर्ता की भूमिका पहले से मौजूद है"
    LANGUAGE_UPDATED = "भाषा सफलतापूर्वक अपडेट हो गई"
    
    
    ACCESS_DENIED = "🚫 एक्सेस अस्वीकृत है"
    COMPANY_CANNOT_DELETE_ITSELF = "⚠️ कंपनी खुद को डिलीट नहीं कर सकती"

    DESIGNATION_NOT_FOUND = "❌ पद (Designation) नहीं मिला"

    DESIGNATION_ALREADY_EXISTS = "⚠️ यह पद (Designation) पहले से मौजूद है"
    DESIGNATION_CREATED_SUCCESSFULLY = "✅ पद (Designation) सफलतापूर्वक बनाया गया"
    DESIGNATION_UPDATED_SUCCESSFULLY = "✏️ पद (Designation) सफलतापूर्वक अपडेट किया गया"
    DESIGNATION_DELETED_SUCCESSFULLY = "🗑️ पद (Designation) सफलतापूर्वक हटाया गया"
