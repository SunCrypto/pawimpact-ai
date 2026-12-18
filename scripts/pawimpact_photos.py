"""Offline CPU-only demo imagery. Fixed subjects and seeds, no patient or donor inputs."""
import os
from pathlib import Path
os.environ.update(CUDA_VISIBLE_DEVICES="", HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1")
import torch
from diffusers import StableDiffusionPipeline, DPMSolverMultistepScheduler

torch.set_num_threads(8)
out = Path(__file__).resolve().parents[1]/"deliverables/pawimpact-v2"
pipe = StableDiffusionPipeline.from_pretrained("runwayml/stable-diffusion-v1-5",local_files_only=True,
                                               use_safetensors=True)
pipe.scheduler = DPMSolverMultistepScheduler.from_config(pipe.scheduler.config)
for name,seed,subject in [("juniper",741,"a soft gray and white kitten sitting on a light blue cushion looking at the camera"),
                          ("sunny",525,"a smiling beagle dog wearing a blue collar outdoors in a sunny field"),
                          ("maple",178,"a happy golden retriever puppy outdoors in a sunny meadow"),
                          ("olive",236,"a green eyed tabby kitten on a soft cream blanket near a window"),
                          ("bean",334,"a black and white border collie with a red collar in the park")]:
    dest=out/(name+".webp")
    if dest.exists():
        continue
    result=pipe("Editorial pet photography, portrait of "+subject+", natural light, shallow depth of field, expressive eyes, 85mm lens, sharp focus",
                negative_prompt="watermark, lettering, collage, multiple heads, distortion, drawing",
                generator=torch.Generator().manual_seed(seed),num_inference_steps=20,guidance_scale=7)
    if result.nsfw_content_detected == [False]:
        result.images[0].save(dest,quality=93)
