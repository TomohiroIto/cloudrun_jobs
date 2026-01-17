from lib.runners.runner import IJobResult, JobRunnerImpl
from dataclasses import dataclass

@dataclass
class JobResult(IJobResult):
    job_result: str

class JobRunnerA(JobRunnerImpl):
    def run(self) -> IJobResult:
        return JobResult(job_result = 'job A finished')
