import base64,requests
from config import HF_API_KEY

API_URL = "https://router.huggingface.co/v1/chat/completions"

HEADERS = {"Authorization": f"Bearer {HF_API_KEY}", "Content-Type": "application/json"}

MODELS = [

"Qwen/Qwen3-VL-8B-Instruct:together",

"Qwen/Qwen3-VL-32B-Instruct:together",

"Qwen/Qwen2.5-VL-32B-Instruct:together",

"Qwen/Qwen2-VL-7B-Instruct:together",

]
def data_url(b:bytes)->str:
    try:
        j=r.json()
        return j.get("error",{}).get("massage") or str(j)
    except Exception:
        return (r.text or "").strip() or r.reason or "Request failed"
def box(title:str,lines:list[str],icon:str):
    w=max(30,len(title)+4,*(len(x) for x in lines))
    print("\n"+"r"+"-"(w+2)+"r")
    print(f"|{icon} {title.1just(w-2)}|")
    print("|"+"-"+(w+2)+"|")
    for x in lines:
        print("|"+"-"*(w+2)+"\n")

def caption_single_image():
    image_source=input("Enter Image filename (default:test.jpg):").strip() or
    try:
        with open(image_source,"rb") as f:
            img=f.read()
    except Exception as e:
        box("File Error",[f"Could not load {image_source}",f"Reason:{e}"],"❌")
        return
    
    base={
        "massage":[{
            "role":"user",
            "content":[{"type": "text","text":"Give a short caption for this image"},
                     {"type:"image_url","image_url":{"url":data_url(img)}},  ],
        }],"max tokens":60,
        "temperature":0.2,
    }


    last=None
    for model in MODELS:
    payload=dict(base,model=model)
    try:
    r=requests.post(API_URL,headers=HEADERS,json=payload,timeout=120)
    except requests.RequestException as e:
    last=f"Request failed:{e}"
    continue
    
    if r.status_code !=200:
    last=extract_err(r)

    try:
    d=rjson()
    except Exception:
    last="Non-JSON response recieved  from the API "
    


