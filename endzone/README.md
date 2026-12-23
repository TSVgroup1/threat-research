# ENDZONE journal exercise

[Read the investigation](https://tsvgroup.co/blog/endzone-ransomware-investigation/)

Compare the [replication example](replication.csv) and the [document writes example](document-writes.csv). All records are synthetic. Both contain four mentions of the same note name. Only one contains writes to documents.

Run [compare.py](compare.py) with `python3 compare.py`. It groups observations by volume and file reference to show when several records describe the same object. The same file number appears on two volumes deliberately.

Real investigations also require sequence numbers, bit masks, time bounds and independent evidence of the writer. File names alone cannot prove encryption.
