
class JarvisError(Exception):
    """Base exception for JARVIS."""


class AIEngineError(JarvisError):
    """Raised when AI generation fails."""


class InvalidPromptError(JarvisError):
    """Raised when the user prompt is invalid."""
