import torch
from transformers import BlipProcessor, BlipForConditionalGeneration
from typing import List, Dict, Any
from PIL import Image
from pathlib import Path
import cv2

print("Loading local Vision model (BLIP)...")
device = "mps" if torch.backends.mps.is_available() else "cpu"

processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base").to(device)

async def process_media(file_paths: List[Path]) -> Dict[str, Any]:
    captions = []
    
    for file_path in file_paths:
        ext = file_path.suffix.lower()
        pil_images = []
        
        # 1. Dynamic Video Keyframe Extraction
        if ext in {'.mp4', '.mov', '.avi', '.mkv'}:
            cap = cv2.VideoCapture(str(file_path))
            fps = cap.get(cv2.CAP_PROP_FPS)
            frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            
            if fps > 0 and frame_count > 0:
                duration_seconds = frame_count / fps
                
                # Determine how many frames to extract based on video length
                if duration_seconds <= 10:
                    num_frames = 5
                elif duration_seconds <= 120:
                    # 1 frame every 4 seconds for videos up to 2 minutes
                    num_frames = max(5, int(duration_seconds / 4))
                else:
                    # 1 frame every 10 seconds for long videos, capped at 30 frames
                    num_frames = min(30, max(12, int(duration_seconds / 10)))
                    
                # Calculate the exact mathematical step to evenly space the frames
                step = max(1, frame_count // num_frames)
                frame_indices = [i * step for i in range(num_frames)]
                
                # Ensure the final frame pulled is always near the very end of the video
                if frame_indices and frame_indices[-1] < frame_count - 1:
                    frame_indices[-1] = frame_count - 2
                    
                # Extract the calculated frames
                for idx in frame_indices:
                    if idx >= frame_count:
                        break
                    cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
                    ret, frame = cap.read()
                    if ret:
                        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                        pil_images.append(Image.fromarray(rgb_frame))
            cap.release()
            
        # 2. Standard Image Processing
        else:
            pil_images.append(Image.open(file_path).convert('RGB'))
            
        # 3. Pass all extracted images/frames to the AI Vision Model
        for raw_image in pil_images:
            inputs = processor(raw_image, return_tensors="pt").to(device)
            out = model.generate(**inputs, max_new_tokens=20)
            caption = processor.decode(out[0], skip_special_tokens=True)
            captions.append(caption)
            
    return {
        "captions": captions,
        "objects": [],
        "scenes": [],
        "locations": ["Unknown"],
        "timestamps": []
    }