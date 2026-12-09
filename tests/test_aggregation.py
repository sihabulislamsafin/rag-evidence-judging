import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from validate_outputs import deterministic_aggregate

def test_aggregate_priority():
    assert deterministic_aggregate(["SUPPORTED","CONTRADICTED"]) == "CONTRADICTED"
    assert deterministic_aggregate(["SUPPORTED","AMBIGUOUS"]) == "AMBIGUOUS"
    assert deterministic_aggregate(["SUPPORTED","NOT_ESTABLISHED"]) == "PARTIALLY_SUPPORTED"
    assert deterministic_aggregate(["SUPPORTED","SUPPORTED"]) == "SUPPORTED"
    assert deterministic_aggregate(["NOT_ESTABLISHED","NOT_ESTABLISHED"]) == "UNSUPPORTED"
