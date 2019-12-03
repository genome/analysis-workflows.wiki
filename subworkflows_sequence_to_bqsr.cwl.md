
Documentation for sequence_to_bqsr.cwl
======================================


**This page is auto-generated. Do not edit.**
# Overview


Raw sequence data to BQSR
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|unaligned|||../types/sequence_data.yml#sequence_data[]||
|bqsr_intervals|||string[]?||
|reference|||['string', 'File']|['.fai', '^.dict', '.amb', '.ann', '.bwt', '.pac', '.sa']|
|dbsnp_vcf|||File|['.tbi']|
|final_name|||string||
|mills|||File|['.tbi']|
|known_indels|||File|['.tbi']|

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|final_bam|||File|['.bai', '^.bai']|
|mark_duplicates_metrics_file|||File||
