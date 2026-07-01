from modules.gc_content import calculate_gc

def test_gc():
    assert calculate_gc("ATGC") == 50.0