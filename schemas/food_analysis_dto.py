from pydantic import BaseModel
from typing import List, Optional
from fastapi import File, UploadFile

class IngredientDTO(BaseModel):
    name: str
    estimated_weight_grams: float

class NutritionalInfoDTO(BaseModel):
    calories_kcal: float
    protein_g: float
    fats_g: float
    carbohydrates_g: float

class FoodAnalysisResponseDTO(BaseModel):
    dish_name: str
    estimated_total_weight_grams: float
    ingredients: List[IngredientDTO]
    total_nutritional_info: NutritionalInfoDTO
    health_recommendations: Optional[str]
    possible_allergens: Optional[List[str]]

class ImageFileDTO(BaseModel):
    image: UploadFile = File(...)