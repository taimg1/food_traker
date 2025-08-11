import json
from fastapi import Depends
from typing_extensions import Annotated
from untils.gemini_api import GeminiApiDependency


class FoodAnalyserService:
    def __init__(self, gemini_api: GeminiApiDependency):
        self.gemini_api = gemini_api

    async def analyze_food(self, image_file, mime_type: str):
        with open('prompts/food_analysis_prompt.json', 'r', encoding='utf-8') as f:
            prompts = json.load(f)
        analysis_text = await self.gemini_api.generate_content_with_image(
            image_file=image_file,
            mime_type=mime_type,
            prompt=prompts["food_analysis"]
        )

        if not analysis_text:
            raise ValueError("Could not get response from Gemini API.")

        try:
            cleaned_json = self.gemini_api.clean_json_markdown(analysis_text)
            analysis_result = json.loads(cleaned_json)
        except json.JSONDecodeError:
            raise ValueError("Could not parse JSON response from Gemini API.")

        dish_name = analysis_result.get("dish_name", "Невідома страва")
        estimated_total_weight_grams = analysis_result.get("estimated_total_weight_grams", 0.0)
        ingredients = analysis_result.get("ingredients", [])
        total_nutritional_info = analysis_result.get("total_nutritional_info", {})
        health_recommendations = analysis_result.get("health_recommendations", "")
        possible_allergens = analysis_result.get("possible_allergens", [])

        return {
            "dish_name": dish_name,
            "estimated_total_weight_grams": estimated_total_weight_grams,
            "ingredients": ingredients,
            "total_nutritional_info": total_nutritional_info,
            "health_recommendations": health_recommendations,
            "possible_allergens": possible_allergens
        }


FoodAnalyserServiceDependency = Annotated[FoodAnalyserService, Depends(FoodAnalyserService)]
