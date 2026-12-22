import json

from matcher.data_gen import generate_data, save_data


def test_expected_record_counts():
    data = generate_data(seed=42)

    assert len(data["candidates"]) == 300
    assert len(data["jobs"]) == 60
    assert len(data["applications"]) == 1200


def test_same_seed_produces_identical_data():
    first = generate_data(seed=42)
    second = generate_data(seed=42)

    assert first == second


def test_different_seeds_produce_different_data():
    assert generate_data(seed=42) != generate_data(seed=43)


def test_application_references_are_valid():
    data = generate_data(seed=42)
    candidate_ids = {c["candidate_id"] for c in data["candidates"]}
    job_ids = {j["job_id"] for j in data["jobs"]}

    for application in data["applications"]:
        assert application["candidate_id"] in candidate_ids
        assert application["job_id"] in job_ids
        assert isinstance(application["shortlisted"], bool)


def test_jsonl_files_can_be_saved_and_read(tmp_path):
    data = generate_data(seed=42)
    save_data(data, tmp_path)

    for name, records in data.items():
        path = tmp_path / f"{name}.jsonl"
        loaded = [
            json.loads(line)
            for line in path.read_text(encoding="utf-8").splitlines()
        ]
        assert loaded == records
