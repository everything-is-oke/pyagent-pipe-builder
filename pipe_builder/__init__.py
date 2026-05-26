"""CI/CD pipeline generator that creates GitHub Actions, GitLab CI, and Jenkins configs from a single declarative YAML definition"""

from .core import PipeBuilder

__all__ = ["PipeBuilder"]
__version__ = "1.0.0"
