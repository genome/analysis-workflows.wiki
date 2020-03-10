
Documentation for alignment_umi_duplex.cwl
==========================================


**This page is auto-generated. Do not edit.**
# Overview


umi duplex alignment fastq workflow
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
|aligned_bam|||File|['^.bai']|
|adapter_histogram|||File[]||
|duplex_seq_metrics|||File[]||

# Steps

|Name|CWL Run|
| :--- | :--- |
|fastq_to_bam|[tools/fastq_to_bam.cwl](https://github.com/genome/analysis-workflows/wiki/tools_fastq_to_bam.cwl)|
|alignment_workflow|[subworkflows/duplex_alignment.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_duplex_alignment.cwl)|
