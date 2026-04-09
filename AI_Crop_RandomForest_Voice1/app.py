from flask import Flask, render_template, request
import pickle
import requests

# Telugu voice import
from voice_utils import speak_telugu

app = Flask(__name__)

def get_weather(city):

    API_KEY="92aae91f5629a3bca45e666d6ce12f2c"

    url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:

        response=requests.get(url).json()

        # API fail అయితే
        if "main" not in response:

            print("Weather API Error:",response)

            # fallback values
            temp=30
            humidity=65
            weather="Clear"

        else:

            temp=response["main"]["temp"]
            humidity=response["main"]["humidity"]
            weather=response["weather"][0]["main"]


    except:

        # internet error
        temp=30
        humidity=65
        weather="Clear"



    # temperature category
    if temp>32:
        temp_label="Hot"

    elif temp>20:
        temp_label="Moderate"

    else:
        temp_label="Cool"



    # rainfall अंदాజు
    if weather.lower() in ["rain","drizzle","thunderstorm"]:

        rainfall="High"

    elif humidity>60:

        rainfall="Medium"

    else:

        rainfall="Low"



    return temp_label,rainfall,temp,humidity

import requests

def get_market_price(crop):

    api_key = "579b464db66ec23bdd000001b35b8717e7f34b4d7d1090048508b188"

    url = "https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070"

    params = {

        "api-key": api_key,

        "format": "json",

        "limit": 30,

        "filters[commodity]": crop

    }

    try:

        response = requests.get(url, params=params)

        data = response.json()

        records = data.get("records", [])

        if records:

            price = records[0].get("modal_price")

            return price

        else:

            return "N/A"

    except:

        return "N/A"

# ======================
# MODEL LOAD
# ======================

model = pickle.load(open("models/random_forest.pkl","rb"))

le_rain = pickle.load(open("models/le_rain.pkl","rb"))
le_soil = pickle.load(open("models/le_soil.pkl","rb"))
le_water = pickle.load(open("models/le_water.pkl","rb"))
le_season = pickle.load(open("models/le_season.pkl","rb"))
le_temp = pickle.load(open("models/le_temp.pkl","rb"))
le_land = pickle.load(open("models/le_land.pkl","rb"))
le_crop = pickle.load(open("models/le_crop.pkl","rb"))


# ======================
# CROP INFORMATION
# ======================

