
Documentation for fastq_to_bqsr.cwl
===================================


**This page is auto-generated. Do not edit.**
# Overview


FASTQ to BQSR
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|fastq_1s|||File[]||
|fastq_2s|||File[]||
|readgroups|||string[]||
|bqsr_intervals|||string[]?||
|reference|||string||
|dbsnp_vcf|||File|['.tbi']|
|final_name|||string||
|mills|||File|['.tbi']|
|known_indels|||File|['.tbi']|

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|final_bam|||File|['.bai', '^.bai']|
|mark_duplicates_metrics_file|||File||
