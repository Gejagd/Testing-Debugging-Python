from modularity import CRUD
from modularity import mahasiswa

CRUD.Tambah(mahasiswa)

assert len(mahasiswa) == 1, "Status: Not saved."
assert mahasiswa[0]["nama"] == "Test", "Name: desynced."
assert isinstance(mahasiswa[0]['ipk'], float), "Data: Desynced data type."