crop_info = {

"వరి":{
"top3":["గోధుమ","మొక్కజొన్న","చెరకు"],
"fertilizer":"యూరియా + డీఏపీ",
"disease":"లీఫ్ బ్లాస్ట్ నివారణ: ఫంగిసైడ్ స్ప్రే చేయాలి"
},

"గోధుమ":{
"top3":["జొన్న","సెనగలు","ఆవాలు"],
"fertilizer":"ఎన్‌పీకే ఎరువు",
"disease":"రస్ట్ నివారణ: రోగ నిరోధక విత్తనాలు వాడాలి"
},

"మొక్కజొన్న":{
"top3":["జొన్న","సజ్జలు","సోయాబీన్"],
"fertilizer":"ఎన్‌పీకే + యూరియా",
"disease":"లీఫ్ స్పాట్ నివారణ: పంట మార్పిడి చేయాలి"
},

"సజ్జలు":{
"top3":["జొన్న","మొక్కజొన్న","గోధుమ"],
"fertilizer":"సేంద్రియ ఎరువు",
"disease":"డౌనీ మిల్డ్యూ నివారణ"
},

"జొన్న":{
"top3":["సజ్జలు","మొక్కజొన్న","గోధుమ"],
"fertilizer":"యూరియా",
"disease":"గ్రెయిన్ మోల్డ్ నివారణ"
},

"సెనగలు":{
"top3":["మినుములు","పెసలు","కందులు"],
"fertilizer":"డీఏపీ",
"disease":"విల్ట్ నివారణ"
},

"పెసలు":{
"top3":["మినుములు","సెనగలు","మినపలు"],
"fertilizer":"సేంద్రియ ఎరువు",
"disease":"మోజాయిక్ వైరస్ నివారణ"
},

"కందులు":{
"top3":["సెనగలు","పెసలు","మినపలు"],
"fertilizer":"డీఏపీ",
"disease":"స్టెమ్ బ్లైట్ నివారణ"
},

"వేరుశెనగ":{
"top3":["సోయాబీన్","సూర్యకాంతి","నువ్వులు"],
"fertilizer":"జిప్సం + ఎన్‌పీకే",
"disease":"టిక్కా వ్యాధి నివారణ"
},

"సోయాబీన్":{
"top3":["వేరుశెనగ","సూర్యకాంతి","మొక్కజొన్న"],
"fertilizer":"రైజోబియం",
"disease":"రస్ట్ నివారణ"
},

"ఆవాలు":{
"top3":["నువ్వులు","సూర్యకాంతి","వేరుశెనగ"],
"fertilizer":"ఎన్‌పీకే",
"disease":"బ్లైట్ నివారణ"
},

"నువ్వులు":{
"top3":["ఆవాలు","వేరుశెనగ","సూర్యకాంతి"],
"fertilizer":"సేంద్రియ ఎరువు",
"disease":"విల్ట్ నివారణ"
},

"సూర్యకాంతి":{
"top3":["వేరుశెనగ","సోయాబీన్","ఆవాలు"],
"fertilizer":"ఎన్‌పీకే",
"disease":"రస్ట్ నివారణ"
},

"పత్తి":{
"top3":["సోయాబీన్","వేరుశెనగ","మొక్కజొన్న"],
"fertilizer":"యూరియా + పొటాష్",
"disease":"బాల్ వర్మ్ నివారణ"
},

"చెరకు":{
"top3":["వరి","మొక్కజొన్న","గోధుమ"],
"fertilizer":"కంపోస్ట్ + యూరియా",
"disease":"రెడ్ రాట్ నివారణ"
},

"టమోటా":{
"top3":["వంకాయ","మిరప","బెండకాయ"],
"fertilizer":"వెర్మీ కంపోస్ట్",
"disease":"లీఫ్ కర్ల్ నివారణ"
},

"బంగాళదుంప":{
"top3":["ఉల్లిపాయ","టమోటా","క్యారెట్"],
"fertilizer":"ఎన్‌పీకే",
"disease":"లేట్ బ్లైట్ నివారణ"
},

"ఉల్లిపాయ":{
"top3":["వెల్లుల్లి","బంగాళదుంప","టమోటా"],
"fertilizer":"కంపోస్ట్",
"disease":"పర్పుల్ బ్లాచ్ నివారణ"
},

"వంకాయ":{
"top3":["టమోటా","మిరప","బెండకాయ"],
"fertilizer":"సేంద్రియ ఎరువు",
"disease":"ఫ్రూట్ బోరర్ నివారణ"
},

"క్యాబేజీ":{
"top3":["కాలీఫ్లవర్","పాలకూర","బ్రోకోలీ"],
"fertilizer":"ఎన్‌పీకే",
"disease":"బ్లాక్ రాట్ నివారణ"
},

"కాలీఫ్లవర్":{
"top3":["క్యాబేజీ","పాలకూర","బ్రోకోలీ"],
"fertilizer":"కంపోస్ట్",
"disease":"మిల్డ్యూ నివారణ"
},

"బెండకాయ":{
"top3":["వంకాయ","టమోటా","మిరప"],
"fertilizer":"యూరియా",
"disease":"మోజాయిక్ వైరస్ నివారణ"
},

"గుమ్మడికాయ":{
"top3":["దోసకాయ","బీరకాయ","పుచ్చకాయ"],
"fertilizer":"సేంద్రియ ఎరువు",
"disease":"మిల్డ్యూ నివారణ"
},

"మిరప":{
"top3":["టమోటా","వంకాయ","బెండకాయ"],
"fertilizer":"ఎన్‌పీకే",
"disease":"అంత్రాక్నోస్ నివారణ"
},

"వెల్లుల్లి":{
"top3":["ఉల్లిపాయ","అల్లం","బంగాళదుంప"],
"fertilizer":"సేంద్రియ ఎరువు",
"disease":"వైట్ రాట్ నివారణ"
},

"అల్లం":{
"top3":["పసుపు","వెల్లుల్లి","ఉల్లిపాయ"],
"fertilizer":"కంపోస్ట్",
"disease":"రైజోమ్ రాట్ నివారణ"
},

"పసుపు":{
"top3":["అల్లం","వెల్లుల్లి","ఉల్లిపాయ"],
"fertilizer":"సేంద్రియ ఎరువు",
"disease":"లీఫ్ బ్లాచ్ నివారణ"
},
"బార్లీ":{
"top3":["గోధుమ","జొన్న","సజ్జలు"],
"fertilizer":"ఎన్‌పీకే (NPK) ఎరువు",
"disease":"లీఫ్ రస్ట్ నివారణ: ఫంగిసైడ్ స్ప్రే చేయాలి"
},

"మినుములు":{
"top3":["పెసలు","సెనగలు","కందులు"],
"fertilizer":"డీఏపీ + సేంద్రియ ఎరువు",
"disease":"యెల్లో మోజాయిక్ వైరస్ నివారణ: పురుగుమందు స్ప్రే"
},

"మసూర్ పప్పు":{
"top3":["సెనగలు","మినుములు","పెసలు"],
"fertilizer":"డీఏపీ ఎరువు",
"disease":"విల్ట్ నివారణ: విత్తన శుద్ధి చేయాలి"
},

"పప్పుధాన్యాలు":{
"top3":["సెనగలు","పెసలు","మినుములు"],
"fertilizer":"సేంద్రియ ఎరువు + రైజోబియం",
"disease":"రూట్ రాట్ నివారణ: పంట మార్పిడి చేయాలి"
}

}

    
    
