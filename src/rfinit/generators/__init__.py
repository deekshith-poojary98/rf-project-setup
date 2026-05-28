"""Built-in generator registry."""

from rfinit.generators.base import Generator
from rfinit.generators.ci import CIGenerator
from rfinit.generators.ide import IDEGenerator
from rfinit.generators.project_structure import ProjectStructureGenerator
from rfinit.generators.python_packaging import PythonPackagingGenerator
from rfinit.generators.reporting import ReportingGenerator
from rfinit.generators.robot_starters import RobotStartersGenerator


def builtin_generators() -> list[Generator]:
    generators: list[Generator] = [
        ProjectStructureGenerator(),
        RobotStartersGenerator(),
        PythonPackagingGenerator(),
        CIGenerator(),
        ReportingGenerator(),
        IDEGenerator(),
    ]
    return sorted(generators, key=lambda item: item.order)
