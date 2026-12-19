"""Roman Urdu Normalizer — application code.

Connected path (Modules 1–5)::

    from src.pipeline import NormalizerPipeline
    pipe = NormalizerPipeline.from_config()
    pipe.normalize("mujhy kl ghr jana h")
"""

from src.pipeline import BACKENDS, NormalizerPipeline

__all__ = ["BACKENDS", "NormalizerPipeline"]

