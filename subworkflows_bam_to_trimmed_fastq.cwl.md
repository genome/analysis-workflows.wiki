
Documentation for bam_to_trimmed_fastq.cwl
==========================================


**This page is auto-generated. Do not edit.**
# Overview


bam to trimmed fastqs
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bam|||File||
|adapters|||File||
|adapter_trim_end|||string||
|adapter_min_overlap|||int||
|max_uncalled|||int||
|min_readlength|||int||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|fastqs|||File[]||
|fastq1|||File||
|fastq2|||File||

# Steps

|Name|CWL Run|
| :--- | :--- |
|bam_to_fastq|[tools/bam_to_fastq.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bam_to_fastq.cwl)|
|trim_fastq|[tools/trim_fastq.cwl](https://github.com/genome/analysis-workflows/wiki/tools_trim_fastq.cwl)|
