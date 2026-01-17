from injector import Injector
from lib.runners.runner import RunnerProvider, JobRunner, RunnerConfiguration, generate_configuration
import pytest

def test_1():
    print('hello world')

def test_2():

    conf = RunnerConfiguration(
        module_name = 'runner_b',
        class_name = 'JobRunnerB'
    )

    di = Injector([generate_configuration(conf), RunnerProvider()])
    executor: JobRunner = di.get(JobRunner)
    print(executor.run())

def test_3():
    conf = RunnerConfiguration(
        module_name = 'runner_b',
        class_name = 'JobRunnerC'
    )

    with pytest.raises(ValueError):
        di = Injector([generate_configuration(conf), RunnerProvider()])
        executor: JobRunner = di.get(JobRunner)
        executor.run()
