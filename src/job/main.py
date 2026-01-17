from injector import Injector
from lib.runners.runner import RunnerProvider, JobRunner, RunnerConfiguration, generate_configuration
from argparse import ArgumentParser

def main():
    # decide Runner module name and class name
    # be careful for injection attacks by validating arguments
    parser = ArgumentParser()
    parser.add_argument("--module_name", default="runner_a")
    parser.add_argument("--class_name", default="JobRunnerA")
    args, _ = parser.parse_known_args()

    conf = RunnerConfiguration(
        module_name = args.module_name,
        class_name = args.class_name
    )

    di = Injector([generate_configuration(conf), RunnerProvider()])
    executor: JobRunner = di.get(JobRunner)
    return executor.run()

if __name__ == "__main__":
    print(main())
