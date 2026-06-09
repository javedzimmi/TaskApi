from utils.message_helper import get_toast_message

def toast(key:str,current_user):
    lang=getattr(current_user,"lang","en") or "en"
    return get_toast_message(key,lang)