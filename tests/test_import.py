import pathlib
import vol_hmm

def test_import():
    path = pathlib.Path(vol_hmm.__file__)
    assert path.parent.name == "vol_hmm" 
    assert path.parent.parent.name == "src"


