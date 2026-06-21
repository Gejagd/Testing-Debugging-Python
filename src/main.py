from modularity import CRUD

data_mahasiswa = []

CRUD.Tambah(data_mahasiswa)

assert len(data_mahasiswa) == 1, "Status: Not saved."
assert data_mahasiswa[0]["nama"] == "Test", "Name: desynced."
assert isinstance(data_mahasiswa[0]['ipk'], float), "Data: Desynced data type."