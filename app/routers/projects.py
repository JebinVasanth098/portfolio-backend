from typing import Any

from fastapi import APIRouter  # type: ignore[import-not-found]

router = APIRouter(prefix="/api", tags=["projects"])


@router.get("/projects")
async def get_projects() -> list[dict[str, Any]]:
    return [
        {
          "slug": "API_Rate_Limiter",
          "name": "API Rate Limiter",
          "summary": "API rate limiter implemented with FastAPI.",
          "stack": ["In Progress"],
          "links": [
            {
              "label": "GitHub",
              "href": "https://rate-limiter-aknn.onrender.com/docs"
            }
          ]
        }
    ] 

