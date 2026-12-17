import moveatlas
from moveatlas.datasets.base import AccessError

try:
    moveatlas.dataset("tuh_eeg").get_data()
except AccessError as error:
    print(error)
