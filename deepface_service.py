"""
Helper service that wraps the lightweight DeepFace-style analyzer.

The source module lives in `app/ai-psycho-module`, which is not a valid Python
package name because of the hyphen. We load it dynamically from its file path
to avoid renaming the directory.
"""

import importlib.util
import sys
from pathlib import Path


def _load_analyzer():
    module_path = Path(__file__).resolve().parent.parent / "ai-psycho-module" / "main.py"
    spec = importlib.util.spec_from_file_location("app.ai_psycho_module.main", module_path)
    module = importlib.util.module_from_spec(spec)
    assert spec is not None and spec.loader is not None
    # Ensure the module is registered so dataclasses and friends see a proper __module__
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module.analyzer


analyzer = _load_analyzer()


class DeepFaceService:
    async def analyze(self, image: bytes, location: str | None = None):
        result = await analyzer.analyze_face(image)
        # attach location metadata for downstream use
        result["location"] = location or "югра"
        return result


deepface_service = DeepFaceService()


