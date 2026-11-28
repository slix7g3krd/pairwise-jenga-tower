import pytest
import game.jenga as mod

CASES = [
    ("jng_extract_substep", (1,)),
    ("jng_contact_manifold", (1,)),
    ("jng_material_generation", (1,)),
    ("jng_block_reset", (1,)),
    ("jng_command_dedup", (1,)),
    ("jng_replay_hash", (1,)),
    ("jng_tower_graph", (1,)),
    ("load_jenga", (1,)),
    ("build_jenga", (1,)),
    ("step_jenga", (1,)),
    ("validate_jenga", (1,)),
    ("metrics_jenga", (1,)),
    ("audit_jenga", (1,)),
    ("fallback_jenga", (1,)),
    ("determinism_jenga", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
