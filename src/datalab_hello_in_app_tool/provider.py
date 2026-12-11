"""Tool provider for Hello in-app, installed in the datalab API."""

from pathlib import Path

from flask import Blueprint, send_from_directory
from pydatalab.tools import (
    InAppToolUI,
    ToolMetadata,
    ToolProvider,
)

from ._version import __version__

TOOL_BLUEPRINT = Blueprint("datalab_hello_in_app_tool", __name__)
TOOL_ID = "hello-in-app"
FRONTEND_DIRECTORY = Path(__file__).parent / "static" / "frontend"


@TOOL_BLUEPRINT.get("/frontend/tool.js")
def frontend_entrypoint():
    """Serve the compiled frontend bundle."""
    response = send_from_directory(FRONTEND_DIRECTORY, "tool.js")
    response.headers["Cache-Control"] = "no-cache"
    response.headers["X-Content-Type-Options"] = "nosniff"
    return response


class HelloInAppToolProvider(ToolProvider):
    """Expose Hello in-app as an in-app tool in datalab."""

    id = TOOL_ID
    metadata = ToolMetadata(
        name="Hello in-app",
        description="Show the signed-in user and how many samples they can access.",
        version=__version__,
        icon="laptop-code",
        ui=InAppToolUI(),
    )
    blueprint = TOOL_BLUEPRINT
