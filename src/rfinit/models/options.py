"""Domain enums for user-selectable options."""

from enum import Enum


class ProjectIntent(str, Enum):
    TEST_AUTOMATION = "test-automation"
    RPA_AUTOMATION = "rpa-automation"
    HYBRID = "hybrid"


class AutomationType(str, Enum):
    WEB = "web"
    API = "api"
    MOBILE = "mobile"
    DESKTOP = "desktop"


class AutomationLibrary(str, Enum):
    BROWSER = "browser"
    SELENIUM = "selenium"
    REQUESTS_LIBRARY = "requestslibrary"
    APPIUM_LIBRARY = "appiumlibrary"
    RPA_FRAMEWORK = "rpaframework"
    CUSTOM = "custom"


class PackageManager(str, Enum):
    UV = "uv"
    PIP = "pip"
    POETRY = "poetry"


class ReportingType(str, Enum):
    DEFAULT = "default"
    ALLURE = "allure"


class CIProvider(str, Enum):
    GITHUB = "github"
    GITLAB = "gitlab"
    JENKINS = "jenkins"


class ConflictMode(str, Enum):
    ABORT = "abort"
    SKIP_EXISTING = "skip-existing"