profit_info = {

"వరి":50000,
"గోధుమ":42000,
"మొక్కజొన్న":45000,
"సజ్జలు":30000,
"జొన్న":28000,

"సెనగలు":52000,
"పెసలు":46000,
"కందులు":47000,

"వేరుశెనగ":60000,
"సోయాబీన్":55000,
"ఆవాలు":53000,
"నువ్వులు":58000,
"సూర్యకాంతి":57000,

"పత్తి":65000,
"చెరకు":70000,

"టమోటా":68000,
"బంగాళదుంప":62000,
"ఉల్లిపాయ":75000,
"వంకాయ":54000,
"క్యాబేజీ":50000,
"కాలీఫ్లవర్":52000,
"మిరప":80000,
"బెండకాయ":50000,
"గుమ్మడికాయ":48000,

"వెల్లుల్లి":72000,
"అల్లం":85000,
"పసుపు":90000,
"బార్లీ":40000,
"మినుములు":48000,
"మసూర్ పప్పు":45000,
"పప్పుధాన్యాలు":50000

}


# ======================
# ROUTES
# ======================

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    rainfall = le_rain.transform([request.form["rainfall"]])[0]
    soil = le_soil.transform([request.form["soil"]])[0]
    water = le_water.transform([request.form["water"]])[0]
    season = le_season.transform([request.form["season"]])[0]
    temp = le_temp.transform([request.form["temp"]])[0]
    land = le_land.transform([request.form["land"]])[0]
    
    city=request.form.get("city","Rajahmundry")

    temp_auto,rain_auto,temp_real,humidity=get_weather(city)
    
    rainfall = le_rain.transform([rain_auto])[0]

    temp = le_temp.transform([temp_auto])[0]
    city=request.form.get("city")

    if city=="":
      city="Hyderabad"

    prediction = model.predict([[rainfall,soil,water,season,temp,land]])

    confidence = model.predict_proba([[rainfall,soil,water,season,temp,land]])
    confidence_score = round(max(confidence[0])*100,2)

    crop_eng = le_crop.inverse_transform(prediction)[0]


    # English → Telugu
    crop_telugu_map = {

    "Rice":"వరి",
    
    "Wheat":"గోధుమ",
    
    "Maize":"మొక్కజొన్న",
    
    "Millets":"సజ్జలు",
    
    "Sorghum":"జొన్న",
    
    "Chickpea":"సెనగలు",
    
    "Greengram":"పెసలు",
    
    "PigeonPea":"కందులు",
    
    "Groundnut":"వేరుశెనగ",
    
    "Soybean":"సోయాబీన్",
    
    "Mustard":"ఆవాలు",
    
    "Sesame":"నువ్వులు",
    
    "Sunflower":"సూర్యకాంతి",
    
    "Cotton":"పత్తి",
    
    "Sugarcane":"చెరకు",
    
    "Tomato":"టమోటా",
    
    "Potato":"బంగాళదుంప",
    
    "Onion":"ఉల్లిపాయ",
    
    "Brinjal":"వంకాయ",
    
    "Cabbage":"క్యాబేజీ",
    
    "Cauliflower":"కాలీఫ్లవర్",
    
    "Chilli":"మిరప",
    
    "Okra":"బెండకాయ",
    
    "Pumpkin":"గుమ్మడికాయ",
    
    "Garlic":"వెల్లుల్లి",
    
    "Ginger":"అల్లం",
    
    "Turmeric":"పసుపు",
    
    "Barley":"బార్లీ",
    
    "Blackgram":"మినుములు",
    
    "Lentil":"మసూర్ పప్పు",
    
    "Pulse":"పప్పుధాన్యాలు"
    
    }
    crop_api_map = {

    "వరి":"Paddy",
    
    
    "గోధుమ":"Wheat",
    
    
    "మొక్కజొన్న":"Maize",
    
    
    "సజ్జలు":"Bajra",
    
    
    "జొన్న":"Jowar",
    

    "సెనగలు":"Gram",
    
    
    "పెసలు":"Green Gram",
    
    
    "కందులు":"Red Gram",
    

    "వేరుశెనగ":"Groundnut",
    
    
    "సోయాబీన్":"Soyabean",
    

    "ఆవాలు":"Mustard",
    
    
    "నువ్వులు":"Sesamum",
    
    
    "సూర్యకాంతి":"Sunflower",
    

    "పత్తి":"Cotton",
    
    
    "చెరకు":"Sugarcane",
    

    "టమోటా":"Tomato",
    
    
    "బంగాళదుంప":"Potato",
    
    
    "ఉల్లిపాయ":"Onion",
    

    "వంకాయ":"Brinjal",
    
    
    "క్యాబేజీ":"Cabbage",
    
    
    "కాలీఫ్లవర్":"Cauliflower",
    

    "మిరప":"Chilli",
    
    
    "బెండకాయ":"Bhindi",
    

    "గుమ్మడికాయ":"Pumpkin",
    

    "వెల్లుల్లి":"Garlic",
    
    
    "అల్లం":"Ginger",
    
    
    "పసుపు":"Turmeric",
    
    
    "బార్లీ":"Barley",
    
    
    "మినుములు":"Black Gram",
    
    
    "మసూర్ పప్పు":"Masur",
    
    
    "పప్పుధాన్యాలు":"Pulses"
    

}


    crop_telugu = crop_telugu_map.get(crop_eng,crop_eng)
   

    # crop info
    data = crop_info.get(crop_telugu, {})

    top3 = data.get("top3",[])
    fertilizer = data.get("fertilizer","తెలియదు")
    disease = data.get("disease","తెలియదు")
    profit = profit_info.get(crop_telugu,"తెలియదు")
    price = profit // 1000 if isinstance(profit,int) else "తెలియదు"
    
    
    
    crop_api_name = crop_api_map.get(crop_telugu,crop_telugu)

    price = get_market_price(crop_api_name)
    
     
    # image mapping
    image = crop_eng + ".jpg"



    # voice
    speak_telugu("సూచించిన పంట " + crop_telugu)


    return render_template(
        "index.html",
        result=crop_telugu,
        image=image,
        confidence=confidence_score,
        top3=top3,
        fertilizer=fertilizer,
        disease=disease,
        profit=profit,
        price=price
        
        
        
    )


app.run()