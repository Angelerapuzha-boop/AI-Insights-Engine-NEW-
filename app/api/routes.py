from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from app.models.response_models import AnalyzeResponse, Title
from app.services.media_processor import process_media
from app.services.title_generator import generate_aesthetic_titles
import uuid
from pathlib import Path

router = APIRouter()

class FolderRequest(BaseModel):
    folder_path: str
    user_id: Optional[str] = None
    metadata: Optional[str] = None
    # NEW: Added theme parameter to accept the age context (genz, millennial, etc.)
    theme: Optional[str] = "Standard"

@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze_folder(request: FolderRequest):
    target_dir = Path(request.folder_path)
    if not target_dir.is_dir():
        raise HTTPException(status_code=400, detail=f"Cannot find folder at: {target_dir.absolute()}")

    request_id = str(uuid.uuid4())

    try:
        # 1. Collect both images AND videos
        valid_media_paths = []
        valid_extensions = {'.png', '.jpg', '.jpeg', '.webp', '.mp4', '.mov', '.avi', '.mkv'}
        
        for file_path in target_dir.iterdir():
            if file_path.name.startswith('.'):
                continue
            if file_path.suffix.lower() in valid_extensions:
                valid_media_paths.append(file_path)

        if not valid_media_paths:
            raise HTTPException(status_code=400, detail="No images or videos found in that folder.")
        
        # 2. Vision Layer 
        media_data = await process_media(valid_media_paths)
        captions = media_data.get("captions", [])
        
        # 3. LLM Layer (NEW: Passing the theme to your V2 logic)
        llm_titles = generate_aesthetic_titles(captions, request.theme)
        
        # 4. Format Response
        final_titles = []
        for i, text in enumerate(llm_titles):
            confidence = round(0.95 - (i * 0.05), 2)
            final_titles.append(Title(text=text, confidence=confidence))
            
        summary_text = f"Analyzed {len(valid_media_paths)} files. AI detected: {', '.join(set(captions))}"

        return AnalyzeResponse(
            request_id=request_id,
            titles=final_titles,
            summary=summary_text
        )

    except Exception as e:
        print(f"Error processing folder: {e}")
        raise HTTPException(status_code=500, detail=str(e))