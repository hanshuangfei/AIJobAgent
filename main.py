from dataclasses import dataclass


@dataclass
class Job:
    """一条招聘岗位，薪资单位为元/月。"""

    company_name: str
    job_name: str
    city: str
    min_salary: int
    max_salary: int
    is_applied: bool = False


JobKey = tuple[str, str, str]


def add_job(jobs: dict[JobKey, Job], job: Job) -> bool:
    """重复录入时保留原岗位，包括薪资和投递状态。"""
    key: JobKey = (job.company_name, job.job_name, job.city)
    if key in jobs:
        return False

    jobs[key] = job
    return True


def format_job(job: Job) -> str:
    #将岗位转成展示文本，保留原始数值和布尔值。
    status: str = "已投递" if job.is_applied else "未投递"
    return f"""========== JobPilot ==========
公司名称：{job.company_name}
岗位名称：{job.job_name}
工作城市：{job.city}
最低薪资：{job.min_salary}元
最高薪资：{job.max_salary}元
投递状态：{status}
=============================="""


def print_jobs(jobs: list[Job]) -> None:
    if not jobs:
        print("暂无岗位")
        return

    for job in jobs:
        print(format_job(job))


def read_text(prompt: str) -> str:
    while True:
        value: str = input(prompt).strip()
        if value:
            return value
        print("内容不能为空，请重新输入。")


def read_salary(prompt: str, minimum: int = 1) -> int:
    while True:
        text: str = input(prompt).strip()
        try:
            salary: int = int(text)
        except ValueError:
            print("请按元输入整数，例如 10000。")
            continue

        if salary >= minimum:
            return salary
        print(f"月薪不能低于 {minimum} 元，请重新输入。")


def input_job() -> Job:
    company_name: str = read_text("公司名称：")
    job_name: str = read_text("岗位名称：")
    city: str = read_text("工作城市：")
    min_salary: int = read_salary("最低月薪（元）：")
    max_salary: int = read_salary("最高月薪（元）：", minimum=min_salary)
    return Job(company_name, job_name, city, min_salary, max_salary)


if __name__ == "__main__":
    jobs: dict[JobKey, Job] = {}
    while True:
        job: Job = input_job()
        if add_job(jobs, job):
            print("岗位添加成功！")
        else:
            print("岗位已存在，保留原记录。")

        if input("继续录入？输入 y 继续，回车结束：").strip().lower() != "y":
            break

    print_jobs(list(jobs.values()))
