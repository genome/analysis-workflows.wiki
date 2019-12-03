
Documentation for alignment_umi_molecular.cwl
=============================================


**This page is auto-generated. Do not edit.**
# Overview


umi molecular alignment fastq workflow
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|read1_fastq|||File[]||
|read2_fastq|||File[]||
|sample_name|||string||
|library_name|||string[]||
|platform_unit|||string[]||
|platform|||string[]||
|read_structure|||string[]||
|reference|||['string', 'File']|['.fai', '^.dict', '.amb', '.ann', '.bwt', '.pac', '.sa']|
|target_intervals|||File?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|aligned_cram|||File|['.crai', '^.crai']|
|adapter_histogram|||File[]||
|duplex_seq_metrics|||File[]||
