from fastapi import APIRouter
from typing import Dict, Any
import sys
import os

# Add ai_engine to path for imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))
from ai_engine.recommendation.second_life_engine import SecondLifeRecommender

router = APIRouter(prefix="/api/recommendation", tags=["recommendation"])
recommender = SecondLifeRecommender()

@router.get("/second-life/{board_id}")
async def get_second_life(board_id: str):
    """
    Endpoint to retrieve second-life recommendations for a specific board.
    """
    return recommender.generate_recommendation(board_id, [])
