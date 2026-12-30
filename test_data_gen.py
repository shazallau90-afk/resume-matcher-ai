
import random
from matcher.data_gen import (
    generate_candidates,
    generate_jobs,
    generate_applications
)


def test_data_is_reproducible():
    random.seed(42)
    candidates1 = generate_candidates()
    jobs1 = generate_jobs()
    applications1 = generate_applications(
        candidates1, jobs1
    )

    random.seed(42)
    candidates2 = generate_candidates()
    jobs2 = generate_jobs()
    applications2 = generate_applications(
        candidates2, jobs2
    )

    assert candidates1 == candidates2
    assert jobs1 == jobs2
    assert applications1 == applications2


def test_dataset_counts():
    random.seed(42)
    candidates = generate_candidates()
    jobs = generate_jobs()
    applications = generate_applications(
        candidates, jobs
    )

    assert len(candidates) == 300
    assert len(jobs) == 60
    assert len(applications) == 1200
