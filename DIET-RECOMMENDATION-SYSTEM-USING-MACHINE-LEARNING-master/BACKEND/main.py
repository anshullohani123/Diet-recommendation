from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import FoodItem
from ml_model import calculate_nutritional_density
from schemas import RecommendRequest, RecommendResponse
from typing import List
from fastapi.middleware.cors import CORSMiddleware



app = FastAPI()

app.add_middleware(CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Your frontend origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def calculate_bmi(weight: float, height: float) -> float:
    """Calculate BMI from weight (kg) and height (cm)."""
    height_in_meters = height / 100  # Convert cm to meters
    return weight / (height_in_meters ** 2)

def classify_bmi(bmi: float) -> str:
    """Classify BMI into categories."""
    if bmi < 18.5:
        return "underweight"
    elif 18.5 <= bmi < 24.9:
        return "normal"
    elif 25 <= bmi < 29.9:
        return "overweight"
    else:
        return "obese"


@app.post("/recommend/", response_model=List[RecommendResponse])
def recommend_food(request: RecommendRequest, db: Session = Depends(get_db)):
   
    bmi = calculate_bmi(request.weight, request.height)
    bmi_category = classify_bmi(bmi)

    # Fetch foods filtered by diet preference
    filtered_foods = db.query(FoodItem).filter(FoodItem.category == request.diet_preference).all()
    if not filtered_foods:
        raise HTTPException(status_code=404, detail="No food items found for the selected diet preference.")

   
    for food in filtered_foods:
        food.nutritional_density = calculate_nutritional_density(food)

    
    if request.health_goal == "weight_loss":
        filtered_foods.sort(key=lambda x: (x.caloric_value, -x.nutritional_density, -x.protein))
    elif request.health_goal == "weight_gain":
        filtered_foods.sort(key=lambda x: (-x.caloric_value, -x.nutritional_density, -x.protein))
    elif request.health_goal == "maintain":
        filtered_foods.sort(key=lambda x: (-x.nutritional_density, -x.protein))

   
    recommendations = []
    for food in filtered_foods:
        if bmi_category == "underweight":
            if request.activity_level == "sedentary" and food.caloric_value > 300:
                recommendations.append(food)
            elif request.activity_level in ["light", "moderate", "very_active"]:
                recommendations.append(food)
        elif bmi_category in ["normal", "overweight"]:
            if request.activity_level == "sedentary" and food.caloric_value < 300:
                recommendations.append(food)
            elif request.activity_level in ["light", "moderate"] and 200 <= food.caloric_value <= 500:
                recommendations.append(food)
            elif request.activity_level == "very_active":
                recommendations.append(food)
        elif bmi_category == "obese":
            if request.activity_level == "sedentary" and food.caloric_value < 200:
                recommendations.append(food)
            elif request.activity_level in ["light", "moderate"] and food.caloric_value < 300:
                recommendations.append(food)
            elif request.activity_level == "very_active" and food.caloric_value < 400:
                recommendations.append(food)

       
        recommendations = sorted(recommendations, key=lambda x: -x.nutritional_density)

        
        if len(recommendations) >= 5:
            break

    
    return [
        RecommendResponse(
            name=food.food,
            nutritional_density=food.nutritional_density,
            caloric_value=food.caloric_value,
        )
        for food in recommendations
    ]