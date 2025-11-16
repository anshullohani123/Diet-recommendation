import joblib

# Load the trained model
nutrition_model = joblib.load('C:/Users/RANSHUL/OneDrive/Desktop/FOOD/MODELS/model_picklesvrr')

def calculate_nutritional_density(food_item):
    features = [
        [
            food_item.caloric_value,
            food_item.calcium,
            food_item.saturated_fats,
            food_item.potassium,
            food_item.vitamin_c,
            food_item.vitamin_b3,
            food_item.vitamin_b1,
            food_item.vitamin_b6,
            food_item. monounsaturated_fats,
            food_item.polyunsaturated_fats,
            food_item.water,
            food_item.fat,
            food_item.protein,
            food_item.phosphorus,
            food_item.magnesium,
            food_item.carbohydrates,
            food_item.vitamin_b5,
            food_item.dietary_fiber,
            food_item.copper,
            food_item.zinc,

        ]
    ]
    return nutrition_model.predict(features)[0]