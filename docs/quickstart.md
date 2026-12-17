# Quickstart

```python
from gpmappy import GpmapClient

client = GpmapClient()
print(client.health_api())

results = client.search_gpmap("haemoglobin")  # DataFrame if pandas is installed
print(results.head())

portable_results = client.search_gpmap("haemoglobin", as_dataframe=False)  # list[dict]
print(portable_results[:2])
```

Module-level wrappers are also available:

```python
from gpmappy import health_api, search_gpmap

print(health_api())
print(search_gpmap("WNT7B"))
```

For nested objects like `gene()` outputs, table-like sections are also coerced to
DataFrames when pandas is available.

## Reproducing an analysis

The GPMap's data is updated over time, and coloc group and rare result ids change between
map versions. Record the versions behind your results:

```python
from gpmappy import gpmap_version

print(gpmap_version())  # {"version": ..., "map_version": ..., "git_sha": ..., "url": ...}
```

To rerun an analysis later, run the same map version locally with
[`gpmap_local.sh`](https://github.com/MRCIEU/genotype-phenotype-api#running-a-specific-gp-map-version-locally),
then point gpmappy at it and pin the map version, so gpmappy raises `MapVersionError` if the
API serves a different one:

```python
from gpmappy import GpmapClient
from gpmappy.config import GpmapConfig

client = GpmapClient(GpmapConfig(base_url="http://localhost:8000", map_version="1.0.0"))
```
