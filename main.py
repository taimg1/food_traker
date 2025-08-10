from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from controllers.food_analysis_controller import router as food_analysis_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(food_analysis_router)
