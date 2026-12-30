"""A tool's own result beside the one ``transform_tool_result`` made of it.

Its own module because a worker that outlives ``hermes update`` keeps the previous release's
``tools.context`` and first imports ``tools.calls`` from the updated checkout.
"""

from dataclasses import dataclass
from typing import Any


@dataclass
class OwnResult:
    """Filled by ``handle_function_call`` for a caller that emits ``post_tool_call`` itself once the
    transformed result is back."""

    raw: Any = None
    transformed: Any = None

    def observed(self, final: Any) -> Any:
        """The result observers get: the tool's own, unless something after the transform (execution
        middleware) replaced it, in which case *final* is what happened."""
        return self.raw if final == self.transformed else final
