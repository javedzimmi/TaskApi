from models.UserActivityLog import UserActivityLog
import requests
def get_location_from_ip(ip:str):
    # if ip.startswith(("127.", "10.", "192.168.")) or ip in ("::1", "localhost"):
    #     return "Unknown", "Unknown", "Unknown"
    
    try:
        
        res = requests.get(f"https://ipapi.co/{ip}/json/", timeout=3)
        
        data = res.json()
        print("step 1",data)
        
        state = data.get("region", "Unknown")
        city = data.get("city", "Unknown")
        country = data.get("country_name", "Unknown")
        return state,city,country
    except Exception:
        
        return "Unknown", "Unknown", "Unknown"


def get_client_ip(request):
    
    xff = request.headers.get("x-forwarded-for")
    if xff:
        # first IP = real client
        return xff.split(",")[0].strip()

    return request.client.host


def log_user_activity(*,db,request,action_msg:str,currect_user:dict |None =None):
    
    
    # user_agent=request.headers.get("user_agent","Unknown")
    user_agent = request.headers.get("user-agent", "Unknown")
    
    ip = get_client_ip(request)
    print('ip',ip)
    
    state,city,country=get_location_from_ip(ip)
    
    activity=UserActivityLog(
        user_id=currect_user["id"] if currect_user else None,
        name=currect_user["name"] if currect_user else None,
        email=currect_user["email"] if currect_user else None,
        
        ip_address=ip,
        
        
        action_url=str(request.url),
        action_msg=action_msg,
        
        browser=user_agent,
        device="Mobile" if "Mobile" in user_agent else "Desktop",
        timezone=request.headers.get("timezone","Unknown"),
        
        state=state,
        city=city,
        country=country
    
    )
    db.add(activity)
    db.commit()
    