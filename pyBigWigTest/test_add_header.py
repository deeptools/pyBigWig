import pytest

import pyBigWig


def test_duplicate_header_preserves_first_header(tmp_path):
    path = str(tmp_path / "first-header.bw")
    with pyBigWig.open(path, "w") as bw:
        bw.addHeader([("chr1", 100), ("chr2", 150)], maxZooms=0)
        bw.addEntries(["chr1"], [0], ends=[10], values=[1.0])
        with pytest.raises(RuntimeError, match="A header has already been added"):
            bw.addHeader([("chr3", 200)])
        bw.addEntries(["chr2"], [10], ends=[20], values=[2.0])

    with pyBigWig.open(path) as bw:
        assert bw.chroms() == {"chr1": 100, "chr2": 150}
        assert bw.intervals("chr1") == ((0, 10, 1.0),)
        assert bw.intervals("chr2") == ((10, 20, 2.0),)
