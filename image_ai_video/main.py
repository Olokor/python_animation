"""
Main 16:9 video: How ChatGPT Understands and Edits Images (~25 minutes).

Every part is its own Scene so you can re-render one section without
touching the others. render_all.py renders them in this order and stitches
them into one MP4.

Render a single part:
    manim -qh --fps 30 main.py S06Pipeline
"""

from scenes.s01_hook import S01Hook as _S01Hook
from scenes.s02_pixels import S02Pixels as _S02Pixels
from scenes.s03_cnn import S03DeepLearning as _S03DeepLearning
from scenes.s04_vit import S04VisionTransformer as _S04VisionTransformer
from scenes.s05_training import S05Training as _S05Training
from scenes.s06_pipeline import S06Pipeline as _S06Pipeline
from scenes.s07_vqa import S07VisualQA as _S07VisualQA
from scenes.s08_attention import S08Attention as _S08Attention
from scenes.s09_reading_text import S09ReadingText as _S09ReadingText
from scenes.s10_understand_vs_edit import S10UnderstandVsEdit as _S10UnderstandVsEdit
from scenes.s11_segmentation import S11Segmentation as _S11Segmentation
from scenes.s12_clothes_diffusion import S12ClothesDiffusion as _S12ClothesDiffusion
from scenes.s13_hold_object import S13HoldObject as _S13HoldObject
from scenes.s14_generative import S14Generative as _S14Generative
from scenes.s15_python_demo import S15PythonDemo as _S15PythonDemo
from scenes.s16_failures import S16Failures as _S16Failures
from scenes.s17_authenticity import S17Authenticity as _S17Authenticity
from scenes.s18_conclusion import S18Conclusion as _S18Conclusion



# Manim only lists Scene classes defined in the file you pass it, so each part
# is re-declared here as a thin subclass. Output goes to media/videos/main/.
class S01Hook(_S01Hook): pass
class S02Pixels(_S02Pixels): pass
class S03DeepLearning(_S03DeepLearning): pass
class S04VisionTransformer(_S04VisionTransformer): pass
class S05Training(_S05Training): pass
class S06Pipeline(_S06Pipeline): pass
class S07VisualQA(_S07VisualQA): pass
class S08Attention(_S08Attention): pass
class S09ReadingText(_S09ReadingText): pass
class S10UnderstandVsEdit(_S10UnderstandVsEdit): pass
class S11Segmentation(_S11Segmentation): pass
class S12ClothesDiffusion(_S12ClothesDiffusion): pass
class S13HoldObject(_S13HoldObject): pass
class S14Generative(_S14Generative): pass
class S15PythonDemo(_S15PythonDemo): pass
class S16Failures(_S16Failures): pass
class S17Authenticity(_S17Authenticity): pass
class S18Conclusion(_S18Conclusion): pass


SCENES = [
    "S01Hook",
    "S02Pixels",
    "S03DeepLearning",
    "S04VisionTransformer",
    "S05Training",
    "S06Pipeline",
    "S07VisualQA",
    "S08Attention",
    "S09ReadingText",
    "S10UnderstandVsEdit",
    "S11Segmentation",
    "S12ClothesDiffusion",
    "S13HoldObject",
    "S14Generative",
    "S15PythonDemo",
    "S16Failures",
    "S17Authenticity",
    "S18Conclusion",
]
