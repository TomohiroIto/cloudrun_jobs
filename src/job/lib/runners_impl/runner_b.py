from lib.runners.runner import IJobResult, JobRunnerImpl
from dataclasses import dataclass

@dataclass
class JobResult(IJobResult):
    job_result: str

class JobRunnerB(JobRunnerImpl):
    def run(self) -> IJobResult:
        return JobResult(job_result = 'job B finished')
