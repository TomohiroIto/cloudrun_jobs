import importlib
from abc import ABCMeta, abstractmethod
from dataclasses import dataclass
from injector import Module, provider, singleton, Injector, Binder, inject
from pydantic import BaseModel, Field

class IJobResult(metaclass=ABCMeta):
    pass

class JobRunnerImpl(metaclass=ABCMeta):
    @abstractmethod
    def run(self) -> IJobResult:
        return None

@inject
@dataclass
class JobRunner():
    runner: JobRunnerImpl

    def run(self) -> IJobResult:
        return self.runner.run()

class RunnerConfiguration(BaseModel):
    module_name: str = Field(pattern='^[a-z_]{1,100}$')
    class_name: str = Field(pattern='^[A-Za-z0-9_]{1,100}$')

class RunnerProvider(Module):
    @singleton
    @provider
    def provide_runner(self, configuration: RunnerConfiguration) -> JobRunnerImpl:
        cls: JobRunnerImpl = self.get_class(configuration)
        return cls

    def get_class(self, configuration: RunnerConfiguration) -> any:
        # module name is limited under lib.runners_imple. for protecting from injection attacks
        module = importlib.import_module(f'lib.runners_impl.{configuration.module_name}')

        # class existence check
        if not hasattr(module, configuration.class_name):
            raise ValueError(f'{configuration.class_name} not found in {configuration.module_name} module')
        cls = getattr(module, configuration.class_name)

        # class inheritance check
        if issubclass(cls, JobRunnerImpl) == False:
            raise ValueError(f'{configuration.class_name} is not a runner class')
        return cls()

def generate_configuration(configuration: RunnerConfiguration):
    def configure(binder: Binder):
        binder.bind(RunnerConfiguration, to=configuration, scope=singleton)

    return configure
