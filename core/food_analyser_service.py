import json
from fastapi import Depends
from typing_extensions import Annotated
from untils.gemini_api import GeminiApiDependency


class FoodAnalyserService:
    def __init__(self, gemini_api: GeminiApiDependency):
        self.gemini_api = gemini_api

    async def analyze_food(self, image_file, mime_type: str):
        analysis_text = await self.gemini_api.generate_content_with_image(
            image_file=image_file,
            mime_type=mime_type,
            prompt="""
            Ти — досвідчений дієтолог-нутриціолог. Твоє завдання — детально проаналізувати страву на зображенні.
Будь ласка, виконай наступні кроки:
1.  Уважно розглянь фотографію.
2.  Ідентифікуй усі інгредієнти страви.
3.  Оціни приблизну вагу кожного інгредієнта та загальну вагу порції в грамах. Використовуй стандартні розміри порцій як орієнтир, якщо точну вагу визначити неможливо.
4.  Розрахуй харчову цінність (калорії, білки, жири, вуглеводи) для всієї страви.
5.  Надай відповідь виключно у форматі JSON, без будь-яких додаткових пояснень чи тексту поза JSON-об'єктом.

Структура JSON має бути наступною:
{
  "dish_name": "Назва страви (твоє припущення)",
  "estimated_total_weight_grams":_NUMBER_,
  "ingredients": [
    {
      "name": "Назва інгредієнта",
      "estimated_weight_grams": _NUMBER_
    }
  ],
  "total_nutritional_info": {
    "calories_kcal": _NUMBER_,
    "protein_g": _NUMBER_,
    "fats_g": _NUMBER_,
    "carbohydrates_g": _NUMBER_
  },
  "health_recommendations": "Коротка порада або коментар щодо користі чи шкоди страви.",
  "possible_allergens": ["Список можливих алергенів, наприклад, 'глютен', 'лактоза', 'горіхи'"]
}"""
        )

        if not analysis_text:
            raise ValueError("Не вдалося отримати результат аналізу від Gemini API.")

        try:
            cleaned_json = self.gemini_api.clean_json_markdown(analysis_text)
            analysis_result = json.loads(cleaned_json)
        except json.JSONDecodeError:
            raise ValueError("Не вдалося розпарсити JSON з відповіді Gemini API.")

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
