
Documentation for sequence_to_bqsr_mouse.cwl
============================================


**This page is auto-generated. Do not edit.**
# Overview


Alignment without BQSR
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|unaligned|||../types/sequence_data.yml#sequence_data[]||
|reference|||['string', 'File']|['.fai', '^.dict', '.amb', '.ann', '.bwt', '.pac', '.sa']|
|final_name|||string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|final_bam|||File|['.bai', '^.bai']|
|mark_duplicates_metrics_file|||File||
