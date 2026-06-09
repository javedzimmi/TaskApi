from ToastKeys.ToastMessageKeys import ToastMessageKeys
from ToastKeys.ToastMessageKeysHI import ToastMessageKeysHI

def get_toast_message(key:str,lang:str=("en")):
    language={
        "en": ToastMessageKeys,
        "hi": ToastMessageKeysHI,
        
    }
    
    message_class=language.get(lang,ToastMessageKeys)
    return getattr(message_class,key)