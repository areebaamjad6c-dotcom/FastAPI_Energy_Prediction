from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Request
import joblib
import pandas as pd

 # Create app

app = FastAPI()  

# Static Files

app.mount("/static", StaticFiles(directory="static"), name="static") 

# HTML templates folder   

templates = Jinja2Templates(directory="templates") 

# Load the model   
             
model = joblib.load("model.joblib")                              

# Home Page 

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )

# Dashboard Page

@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
        context={
            "request": request,
            "model":"Random Forest + PCA",
            "records":"35,040",
            "r2":"0.988"
        }
    )

# Prediction Form

@app.get("/predict", response_class=HTMLResponse)
async def predict_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="predict.html"
    )

# Prediction

@app.post("/predict", response_class=HTMLResponse)
async def predict(
    request: Request,
    lagging_reactive: float = Form(...),
    leading_reactive: float = Form(...),
    co2: float = Form(...),
    lagging_pf: float = Form(...),
    leading_pf: float = Form(...),
    nsm: int = Form(...),
    hour: int = Form(...),
    month: int = Form(...),
    week_status: str = Form(...),
    day: str = Form(...),
    load_type: str = Form(...)
):
    
    # Calculationg Power Factor Ratio

    if lagging_pf != 0:
        ratio = leading_pf / lagging_pf
    else:
        ratio = 1

    # Week Status Encoding

    weekend = 1 if week_status == "Weekend" else 0

    # Day Number

    day_mapping = {
        "Monday": 0,
        "Tuesday": 1,
        "Wednesday": 2,
        "Thursday": 3,
        "Friday": 4,
        "Saturday": 5,
        "Sunday": 6
    }
    day_no = day_mapping[day]

    # Weekday

    weekday = 1 if day in [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday"
    ] else 0

    # One Hot Encoding (Day)
    
    monday = 1 if day == "Monday" else 0
    tuesday = 1 if day == "Tuesday" else 0
    wednesday = 1 if day == "Wednesday" else 0
    thursday = 1 if day == "Thursday" else 0
    saturday = 1 if day == "Saturday" else 0
    sunday = 1 if day == "Sunday" else 0

    # Load Type Encoding 

    maximum = 1 if load_type == "Maximum Load" else 0
    medium = 1 if load_type == "Medium Load" else 0

    # Creating Input DataFrame

    input_df = pd.DataFrame({
        "Lagging_Current_Reactive.Power_kVarh": [lagging_reactive],
        "Leading_Current_Reactive_Power_kVarh": [leading_reactive],
        "CO2(tCO2)": [co2],
        "Lagging_Current_Power_Factor": [lagging_pf],
        "Leading_Current_Power_Factor": [leading_pf],
        "NSM": [nsm],
        "Hour_of_Day": [hour],
        "DayofWeek_No": [day_no],
        "Month": [month],
        "Weekday": [weekday],
        "Power_Factor_Ratio": [ratio],
        "WeekStatus_Weekend": [weekend],
        "Day_of_week_Monday": [monday],
        "Day_of_week_Saturday": [saturday],
        "Day_of_week_Sunday": [sunday],
        "Day_of_week_Thursday": [thursday],
        "Day_of_week_Tuesday": [tuesday],
        "Day_of_week_Wednesday": [wednesday],
        "Load_Type_Maximum_Load": [maximum],
        "Load_Type_Medium_Load": [medium]
    })

    # Prediction

    prediction = model.predict(input_df)

    # Displaying Result 

    return templates.TemplateResponse(
        request=request,
        name="predict.html",
        context={
            "prediction": round(prediction[0], 2)
        }
    )