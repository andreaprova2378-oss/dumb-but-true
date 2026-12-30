# Paints seamless textures, backdrops and props for free on this machine: python3 agents/dipingi.py jobs.json <out dir>   jobs = [[name, prompt, w, h, seamless true/false, seed], ...]
# Needs once: pip install --break-system-packages torch diffusers transformers accelerate. 10 s an image at 512x512, about 3 GB of memory: never together with a render. Model stabilityai/sd-turbo (Stability Community License).
import torch,sys,time,json,os
from diffusers import AutoPipelineForText2Image
# seamless textures: every convolution wraps round the border when tile is true
p=AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo",dtype=torch.bfloat16,variant="fp16",low_cpu_mem_usage=True); p.enable_attention_slicing(); p.set_progress_bar_config(disable=True)
C=[m for q in (p.unet,p.vae) for m in q.modules() if isinstance(m,torch.nn.Conv2d)]
for name,prompt,w,h,tile,seed in json.load(open(sys.argv[1])):
    for m in C: m.padding_mode="circular" if tile else "zeros"; m._reversed_padding_repeated_twice=[x for x in reversed(m.padding) for _ in range(2)]
    p(prompt,num_inference_steps=4,guidance_scale=0.0,width=w,height=h,generator=torch.Generator().manual_seed(seed)).images[0].save(f"{sys.argv[2]}/{name}.png"); print(name,flush=True)
