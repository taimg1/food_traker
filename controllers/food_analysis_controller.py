from fastapi import APIRouter, HTTPException, File, UploadFile
from schemas.food_analysis_dto import FoodAnalysisResponseDTO
from core.food_analyser_service import  FoodAnalyserServiceDependency

router = APIRouter()

@router.post("/analyze-food", response_model=FoodAnalysisResponseDTO)
async def analyze_food(food_analyser_service: FoodAnalyserServiceDependency, image: UploadFile = File(...)):
    try:
        analysis_result = await food_analyser_service.analyze_food(
            image_file=image.file,
            mime_type=image.content_type
        )
        return FoodAnalysisResponseDTO(**analysis_result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Помилка аналізу їжі: {str(e)}")
